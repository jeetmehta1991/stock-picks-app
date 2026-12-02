#!/usr/bin/env python
"""S6-B3122 (owner-approved 2026-09-29, "Approve all recs"): READ-ONLY
net-basis re-score of the admitted Phase-1B lines whose Step-2 reads of record
scored the cube's RAW pnl_pct (no cost, no winsor cap - L879 / #290 INSTANCE).

RULES OF THIS INSTRUMENT
- Results become LABELS on the admission rows. NO admission is changed here;
  any removal is a separate per-line owner ruling.
- STORED trades only, NO re-selection: each line's trade set is reproduced
  from its cube at the ADMITTED combination (recorded in
  phase_1b_step2_admissions.json), never re-searched.
- FAIL CLOSED per line (#290 reproduction gate): the RAW reconstruction must
  reproduce the admission-grid row's recorded holdout metrics (sharpe, ci_lo,
  psr, profit_factor, sortino within 1e-3; holdout_n and full_period_n EXACT)
  or the line is labelled NET-RESCORE-UNAVAILABLE with the mismatch, and no
  net number is published for it.
- The net basis is roster_core's basis of record (roster_core.net_pnl):
  pnl.clip(-WINSORIZE, WINSORIZE) - COST_BPS/100.
- Ops: where a row records gate_op it is used; where it does not (the pead
  offline rows), the op-set is SOLVED BY REPRODUCTION over {ge, le, eq} per
  axis - any op-set that reproduces every recorded metric and both trade
  counts defines the SAME trade set, which is the object being re-scored.
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if not (ROOT / "EXECUTION_QUEUE.md").is_file():          # L846 marker rule
    ROOT = Path(r"C:/Users/jeetm/Github/stock-picks-app")
    assert (ROOT / "EXECUTION_QUEUE.md").is_file(), "repo root not found"
sys.path.insert(0, str(ROOT / "scripts"))

import roster_core as rc                       # noqa: E402

ADMISSIONS = ROOT / "output_audit" / "phase_1b_step2_admissions.json"
OUT = ROOT / "output_audit" / "b3128_admissions_net_rescore.json"

R5_CUBE = ROOT / "output_r5_merged_1_7" / "trade_exit_detail.csv"
R5_TLOG = ROOT / "output_r5_merged_1_7" / "trade_log.csv"

METRIC_TOL = {"sharpe": 1e-3, "ci_lo": 1e-3, "profit_factor": 1e-3,
              "sortino": 1e-3, "psr": 1e-3}

# L849 (label vs key): an admission's `combination` records the CAMPAIGN'S
# PARAMETER names; the cube records SIGNAL keys. The pead offline campaign's
# parameters map onto persisted signal keys as below (MEASURED: 200 of 200
# sampled pead fires carry these keys). The op stays SOLVED BY REPRODUCTION -
# the map only names the column, never the direction.
PARAM_KEY_MAP = {
    "drift_window_days": "days_since_last_earnings",
    "yoy_growth_long_threshold": "earnings_eps_yoy_growth",
    "yoy_growth_threshold": "earnings_eps_yoy_growth",
    "announcement_return_threshold": "earnings_announcement_return",
}


def net(pnl: pd.Series) -> pd.Series:
    return rc.net_pnl(pnl)


def _parse_sig(s):
    import ast
    if isinstance(s, dict):
        return s
    try:
        return ast.literal_eval(s)
    except Exception:
        try:
            return json.loads(str(s).replace("'", '"')
                              .replace("True", "true").replace("False", "false")
                              .replace("None", "null"))
        except Exception:
            return {}


_FRAME_CACHE: dict[str, pd.DataFrame] = {}


def cube_frame(cube_dir: Path, strategy: str,
               sig_keys: list[str]) -> pd.DataFrame:
    """One cube's per-exit rows for one strategy, with the named signal
    magnitudes joined on (ticker, entry_date) - offline_level_sweep.load's
    join, reproduced (that module's axes carry ops; here ops are separate)."""
    ck = str(cube_dir) + "|" + strategy + "|" + ",".join(sorted(sig_keys))
    if ck in _FRAME_CACHE:
        return _FRAME_CACHE[ck]
    cube = pd.read_csv(cube_dir / "trade_exit_detail.csv", low_memory=False,
                       usecols=["ticker", "strategy", "entry_date", "direction",
                                "exit_method", "pnl_pct", "hold_days"])
    g = cube[cube.strategy == strategy].copy()
    if sig_keys:
        tl = pd.read_csv(cube_dir / "trade_log.csv", low_memory=False,
                         usecols=["ticker", "strategy", "entry_date",
                                  "signals_at_entry"])
        t = tl[tl.strategy == strategy].copy()
        sig = t["signals_at_entry"].map(_parse_sig)
        for k in sig_keys:
            t[k] = sig.map(lambda d, k=k: d.get(k) if isinstance(d, dict) else None)
        cols = ["ticker", "entry_date"] + sig_keys
        g = g.merge(t[cols].drop_duplicates(["ticker", "entry_date"]),
                    on=["ticker", "entry_date"], how="left")
    g["entry_date"] = pd.to_datetime(g["entry_date"], errors="coerce").dt.date
    _FRAME_CACHE[ck] = g
    return g


def r5_frame(strategy: str, sig_keys: list[str]) -> pd.DataFrame:
    return cube_frame(ROOT / "output_r5_merged_1_7", strategy, sig_keys)


def apply_ops(frame: pd.DataFrame, conds: list[tuple[str, str, float]]):
    m = pd.Series(True, index=frame.index)
    for key, op, level in conds:
        col = pd.to_numeric(frame[key], errors="coerce")
        if op == "ge":
            m &= col >= level
        elif op == "le":
            m &= col <= level
        else:
            m &= col == level
    return frame[m]


def score_both(sub: pd.DataFrame) -> dict:
    ho, is_ = rc.holdout(sub), rc.in_sample(sub)
    raw = rc.evaluate(ho["pnl_pct"], ho["hold_days"], min_n=15,
                      full_period_n=len(sub))
    nv = rc.evaluate(net(ho["pnl_pct"]), ho["hold_days"], min_n=15,
                     full_period_n=len(sub))
    is_raw = rc.evaluate(is_["pnl_pct"], is_["hold_days"], min_n=15,
                         full_period_n=len(sub))
    is_net = rc.evaluate(net(is_["pnl_pct"]), is_["hold_days"], min_n=15,
                         full_period_n=len(sub))
    return {"holdout_n": len(ho), "full_period_n": len(sub),
            "raw": raw, "net": nv, "is_raw": is_raw, "is_net": is_net}


def repro_ok(raw: dict, target: dict, ho_n: int, full_n: int):
    """The #290 gate: raw reconstruction == the recorded admission row."""
    bad = []
    if ho_n != int(target["holdout_n"]):
        bad.append(f"holdout_n {ho_n} != {target['holdout_n']}")
    if full_n != int(target["full_period_n"]):
        bad.append(f"full_period_n {full_n} != {target['full_period_n']}")
    if raw is None:
        bad.append("raw evaluate returned None (below floor)")
        return bad
    for k, tol in METRIC_TOL.items():
        want = target.get(k)
        got = raw.get(k)
        if want is None:
            continue
        if got is None or abs(float(got) - float(want)) > tol:
            bad.append(f"{k} {got} != {want}")
    return bad


def _explained(bad: list, rows) -> list:
    """S6-B3139h: a COUNT mismatch (holdout_n / full_period_n) carries the
    candidate rows' entry-window split, so the gap names its own make-up."""
    if any(b.startswith(("holdout_n ", "full_period_n ")) for b in bad):
        import free_level_window as _flw
        return bad + [_flw.window_note(rows)]
    return bad


def find_target(art: dict, adm: dict) -> dict | None:
    """The admission-grid row matching this admission's identity."""
    rows = art.get("results") or art.get("rows") or []
    combo = adm.get("combination") or {}
    strat = adm["strategy"]
    for r in rows:
        if r.get("strategy") not in (None, strat):
            continue
        if r.get("exit") != adm["exit"]:
            continue
        keys = {k: v for k, v in combo.items() if k not in ("strategy",)}
        if all(abs(float(r.get(k, float("nan"))) - float(v)) < 1e-9
               for k, v in keys.items() if k in r):
            # b3114 dialect: axis/op/level + holdout_sharpe/holdout_n/full_n
            if "axis" in r and "axis" in keys:
                if r["axis"] != combo["axis"]:
                    continue
            return r
    return None


def rescore_r5_line(adm: dict, art: dict) -> dict:
    return reproduce_r5_line(adm, art)[0]


def reproduce_r5_line(adm: dict, art: dict):
    """The r5 line reproduced (#290). Returns (result, sub): `sub` is the
    reproduced trade set when status is RESCORED, else None - the S6-B3134a
    eligibility re-score scores the SAME rows this function reproduced."""
    strat = adm["strategy"]
    combo = {k: v for k, v in (adm.get("combination") or {}).items()
             if k != "strategy"}
    target = find_target(art, adm)
    if target is None:
        return {"status": "NET-RESCORE-UNAVAILABLE",
                "reason": "admitted row not found in grid artifact"}, None
    tgt = {k: float(target[k]) for k in
           ("sharpe", "ci_lo", "psr", "profit_factor", "sortino")
           if target.get(k) is not None}
    tgt["holdout_n"] = target["holdout_n"]
    tgt["full_period_n"] = target["full_period_n"]

    keys = [PARAM_KEY_MAP.get(k, k) for k in combo.keys()]
    levels = [float(v) for v in combo.values()]
    frame = r5_frame(strat, keys)
    base = frame[frame["exit_method"] == adm["exit"]]

    rec_op = target.get("gate_op")
    op_space = ([tuple([rec_op] * len(keys))] if rec_op and rec_op != "none"
                else [()] if not keys
                else list(itertools.product(("ge", "le", "eq"), repeat=len(keys))))
    if not keys:
        op_space = [()]
    tried = []
    for ops in op_space:
        conds = [(k, o, lv) for k, o, lv in zip(keys, ops, levels)]
        sub = apply_ops(base, conds) if conds else base
        sc = score_both(sub)
        bad = _explained(repro_ok(sc["raw"], tgt, sc["holdout_n"],
                                  sc["full_period_n"]), sub)
        tried.append({"ops": list(ops), "mismatches": bad[:4],
                      "holdout_n": sc["holdout_n"]})
        if not bad:
            return {"status": "RESCORED", "ops": list(ops),
                    "reproduced": {k: tgt[k] for k in tgt}, **sc}, sub
    return {"status": "NET-RESCORE-UNAVAILABLE",
            "reason": "raw reproduction failed for every op-set (fail closed)",
            "attempts": tried}, None


def rescore_tws_line(adm: dict) -> dict:
    return reproduce_tws_line(adm)[0]


def reproduce_tws_line(adm: dict):
    """(result, sub) - see reproduce_r5_line. three_white_soldiers: the c14 Step-2 cube (depth_base None - the c14
    anatomy lives in the producer), breadth axis re-applied from the admitted
    identity, same loader as the r5 lines."""
    from pit_axes import cube_dir_path        # S6-B3461: one parser for the label
    art = json.load(open(ROOT / adm["grid_artifact"], encoding="utf-8"))
    cube_dir = cube_dir_path(art.get("cube_dir"))
    combo = adm["combination"]
    row = next((r for r in art.get("rows", [])
                if r.get("axis") == combo["axis"] and r.get("op") == combo["op"]
                and abs(float(r.get("level")) - float(combo["level"])) < 1e-9
                and r.get("exit") == adm["exit"]), None)
    if row is None:
        return {"status": "NET-RESCORE-UNAVAILABLE",
                "reason": "admitted cell not found in b3114 artifact"}, None
    tgt = {"sharpe": float(row["holdout_sharpe"]), "ci_lo": float(row["ci_lo"]),
           "psr": float(row["psr"]), "profit_factor": float(row["profit_factor"]),
           "sortino": float(row["sortino"]), "holdout_n": row["holdout_n"],
           "full_period_n": row["full_n"]}
    cdir = Path(cube_dir) if Path(cube_dir).is_absolute() else ROOT / cube_dir
    frame = cube_frame(cdir, adm["strategy"], [combo["axis"]])
    base = frame[frame["exit_method"] == adm["exit"]]
    sub = apply_ops(base, [(combo["axis"], combo["op"], float(combo["level"]))])
    sc = score_both(sub)
    bad = _explained(repro_ok(sc["raw"], tgt, sc["holdout_n"],
                              sc["full_period_n"]), sub)
    if bad:
        return {"status": "NET-RESCORE-UNAVAILABLE",
                "reason": "raw reproduction failed (fail closed)",
                "mismatches": bad}, None
    return {"status": "RESCORED", "ops": [combo["op"]],
            "reproduced": tgt, **sc}, sub


def is_breadth_read(art: dict) -> bool:
    """S6-B3461: a breadth Step-2 read written since S6-B3139ag / S6-B3139am
    (scripts/breadth_step2_read.py) records its leg, its basis, its breadth
    leg and its graded rows - what reproduce_breadth_line rebuilds from. The
    tws read of record (b3114) predates leg and basis and keeps its own path."""
    return all(k in (art or {}) for k in ("breadth_leg", "leg", "basis", "rows"))


def reproduce_breadth_line(adm: dict, art: dict):
    """S6-B3461 (B3139q-r218b): an admission whose read of record is a breadth
    Step-2 read, rebuilt through THE READ'S OWN LOADER - breadth_step1_grid.
    build_frame with the read's depth base, leg and survival flag, on the
    read's own cube (its cube_dir label stripped by pit_axes.cube_dir_path) -
    and gated (#290) on the read's row: both trade counts exact and all five
    NET metrics within METRIC_TOL. Returns (result, sub) like its siblings;
    `sub` carries GROSS pnl_pct - membership does not depend on the basis
    (build_frame's basis only rewrites pnl_pct) and every caller nets once.

    Why not cube_frame, the route the pairs line took: it carries no leg and
    no survival filter, so a two-sided strategy's line (tema_dema and
    rsi_oversold, both DUAL-SELF) takes its short branch's rows too, and an
    R5 fire the current gate no longer keeps."""
    import breadth_step1_grid as g
    from pit_axes import cube_dir_path
    strat = adm["strategy"]
    combo = adm.get("combination") or {}
    if not is_breadth_read(art) or not {"axis", "op", "level"} <= set(combo):
        return {"status": "NET-RESCORE-UNAVAILABLE",
                "reason": "not a single-axis breadth read (S6-B3461)"}, None
    leg = art.get("leg") or "both"
    if leg not in (adm.get("direction"), "both"):
        return {"status": "NET-RESCORE-UNAVAILABLE",
                "reason": f"the read's leg {leg!r} is not the admission's "
                          f"direction {adm.get('direction')!r}"}, None
    lev = float(combo["level"])
    hits = [r for r in art.get("rows") or []
            if r.get("axis") == combo["axis"] and r.get("op") == combo["op"]
            and r.get("exit") == adm["exit"] and r.get("level") is not None
            and abs(float(r["level"]) - lev) < 1e-9]
    if len(hits) != 1:
        return {"status": "NET-RESCORE-UNAVAILABLE",
                "reason": f"{len(hits)} rows of the read match the admitted cell"}, None
    row = hits[0]
    cd = cube_dir_path(art.get("cube_dir")) or "output_r5_merged_1_7"
    base = Path(cd) if Path(cd).is_absolute() else ROOT / cd
    saved = (g.CUBE, g.TRADE_LOG)
    try:
        g.CUBE = base / "trade_exit_detail.csv"
        g.TRADE_LOG = base / "trade_log.csv"
        m, _ = g.build_frame(strat, art.get("depth_base"), [combo["axis"]],
                             basis="gross", leg=leg, survival=bool(art.get("survival")))
    except SystemExit as exc:             # the loader refuses by SystemExit
        return {"status": "NET-RESCORE-UNAVAILABLE", "reason": str(exc)}, None
    finally:
        g.CUBE, g.TRADE_LOG = saved
    cell = m[g._cell_mask(m, combo["axis"], combo["op"], lev) & m[combo["axis"]].notna()]
    sub = cell[cell["exit_method"] == adm["exit"]]
    sc = score_both(sub)
    tgt = {"sharpe": row.get("holdout_sharpe"), "ci_lo": row.get("ci_lo"),
           "psr": row.get("psr"), "profit_factor": row.get("profit_factor"),
           "sortino": row.get("sortino"), "holdout_n": row.get("holdout_n"),
           "full_period_n": row.get("full_n")}
    bad = _explained(repro_ok(sc["net"], tgt, sc["holdout_n"],
                              sc["full_period_n"]), sub)
    if bad:
        return {"status": "NET-RESCORE-UNAVAILABLE",
                "reason": "breadth-read reproduction failed (fail closed)",
                "mismatches": bad}, None
    return {"status": "RESCORED", "ops": [combo["op"]],
            "loader": "breadth_step1_grid.build_frame",
            "reproduced": tgt, **sc}, sub

def already_net_reason(adm: dict, art: dict):
    """S6-B3145: the reason an admission needs NO re-score, or None. Decided
    from the EVIDENCE - the admission's read of record records basis 'net'
    (breadth_step1_grid.build_frame basis net calls roster_core.net_pnl, the
    basis of record) - never from a strategy-name constant (#291). The first
    such line, smc_breaker_block_long, keeps its own branch in main(): its
    grid predates a basis field."""
    if str((art or {}).get("basis")) == "net":
        return (f"read of record {adm.get('grid_artifact')} graded on the net "
                f"basis ({(art or {}).get('basis_source') or 'basis recorded on the artifact'})")
    return None


def main() -> int:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default=None,
                    help="comma-separated strategies to re-run; other rows "
                         "are carried from the existing artifact unchanged")
    a = ap.parse_args()
    only = set(a.only.split(",")) if a.only else None
    prior = {}
    prior_doc = None
    if only and OUT.is_file():
        prior_doc = json.load(open(OUT, encoding="utf-8"))
        prior = {r["strategy"]: r for r in prior_doc["rows"]}
    doc = json.load(open(ADMISSIONS, encoding="utf-8"))
    out_rows = []
    for adm in doc["admissions"]:
        if only and adm["strategy"] not in only:
            assert adm["strategy"] in prior, adm["strategy"]
            out_rows.append(prior[adm["strategy"]])
            continue
        strat = adm["strategy"]
        if strat == "smc_breaker_block_long":
            out_rows.append({"strategy": strat, "status": "ALREADY-NET",
                             "reason": "Step-2 read of record ran through "
                                       "roster_core.load_cube (net basis)"})
            continue
        art = json.load(open(ROOT / adm["grid_artifact"], encoding="utf-8"))
        why = already_net_reason(adm, art)
        if why:
            out_rows.append({"strategy": strat, "status": "ALREADY-NET",
                             "reason": why})
            continue
        if strat == "three_white_soldiers":
            res = rescore_tws_line(adm)
        else:
            res = rescore_r5_line(adm, art)
        res = {"strategy": strat, "exit": adm["exit"],
               "combination": adm.get("combination"), **res}
        if res.get("status") == "RESCORED":
            for side in ("raw", "net", "is_raw", "is_net"):
                if res.get(side):
                    res[side] = {k: v for k, v in res[side].items()}
        out_rows.append(res)
        nv = res.get("net") or {}
        print(f"{strat:45s} {res['status']:24s} "
              f"raw_sh={((res.get('raw') or {}).get('sharpe'))} "
              f"net_sh={nv.get('sharpe')} net_all_gates={nv.get('all_live_gates')}")
    payload = {
        "_doc": ("B3128 (S6-B3122, owner-approved 2026-09-29): read-only "
                 "net-basis re-score of the admitted lines judged on raw "
                 "pnl_pct. Labels only; no admission changed; any removal is "
                 "a separate per-line owner ruling. Fail-closed #290 "
                 "reproduction gate: raw reconstruction must equal the "
                 "recorded admission row before any net figure is published."),
        "basis": ("net = pnl.clip(+/-%s) - %s/100 per roster_core.net_pnl"
                  % (rc.WINSORIZE, rc.COST_BPS)),
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "rows": out_rows,
    }
    from roster_core import stamp_metric_code as _smc  # S6-B3139i
    if prior_doc is None:
        _smc(payload)
    else:
        # S6-B3145: --only CARRIES rows an earlier run computed; stamping the
        # payload with today's fingerprint would claim them for code that did
        # not compute them. Keep the earlier run's provenance and record this
        # run - its rows and its own stamp - as an amendment.
        for _k in ("basis", "generated_utc", "metric_code"):
            payload[_k] = prior_doc.get(_k)
        _amend = {"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                  "rows": sorted(only)}
        _smc(_amend)
        payload["amendments"] = list(prior_doc.get("amendments") or []) + [_amend]
    OUT.write_text(json.dumps(payload, indent=1, default=str) + "\n",
                   encoding="utf-8", newline="\n")
    n_res = sum(1 for r in out_rows if r["status"] == "RESCORED")
    n_un = sum(1 for r in out_rows if r["status"] == "NET-RESCORE-UNAVAILABLE")
    print(f"\n{n_res} RESCORED / {n_un} UNAVAILABLE / "
          f"{len(out_rows) - n_res - n_un} other -> {OUT.name}")
    return 0 if n_un == 0 else 3


if __name__ == "__main__":
    raise SystemExit(main())
