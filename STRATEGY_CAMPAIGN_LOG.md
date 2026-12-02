<!-- B3096 (2026-09-24). Strategy- and family-specific records moved out of the optimisation runbook
     when it became class-level. Bodies are copied BYTE-FOR-BYTE from
     archive/2026-09-24-strategy-optimisation-plan-pre-B3096/STRATEGY_OPTIMISATION_PLAN.md
     at the line ranges named under each heading. The part and section headings are new, and a
     heading INSIDE a moved block is demoted to #### (its text unchanged); nothing else is edited. -->

# Strategy Campaign Log - per-strategy and per-family records

`STRATEGY_OPTIMISATION_PLAN.md` is the class-level procedure and names no strategy. **This file is where the measured instances live:** dated slates, per-family decisions, worked examples, launch instances and the measurements behind the runbook's rules. It is a RECORD, not an authority - where a record below states a rule, the runbook is the rule's current home, and a record's old section references (SS10.1, §11.2b2, STEP 3.2 ...) resolve through the runbook's APPENDIX M.

**Adding to it:** a new campaign's records are appended under its family's part (or a new part), with the date and the batch; never edit a record's body to make it current - add a dated line.

## Contents

- **A. PROGRAMME RECORDS** - A.1, A.2, A.3, A.4, A.5, A.6, A.7, A.8, A.9, A.10
- **B. smc FAMILY (the breaker pair is FINALISED and ADMITTED - owner 2026-09-03 / 2026-09-12)** - B.1, B.2, B.3, B.4, B.5, B.6, B.7, B.8, B.9, B.10, B.11, B.12, B.13, B.14, B.15, B.16
- **C. INSTITUTIONAL FAMILY (CLOSED)** - C.1, C.2, C.3
- **D. PEAD FAMILY (CLOSED)** - D.1, D.2, D.3
- **E. CROSS-SECTIONAL MOMENTUM (xs_momentum_top_decile, vwap_extension, xs_low_beta)** - E.1, E.2, E.3
- **F. CANDLE FAMILY (three_white_soldiers / three_black_crows_short - ADMITTED 2026-09-26, B3115)** - F.1, F.2, F.3, F.4, F.5, F.6
- **G. FAMILY EXAMPLES OF CLASS-LEVEL COMMANDS AND ARTIFACTS** - G.1, G.2, G.3, G.4, G.5, G.6, G.7, G.8
- **H. SHARED LAUNCH MEASUREMENTS (both families)** - H.1, H.2
- **I. BOLLINGER FAMILY (bollinger_lower - CLOSED BY THE OWNER, NOTHING ADMITTED)** - I.1, I.2, I.3, I.4, I.5, I.6, I.7, I.8, I.9, I.10, I.11, I.12
- **J. PAIRS FAMILY (pairs_mean_reversion_long / pairs_mean_reversion_short - ADMITTED 2026-10-13)** - J.1, J.2
- **K. VOLUME_PROFILE FAMILY (naked_poc_retest_long - CLOSED BY THE OWNER)** - K.1, K.2, K.3, K.4, K.5, K.6, K.7, K.8, K.9, K.10, K.11, K.12, K.13, K.14, K.15
- **L. MEAN-REVERSION FAMILY (cmf_flip - CLOSED, NO READ)** - L.1, L.2, L.3, L.4
- **M. MOMENTUM FAMILY (williams_r_oversold - CLOSED BY THE OWNER)** - M.1, M.2, M.3
- **N. SQUEEZE FAMILY (squeeze_breakout - IN CAMPAIGN, PAUSED UNDER S6-B3409)** - N.1, N.2
- **O. PIVOT FAMILY (camarilla_r4_breakout - IN CAMPAIGN, PAUSED UNDER S6-B3409)** - O.1, O.2
- **P. VWAP FAMILY (avwap_252_breakout - IN CAMPAIGN)** - P.1, P.2
- **Q. THE OFFLINE ROSTER SPRINT (S6-B3423 - NOT-STARTED rows graded offline, no campaign opened)** - Q.1, Q.2, Q.3, Q.4
- **R. LEVER4 GATE-BUDGET PROGRAMME (four condition-stacked long sides - S6-B1248-LEVER4-GATE-BUDGET)** - R.1, R.2, R.3, R.4, R.5, R.6, R.7

---

## A. PROGRAMME RECORDS

### A.1 Supersession banner, B1500-B1510 (old §0a)

*Source lines 14-26, verbatim.*

#### 0a. SUPERSESSION BANNER — B1500-B1510 (2026-08-10)

The first worked example (`smc_breaker_block_long`) ran end-to-end and **corrected four load-bearing
claims in this plan.** Read this before Sections 2.2 / 2.3 / 2.3a, which are marked inline.

| # | claim as originally written | corrected by measurement |
|---|---|---|
| 1 | "no resimulation is required for tightening" | **Only for SUBSET-SAFE parameters.** A parameter that can ADD fires (`swing_length`, EMA `span`) produces trades R5 never took, and the cube holds no P&L for those. §2.3a corrected. |
| 2 | population = 41 strategies at n>300 | **The band is built on UNVERIFIED n.** The worked example's measured holdout n is **147**, not the 356 carried — it was never in the n>300 band. **The whole partition must be re-derived from measured n (S6-B1502a).** |
| 3 | tunable surface = numerics in the gate expression | **Wrong layer.** The surface is the transitive closure of the PRODUCER parameters. A strategy whose gate is two booleans still had 6 producer parameters (L355). |
| 4 | cost scales with combinations | **Cost = ENGINE RUNS = product of the fire-ADDING bands only.** 4,000 combinations needed **20** runs, not 4,000 (L371). |

**Reporting is now standardised and mechanically enforced — see §6.**

### A.2 Step-1 window - the three constraints cannot all be met, B1817 (old §0b)

*Source lines 28-60, verbatim.*

#### 0b. STEP-1 WINDOW — THE THREE CONSTRAINTS CANNOT ALL BE MET (B1817, MEASURED)

**`S6-B1605c` withdrew the acceptance of Step 1 reading the holdout and proposed moving Step 1 to
`2023-05-05 -> 2025-05-05`. That remedy CONTRADICTS the 2026-08-17 ruling** in SS10.1: *"2022-23 data
is not wanted even for exit selection. Both phases run 2024-05-05 -> 2026-05-05."*

Three standing constraints, and no window satisfies all three:

| constraint | source |
|---|---|
| holdout LOCKED to `2025-05-05 -> 2026-05-05` | SS0, owner 2026-08-09 |
| no 2022-23 data, even for exit selection | SS10.1, owner 2026-08-17 |
| Step 1 must not rank on the holdout | `S6-B1605c`, owner 2026-08-17 (*"undo"*) |

**The obvious compromise is measurably self-defeating.** A Step-1 window of
`2024-05-05 -> 2025-05-05` honours all three by construction, but MEASURED on the four existing
cubes it keeps only **50-56 pct of entries**:

```
cfg1              330 entries  ->  183 (55.5pct) before the holdout boundary
cfg2              420          ->  236 (56.2pct)
w1_sw20_span21    320          ->  167 (52.2pct)
w1_sw20_span50    302          ->  152 (50.3pct)
```

**At the FULL sample, `--min-n 10` still leaves 32-60 pct of the grid `NO_EXIT_SELECTABLE`.** Halving
the sample pushes most of it back to unanswerable, so the window fix destroys the search it is meant
to make trustworthy.

**Therefore `S6-B1605c` and `S6-B1696c` are ONE decision, not two.** Restoring the sample at a
holdout-respecting window needs the universe lever - 100 -> ~200 tickers, roughly doubling fires at
~2x runtime (`S6-B1696c` option (a)). **That is the only path that satisfies every constraint; it
pays in runtime rather than in correctness or data policy.**

### A.3 Open owner decisions, live as of B1510 (old §8)

*Source lines 737-762, verbatim.*

#### 8. OPEN OWNER DECISIONS (live as of B1510)

> **2026-08-23 (B2042): E1 DROPPED as a roster path (owner ruling).** The five-arm pilot
> closes as measurement only; Phase-1B admission runs ONLY through this document's
> 0->1->2->3 protocol at its ruled shapes, and noise-elimination verification happens in
> the protocol's own Step 2 on the remaining Tier-1a tickers - not via ad-hoc validation.
> Canonical rows: S6-B1505b (closure) / S6-B2018a (unblocked).
>
> **2026-08-22 (B2016): the A-I owner ruling set resolved this table's live members.** E1 approved -
> the P1 swing sweep {10,20,30,50} runs on SP50 at the ruled 1y search window (arms in flight,
> `output_b2016_e1/run_manifest.json`); F1 `EMA_PAIRS` plumb SHIPPED (B2016); F2 spans 100/250
> NOT approved yet; E5 concurrency cap N=2. Ledger rows under S6-B1505b / S6-B1518a are canonical.

| ticket | decision |
|---|---|
| **S6-B1508a** | 10-ticker timed run to establish the multi-ticker slope (~6 min). **Removes the last unknown from the cost model.** |
| **S6-B1507b** | Add EMA spans 100/250? They do NOT exist in `compute_ema_sma` — producer edit, NEW-GATE class. |
| **S6-B1505a** | Test-universe policy: SP50 vs R5-fired vs full T1a, with a retention-ratio precheck. |
| **S6-B1509a** | Wire `max_drawdown` / `calmar` / `deflated_sharpe` into `roster_core.evaluate()` as reported-not-gated. |
| **S6-B1502a** | Re-derive the whole band partition from MEASURED holdout n before Phase 1 is scoped. |
| **S6-B1505b** | Approve engine resimulation for P1/P6 — gated on S6-B1508a's number. |

**Standing rule (`feedback_ask_before_adding_gates_vs_threshold_only`):** whether optimisation may
ADD a gate or stays threshold-only is situational — **ask every time**. Label every knob
EXISTING-THRESHOLD or NEW-GATE before building any grid.


### A.4 Standing open decisions the run-safety work fed (old REFERENCE block)

*Source lines 2344-2355, verbatim.*

#### Standing open decisions this section feeds (owner)

1. **Venue** (S6-B2107a): local pilot FAILED its gate at the old cap on measured
   evidence; at 5h a config fits un-chunked. Hetzner auction remains ruled, gated on a
   completed local strategy.
2. **W-B relaunch**: no run is in flight; sw50's resume is one command (its spec carries resume=true), sw30's requires the one-line spec edit FIRST (resume=false as written - L646: a recovery quoted as cheap must have its config opened, because this one would have restarted day 0 over a day-57 checkpoint); neither is taken
   without the owner's word (feedback_ask_before_relaunching_corrected_version).
3. **regime_flip retirement** (S6-B2139a): refused on stale evidence — 42 of 95 rows in
   the post-fix reference cube are REAL flips.
4. **Wave methodology**: four completed configs = ONE grid under four cross-config
   settings, zero above the 0.333 noise floor; the council's falsification/breadth
   alternatives are on record (B2142 council).

### A.5 Programme state 2026-09-07, B2631

*Source lines 2693-2730, verbatim.*

#### PROGRAMME STATE 2026-09-07 (B2631) — icg CLOSED, family CLOSED, working order

**Verdict chain (artifacts named; this section supersedes the Step-1-era section below for
programme state, which is kept for design lineage):**
- **Step 2 (the pre-registered holdout shot, span9):** FAIL, 5 of 6 gates — holdout sharpe 0.757
  vs the 1.0 bar on 1,107 holdout trades (4,616 full-period); PF 2.64 / sortino 2.60 / PSR 1.0 /
  both min-trade gates all PASS. Exit mismatch DISCLOSED per owner ruling 2(i): IS selected
  breakeven_plus_trail, the pre-registered regime_flip recorded and never read on holdout.
  Artifact: output_audit/output_icg_step2_span9_step2_span9_grid_auto.json (step2 block).
- **Family closure (owner ruling 2026-09-06 "Option (c) with pre-registration, then (b)"):**
  the 19 siblings graded FAIL by the pre-registered offline pass — pooled_sharpe fails 19 of 19;
  R1 (non-shared-holdout trigger) fired 0 of 19; the challenge-test holdout-peek bound cleared
  1.0 in 0 of 480 cells (family ceiling 0.852 even with hindsight exit selection). Artifacts:
  output_audit/b2628_family_pass_prereg.json (registered BEFORE the run),
  output_audit/b2628_institutional_family_grades.json (every row carries overlap-with-icg).
  Family basis: 6x trade overlap (29,397 summed entries -> 4,866 union), measured on
  output_r5_merged_1_7/trade_exit_detail.csv.
- **Council verdict (owner-convened, recorded S6-B2627):** no engine campaigns on collinear
  siblings; a family-collinearity PRE-GATE runs before every future campaign-target selection
  (S6-B2627a, helper to build). Known data gap: AAPL and GOOGL 13F files are EMPTY (S6-B2630).

**TIGHTENING band accounting (measured, from output_audit/b1453_phase_1b_roster.json —
best-cell holdout n > 300, excluding the 4 rostered longs; supersedes the unverified 41):**
**43 total = 10 DONE (all institutional_, closed FAIL) + 2 disabled-in-band (macd_crossover_short,
macd_ichimoku) + 31 PENDING.**

**WORKING ORDER for the pending 31 (per the S6-B2418 owner-decision row, option 1 = icg consumed;
best-cell numbers are SELECTED maxima, a sequencing key only):**
1. **pead_long_high_yoy_growth_only** (0.704, n=422, PF 3.14) — S6-B2418 option 2; a DIFFERENT
   producer chain (earnings/YoY growth), per the council's chain-diversity requirement.
   **DONE - ADMITTED to the roster (B2645/B2646; psr computes 0.9998 post-fix); family CLOSED at B2647 by pre-registered sibling pass. See the FAMILY CLOSED paragraph in the campaign section.**
2. rsi_oversold_with_smart_money_long (0.735, n=618) — ranked higher but FLAGGED in S6-B2418
   (roster-family similarity; consolidate before tune).
3. macd_crossover (0.708, n=422) + macd_fast_crossover (0.646, n=589) — the macd family goes
   through the pre-gate as a unit.
4. avwap_252_breakout (0.640, n=314), force_index_breakout (0.625, n=417),
   r1_break_retest (0.602, n=398), then the remainder of the 31.
The pick is the owner's (S6-B2418 stands OPEN); no launch without it.

### A.6 Grid-stage multiplicity priced + the gradability census, B2676/B2677

*Source lines 3000-3019, verbatim.*

#### GRID-STAGE MULTIPLICITY PRICED + THE GRADABILITY CENSUS (B2676/B2677)

S6-B2638a EXECUTED: offline_level_sweep.py now carries a permutation null
(--null-perms; magnitudes shuffled across fires, identical grid re-graded; maxima are
SYNTHETIC and price the search, never performance; two-arm pin
test_b2676_permutation_null_prices_the_grid). RETRO-PRICE of the pead 390-trial grid
(200 perms, seed 13, output_audit/b2676_pead_null_retroprice.json): observed best IS
1.475 vs null best-of-390 q50 0.905 / q95 1.205 / q99 1.351 -> p 0.005 (0 of 200
reached it) - the pead Step-1 best survives its multiplicity price. CALIBRATION
READING: on this population a 390-trial search manufactures ~1.2 at q95 by luck, so a
bare 1.0 IS bar is inside search-luck range - every future offline campaign should run
--null-perms and read its best against ITS OWN null.

S6-B2638c EXECUTED: scripts/offline_gradability_census.py - 217 actives mapped onto
the persisted keyspace (837 keys, 2,000 stride-sampled trades):
**160 FULLY-FREE / 36 PARTIAL / 21 NEEDS-ENGINE** (b2677_offline_gradability_census
.json). 160 of 217 backlog campaigns are offline-seconds instead of 16-40 engine
hours. Two reader defects self-caught by the L644 hand-read of anchors before quoting:
a head-sample keyspace missed sparse true-only keys, and boolean .get(k, False) gates
are reconstructable with absent=False (the B2674 lesson) - fixed, anchors re-verified.

### A.7 Optimisation population by bucket and family, B2632

*Source lines 3171-3241, verbatim.*

#### OPTIMISATION POPULATION BY BUCKET AND FAMILY (B2632, owner directive 2026-09-07)

**Accounting (derived live at B2632; every term from the registry + config disabled sets +
the measured-band artifact output_audit/b1453_phase_1b_roster.json):**

| bucket | count |
|---|---|
| Active registered | 215 |
| - Roster (qualified, not to optimize) | 7 |
| - institutional_* family (closed, executed grades, B2612-B2628) | 20 |
| **= REMAINING to optimize** | **188** |

**Roster 7 (4 longs + 3 retained short mirrors):** `xs_momentum_top_decile`, `52w_high_breakout_pullback_long`, `xs_momentum_with_smart_money_long`, `smc_breaker_block_long`, `smc_breaker_block_short`, `52w_low_breakdown_pullback_short`, `xs_momentum_bottom_decile_short`

**institutional_* 20 (closed):** `institutional_breakout_confirmation_long`, `institutional_buy_momentum_long`, `institutional_cluster_long`, `institutional_committed_growth_long`, `institutional_high_conviction_long`, `institutional_increased_with_directors_long`, `institutional_insider_combo_long`, `institutional_multi_quarter_persistence_long`, `institutional_oversold_long`, `institutional_persistence_breakout_long`, `institutional_persistence_momentum_long`, `institutional_persistence_oversold_long`, `institutional_persistence_volume_long`, `institutional_persistent_holders_long`, `institutional_recent_init_momentum_long`, `institutional_recent_init_volume_long`, `institutional_strong_conviction_long`, `institutional_volume_confirmation_long`, `institutional_with_directors_long`, `institutional_with_officers_long`

**The 188 remaining, grouped by FAMILY (name-prefix heuristic - a family is CONFIRMED or
split only by the S6-B2627a collinearity pre-gate's measured trade overlap, which runs before
any family's campaign target is picked). Band tags per member: (T) tightening holdout n>300,
(M) mid-band 100<n<=300, (L) low-n 0<n<=100, (-) no graded cell in R5. Split: 29 T / 52 M /
41 L / 66 no-cell. 41 multi-member families cover 138 strategies; 50 are singletons.**

- **smc** (16) [-:4 L:6 M:5 T:1]: `smc_bos_continuation`(-), `smc_bos_retest_entry`(L), `smc_choch_reversal`(L), `smc_discount_long`(L), `smc_equal_highs_sweep_short`(M), `smc_equal_lows_sweep_long`(M), `smc_fvg_retest_long`(-), `smc_fvg_retest_short`(L), `smc_inverse_fvg`(M), `smc_liquidity_sweep_reversal`(T), `smc_mitigation_block_long`(-), `smc_mitigation_block_short`(-), `smc_order_block_bounce`(M), `smc_ote_long`(L), `smc_ote_short`(L), `smc_premium_short`(M)
- **news** (7) [-:4 L:2 M:1]: `news_momentum_long`(-), `news_momentum_short`(-), `news_reversal_long`(-), `news_reversal_short`(-), `news_sentiment_long`(M), `news_sentiment_shift_long`(L), `news_sentiment_short`(L)
- **pivot** (7) [-:5 L:1 M:1]: `pivot_fib_confluence`(-), `pivot_r1_breakout`(M), `pivot_r2_continuation`(-), `pivot_r3_blowoff_short`(-), `pivot_s1_bounce`(L), `pivot_s2_bounce`(-), `pivot_s3_capitulation`(-)
- **donchian** (6) [M:6]: `donchian_10_breakout`(M), `donchian_breakdown_retest_short`(M), `donchian_breakdown_short`(M), `donchian_breakout_long`(M), `donchian_breakout_retest_long`(M), `donchian_breakout_with_smart_money_long`(M)
- **pead** (6) [-:2 M:2 T:2]: `pead_long`(-), `pead_long_high_yoy_growth_only`(T), `pead_short`(M), `pead_short_negative_yoy_growth`(T), `pead_with_insider_confirmation_long`(-), `pead_with_smart_money_long`(M)
- **xs** (6) [-:2 L:3 M:1]: `xs_combined_momentum_high_ivol_short`(M), `xs_combined_momentum_low_ivol`(L), `xs_low_beta_long`(-), `xs_low_beta_with_smart_money_long`(L), `xs_momentum_quality_combined`(L), `xs_quality_top_quintile_long`(-)
- **52w** (4) [-:3 L:1]: `52w_high_breakout`(-), `52w_high_breakout_with_smart_money_long`(-), `52w_high_breakout_with_smart_money_vol_below_long`(L), `52w_low_breakdown`(-)
- **bollinger** (4) [-:1 L:1 M:2]: `bollinger_lower`(M), `bollinger_tight`(-), `bollinger_tight_with_smart_money_long`(M), `bollinger_upper_short`(L)
- **golden** (4) [-:2 L:1 M:1]: `golden_cross_20_50`(L), `golden_cross_50_200`(-), `golden_cross_9_21`(M), `golden_cross_volume`(-)
- **pre** (4) [-:4]: `pre_fomc_long_sleeve`(-), `pre_fomc_quality_momentum_long`(-), `pre_holiday_long`(-), `pre_rebalance_long`(-)
- **rsi** (4) [-:1 L:1 M:1 T:1]: `rsi_overbought_short`(-), `rsi_oversold`(M), `rsi_oversold_with_smart_money_long`(T), `rsi_volume_200ema`(L)
- **avwap** (3) [-:1 M:1 T:1]: `avwap_20high_rejection_short`(-), `avwap_252_breakout`(T), `avwap_50_reclaim`(M)
- **cpr** (3) [M:2 T:1]: `cpr_narrow_bullish`(M), `cpr_narrow_momentum`(M), `cpr_narrow_momentum_short`(T)
- **flag** (3) [-:3]: `flag_bear_retest_short`(-), `flag_bull_long`(-), `flag_bull_retest_long`(-)
- **ichimoku** (3) [L:1 M:2]: `ichimoku_cloud_breakdown`(L), `ichimoku_cloud_breakout`(M), `ichimoku_tk_cross`(M)
- **insider** (3) [-:2 L:1]: `insider_cluster_concentrated_sell_short`(L), `insider_cluster_long`(-), `insider_cluster_with_director_long`(-)
- **macd** (3) [M:1 T:2]: `macd_bullish_with_smart_money_long`(M), `macd_crossover`(T), `macd_fast_crossover`(T)
- **post** (3) [-:2 L:1]: `post_deletion_drift_short`(-), `post_inclusion_drift_long`(-), `post_inclusion_reversal_short`(L)
- **prev** (3) [M:3]: `prev_day_high_break`(M), `prev_day_low_bounce`(M), `prev_day_low_breakdown`(M)
- **supertrend** (3) [-:1 L:2]: `supertrend_ichimoku_adx`(-), `supertrend_macd`(L), `supertrend_macd_short`(L)
- **triangle** (3) [-:1 L:1 M:1]: `triangle_ascending_long`(L), `triangle_ascending_retest_long`(-), `triangle_descending_short`(M)
- **break** (2) [M:1 T:1]: `break_retest_confluence`(M), `break_retest_volume`(T)
- **camarilla** (2) [L:1 T:1]: `camarilla_r4_breakout`(T), `camarilla_s3_bounce`(L)
- **cup** (2) [-:1 L:1]: `cup_and_handle_long`(L), `cup_and_handle_retest_long`(-)
- **doji** (2) [L:2]: `doji_at_resistance_short`(L), `doji_at_support`(L)
- **head** (2) [L:2]: `head_and_shoulders_bottom_long`(L), `head_and_shoulders_top_short`(L)
- **htf** (2) [L:1 M:1]: `htf_aligned_breakout_long`(L), `htf_aligned_breakout_short`(M)
- **judas** (2) [-:2]: `judas_swing_long`(-), `judas_swing_short`(-)
- **mfi** (2) [-:1 L:1]: `mfi_oversold`(-), `mfi_oversold_with_smart_money_long`(L)
- **orb** (2) [-:1 L:1]: `orb_stocks_in_play_long`(-), `orb_stocks_in_play_short`(L)
- **pairs** (2) [T:2]: `pairs_mean_reversion_long`(T), `pairs_mean_reversion_short`(T)
- **parabolic** (2) [M:1 T:1]: `parabolic_sar_flip`(M), `parabolic_sar_flip_short`(T)
- **po3** (2) [M:1 T:1]: `po3_bearish`(T), `po3_bullish`(M)
- **poc** (2) [M:2]: `poc_magnet_long`(M), `poc_magnet_short`(M)
- **squeeze** (2) [-:1 M:1]: `squeeze_breakout`(M), `squeeze_setup_long`(-)
- **stochrsi** (2) [T:2]: `stochrsi_overbought_short`(T), `stochrsi_oversold`(T)
- **three** (2) [T:2]: `three_black_crows_short`(T), `three_white_soldiers`(T)
- **turtle** (2) [L:1 T:1]: `turtle_soup_long`(L), `turtle_soup_short`(T)
- **week** (2) [M:2]: `week_opening_gap_fill_down`(M), `week_opening_gap_fill_up`(M)
- **weekly** (2) [-:2]: `weekly_bias_pullback_long`(-), `weekly_bias_pullback_short`(-)
- **williams** (2) [M:1 T:1]: `williams_r_oversold`(T), `williams_stoch_dual`(M)

- **singletons** (50): `52wh_break_retest`(-), `52wl_break_retest_short`(-), `activist_13d_long`(-), `adx_initiation`(-), `awesome_oscillator`(M), `bb_squeeze_volume`(M), `bullish_engulfing_support`(M), `cmf_flip`(T), `consec_downdays_quality_long`(-), `dc20_break_retest`(T), `death_cross_50_200_volume`(-), `double_bottom_long`(L), `earnings_avwap_reclaim_long`(-), `failed_breakout_2b_short`(-), `force_index_breakout`(T), `gap_and_go_long`(-), `gold_silver_risk_off_long`(-), `halloween_seasonal_long`(-), `hammer_at_support_long`(L), `hull_rsi`(M), `inside_bar_breakout`(M), `inverted_cup_and_handle_short`(L), `january_effect_small_cap_long`(-), `keltner_lower`(-), `m_and_a_target_long`(M), `mmbm_long`(T), `mmsm_short`(T), `monthly_bias_momentum_long`(-), `morning_star`(T), `naked_poc_retest_long`(T), `pocket_pivot_long`(-), `ppo_crossover`(M), `r1_break_retest`(T), `risk_off_bond_equity_short`(L), `roc_burst`(M), `rs_line_sector_leader_long`(-), `rsi21_slow`(-), `rsi9_extreme`(-), `sector_rotation_defensive_long`(-), `shooting_star_short`(L), `short_borrow_trap_avoid`(-), `simple_below_ema_50_short`(T), `stoch_oversold`(L), `tema_dema`(M), `totm_long`(L), `ultimate_oscillator`(L), `value_area_breakout_long`(L), `vix_backwardation_long`(M), `vol_spike_2x_below_ema_50_short`(M), `volume_spike_breakout`(M)

**Family-level reading (the analyze-by-families directive):** the campaign unit is the
FAMILY, not the registration - the institutional closure measured 20 names collapsing to
~1.2 independent bets. Before any family's campaign: run the pre-gate (overlap + band
clustering + the median-exit holdout beside the best-cell key), pick ONE representative,
and let its verdict plus a pre-registered sibling pass close the family, as B2628 did.

### A.8 On-ramp registrations - which strategies each R-row was satisfied for (old §11.1 last column)

*Source: the last column of the old §11.1 table, lines 3458-3467, verbatim.*

| row | Exists today for (as of B3095) |
|---|---|
| R1 | smc, institutional; **candle pair PROMOTED to SPECS at B2897 and NOW CLEAN - family_refusal returns the empty string for both legs as of S6-B2900, FAMILIES 6 -> 8, FAMILY_REFUSALS 2 -> 0, and launch_refusals against the real repo root returns 0 for the pair. The gap MOVED TWICE before closing, which is the gate working rather than a stall: `tools` block lacks [spot_check] -> (B2899 built `scripts/spot_check_candle.py`, MEASURED 120 of 120 sampled rows agreeing across 3 configs and 2 directions) -> `tools.grade` lacks [cube] -> CLOSED at S6-B2900 by `scripts/grade_candle_config.py`. That last gap was NOT a missing string: the leg pointed at `offline_level_sweep.py`, which has no `--cube` flag, requires `--band-ruling`, emits an unsubstituted argv token from `_flag_args`, parses `--production` as a float (the candle wick level is the EMPTY STRING, meaning no bound), demands a status stamp equal to git HEAD, is in-sample by construction so it can never emit the Step-2 gate verdict the battery fails closed without, and pins CUBE/TRADE_LOG to `output_r5_merged_1_7` as MODULE CONSTANTS - so wiring it would have graded the wrong cube while faithfully stamping whichever flags it was handed. The new grader delegates EVERY statistic to `roster_core` (measured: zero self-computed statistics, 12 delegations), takes the graded strategy from the manifest's `strategy_subset` via `run_postconfig.graded_and_riders` rather than by counting strategies - because a long/short pair run in one engine pass puts BOTH legs in one cube (B2721) and a count would refuse the campaign's own shape - and VERIFIES the four CANDLE_* flags against the landed arm's env, refusing on mismatch and on an absent env block. MEASURED end to end on a rider-bearing cube of 85,020 real rows: graded three_white_soldiers alone (41,496 of them), 26 exits ranked, and `run_postconfig.grid_step2_graded` returns True on the emitted grid. **That remainder is now CLOSED at S6-B2904: `scripts/grade_free_levels_candle.py` is wired as the `free_levels` leg on both entries, so P6's free band is graded on every landing (B2569 / #290). It is offline and costs zero engine hours - rsi_14 sits in signals_at_entry for 1596 of 1596 soldiers and 1674 of 1674 crows rows of output_r5_merged_1_7/trade_log.csv, coverage 1.0000 - and it mirrors the producer's STRICT comparison (`rsi_14<60` / `rsi_14>40`, screener.py:2607 and :2637), reproduction-gated at the production bound before any level is graded. MEASURED on the R5 cube, reproduction 1596 and 1674 covered with 0 unverifiable and 0 failed: every free level DEGRADES both legs monotonically as it tightens - soldiers ci_lo 0.035 at 54.42 down to -0.028 at 41.97, crows -0.057 at 45.094 down to -0.247 at 58.812 - so the axis offers nothing on current evidence. THE HONEST LIMIT IS DISCLOSED IN THE ARTIFACT, not papered over: a subset of SIGNALS is not a subset of TRADES (L812), because a tighter bound frees occupancy and would admit trades present in no cube, so every trade count is a LOWER BOUND and the verdicts are candidates rather than admissions. On the R5 cube the correction is UNQUANTIFIABLE - 391,782 of 391,782 occupancy rows carry the pre-B2905 literal stamp - while cubes written after B2905 carry a real per-strategy count.** **DISCLOSED LIMIT (B2883b): the adapter refusal keys on an env knob PLUS a `resim_band` level off production, so it is SILENT on the pre-B2467 entry shape that never split free/resim - MEASURED, `smc_breaker_block_long` carries `resim_band: None` on all 6 params and registers ZERO engine axes, so the most-run engine family in the repo evades this gate entirely. It covers new entries and misses legacy ones; R1 is NOT closed. Widening it to refuse any env knob with no free/resim split would refuse all five smc entries today, which is the refuse-everything failure - that migration is a separate backlogged batch.** |
| R2 | smc, institutional |
| R3 | smc (3 of 4 - no free-levels leg), institutional (4 of 4) |
| R4 | `tighten_breaker_block.py` (smc), `grade_institutional_config.py` (institutional) |
| R5 | `grade_free_levels_institutional.py` (institutional); **`scripts/offline_level_sweep.py` is the GENERIC one (B2638)** - the axis map is an argument, so a new strategy is a new `--axes`, not a new script |
| R6 | `spot_check_trades.py` (smc), `spot_check_institutional.py` (institutional), **`spot_check_candle.py` (candle pair, B2899 - leg A re-derives the anatomy from raw bars and never imports the producer, which is what makes the agreement evidence rather than a tautology)** |
| R7 | `verify_engine_implemented.py` (smc); inline grep in `run_institutional` |
| R8 | ENFORCED for smc + institutional (B2578 knobs, B2579 consumer lists) |
| R9 | institutional |
| **R10 (ADVISORY - NEVER BLOCKING)** | MEASURED on output_r5_merged_1_7: three_white_soldiers rsi_14<60 reproduces the landed set exactly (1596 kept = 1596 landed, coverage 1.0000) and all 4 levels clear the floor 321/273/197/121; three_black_crows_short rsi_14>40 likewise (1674 = 1674) at 470/389/289/171 |

### A.9 Status-view programme counts (old §11.2b3a)

*Source lines 3731-3734, 3767-3774, verbatim.*

as work to start.** L802 records the miss it exists to prevent: a ranking built from the
strategies' properties and none of the ledger's recommended the institutional family, which
was already finished - 9 of the 14 Phase-1B admissions are institutional, and 2 of the 6
strategies named were themselves admitted.

**Tightening candidates by family, largest first (re-measured at B2827 on the B2825 build):**
news_sentiment 6, candle 5, momentum 5, mean_reversion 4, confluence 4, smc 3, then pivot /
volume_profile / pairs at 2 each. **institutional_persistence appears NOWHERE in this table
any more, deliberately:** the "institutional_persistence 5" the B2808-era sentence carried
here were closed-family residue sitting in lanes the pre-B2825 vocabulary could not evict -
measured at B2827, all five are TERMINAL (4 PRUNED-DUPLICATE under the Jaccard-0.70 canonical
rule, 1 CLOSED-NEGATIVE from the b2628 family pass) and zero members of that family remain in
any tightening lane. The institutional family is DONE: worked, judged, admitted-or-discarded.

### A.10 The 38 strategies whose entry condition moved after R5, B2806 (old §11.2b4)

*Source lines 3790-3875, verbatim.*

#### 11.2b4 THE 38 STRATEGIES WHOSE ENTRY CONDITION MOVED AFTER R5 (B2806, owner-directed 2026-09-13)

**Why this list exists.** R5 (`output_r5_merged_1_7`, trade_log dated 2026-07-24) is the
comparison basis for every offline read. A strategy's ENTRY CONDITION - the boolean in
`screener.py` deciding whether it fires on a bar - may have been edited since. Where it
was, R5 records a population the current condition would NOT produce, and any figure read
off those rows describes a strategy that no longer exists in that form.

**MEASURED 2026-09-13** by AST-diffing every `strat_*` function between the R5-era screener
commit `fee970996` and HEAD:

| | count |
|---|---|
| strategy functions at R5 | 219 |
| strategy functions now | 223 |
| present in both | 210 |
| **entry condition CHANGED since R5** | **38 (18.1%)** |
| added since R5 | 13 |
| **unchanged - R5 is a clean basis** | **172** |

**THE 38, by family**

- **smc / ICT (4)** - `smc_breaker_block_long`, `smc_breaker_block_short`,
  `smc_liquidity_sweep_reversal`, `smc_order_block_bounce`
- **Institutional / smart money (6)** - `institutional_committed_growth_long`,
  `institutional_insider_combo_long`, `institutional_volume_confirmation_long`,
  `xs_low_beta_with_smart_money_long`, `xs_momentum_with_smart_money_long`,
  `52w_high_breakout_with_smart_money_vol_below_long`
- **Cross-sectional (3)** - `xs_momentum_bottom_decile_short`,
  `xs_quality_top_quintile_long`, `pairs_mean_reversion_long`
- **Trend / momentum indicators (9)** - `awesome_oscillator`, `cmf_flip`,
  `ichimoku_cloud_breakdown`, `ichimoku_tk_cross`, `macd_ichimoku`, `supertrend_macd`,
  `supertrend_macd_short`, `tema_dema`, `avwap_50_reclaim`
- **Breakout / retest (7)** - `break_retest_volume`, `dc20_break_retest`,
  `prev_day_high_break`, `52wl_break_retest_short`, `52w_low_breakdown_pullback_short`,
  `camarilla_r4_breakout`, `avwap_20high_rejection_short`
- **Patterns / events / other (9)** - `head_and_shoulders_top_short`, `morning_star`,
  `news_momentum_long`, `pead_short_negative_yoy_growth`, `m_and_a_target_long`,
  `risk_off_bond_equity_short`, `simple_below_ema_50_short`,
  `vol_spike_2x_below_ema_50_short`, `pairs_mean_reversion_short`

**THE 38 IS AN UPPER BOUND ON BEHAVIOURAL CHANGE.** The diff counts any code difference, so
a rename or a configurable-span swap is included. MEASURED examples of each kind:

- `institutional_committed_growth_long` changed `price_above_ema_200` ->
  `price_above_ema_{STRAT_EMA_SPAN}`: **identical at the default span 200**, no thesis change.
- `institutional_insider_combo_long` changed `institutional_buy` **OR**
  `insider_cluster_active` -> **AND**: a real tightening.
- `institutional_volume_confirmation_long` gained `stoch_d >= 45.63`: a real tightening.

**ROSTER EXPOSURE: 3 of 14 admitted strategies are in the 38, and 0 of 3 are at risk.** Each
changed BEFORE its admission was graded, so every admission used the current condition -
`smc_breaker_block_long` (artifact 2026-08-30), `institutional_committed_growth_long`
(2026-09-10), `xs_low_beta_with_smart_money_long` (2026-09-11), each with ZERO edits to its
function after its artifact. The other 11 admitted are unchanged since R5.

**HOW THIS BINDS THE WORKFLOW - it is the STEP 0.6 check, made concrete.** Before reading any
R5 figure for a strategy, re-evaluate its CURRENT condition against the persisted
`signals_at_entry` of its recorded fires and state the survival rate. MEASURED for four:

| strategy | R5 fires | still satisfy the current condition |
|---|---|---|
| `turtle_soup_short` (not in the 38) | 1,880 | 1,880 (100.0%) |
| `smc_liquidity_sweep_reversal` | 2,933 | 151 (5.1%) |
| `smc_order_block_bounce` | 1,340 | 0 - the gate key post-dates the cube |
| `smc_breaker_block_long` / `_short` | 948 / 1,598 | 0 / 0 - same reason |

**A LOW SURVIVAL RATE IS NOT A VERDICT ON THE STRATEGY (owner ruling 2026-09-13).** Owner,
verbatim: *"Just because the logic changed for sweep-liquidity strategy and we have just 151
fires it doesn't mean that the strategy is bad or has no edge. It's simply then a question of
varying thresholds within producers to find the best combination. That also qualifies it for
strategy optimization even if it's loosening."*

This corrects a reading filed the same day that called hub-1 "not worth engine hours". The
OFFLINE path is tightening-only BY CONSTRUCTION - a looser level admits bars the cube never
recorded - but the ENGINE has no such limit, and DEPTH over all producer bands INCLUDING
loosening is Priority 1 (11.2b2b). MEASURED on a seeded 120-fire sample of the 2,782
bos-only R5 fires (118 of the 120 were diagnosable; the percentages divide by 118), re-deriving the liquidity primitive at wider clusters: **0.0% gain a sweep
at production 0.01 (the control), 4.2% at 0.02, 10.2% at 0.03** - which scales to roughly
+117 and +284 fires against 151 at production - and those figures are a LOWER BOUND (S6-B2810d): a bar carrying a sweep at 0.02/0.03 plus a CHoCH-only confirmation never fired under the OLD gate, is absent from the cube, and is invisible to this measurement. A knob that plausibly triples the fire count
is a depth axis, not a reason to skip the strategy.

**Rule.** A strategy in the 38 is NOT disqualified and NOT trusted on its R5 numbers. It gets
the survival check first, the result recorded in its spec `note` and queue row, and - where
the current condition is rare - the LOOSENING half of its producer bands scheduled as an
engine depth sweep rather than treated as a dead end.

---

## B. smc FAMILY (the breaker pair is FINALISED and ADMITTED - owner 2026-09-03 / 2026-09-12)

### B.1 Worked example - smc_breaker_block_long, B1500-B1510 (old §7)

*Source lines 646-734, verbatim.*

#### 7. WORKED EXAMPLE — `smc_breaker_block_long` (B1500-B1510)

> **B2117c ANNOTATION:** this worked example was built against the STATE breaker gate
> (`smc_breaker_block_bullish`). **B2114 (owner-approved via the A1 design section 4)
> converted both breaker legs to the retest-EVENT keys
> (`smc_breaker_block_*_retest_recent_5d`)** - the STATE reference cube
> (`output_b2114_ref`) is the comparator. The example's METHOD stands; its gate
> expressions describe the retired anchor.

The first strategy taken end-to-end. Recorded because the method's failure modes only became
visible by running it.

#### 7.1 What was found

**The gate looked untunable and had 6 producer parameters behind it.** `fires = breaker_bullish AND
price_above_ema_200` — two booleans, no numbers. Following each to its producer surfaced
`swing_length`, `close_mitigation`, `tail N`, OB-age recency, the break test, and EMA `span`.

**The signal was saturated.** `smc_breaker_block_bullish` fired on **124 of 124 bars** on AAPL.
Instrumenting the QUALIFYING EVENT rather than the aggregate rate explained why: it is an `OR` over
the last 20 order blocks with **no time limit**, so one block aged 294-469 bars, with price 7.5-60%
away, latches TRUE forever. `tail(20)` is a COUNT window where a TIME window was intended
(S6-B1500a). Same class as B654 `cpr_narrow` (87% True) and B655 `supertrend_bullish` (99.19%).

**Two populations, cleanly separable.** Across 5 tickers: latches at 17-54% distance and 343-407
bars old; true retests at 0.8-0.9% and 49-133 bars. An empty gap on BOTH axes (distance 3-7%, age
134-294), and the axes agree on which bars are which — that gap is what set the bands.

**The tightening DIRECTION was backwards.** A breaker block is a RETEST, so the lever is an UPPER
bound on distance, not a lower one. The original framing would have selected harder for the latches
(L359).

#### 7.2 Result

**0 of 200 combinations passed, across 3 of 6 applicable producers.**
24 gradable, 164 NO_EXIT_SELECTABLE, 12 BELOW_POWER_FLOOR.

| knob | effect |
|---|---|
| OB-age cap <=180 | 352 -> 109 fires, Sharpe **0.473 -> 0.563** — the filter genuinely works |
| `close_mitigation=True` | helps in **12 of 12** matched cells, median **+0.005**, best **+0.059** |
| `tail N` | **inert** — the qualifying event is always among the newest 3 |
| `break_pct_max` (owner-approved NEW-GATE) | **0 of 160 combinations gradable** — economically the cleanest discriminator, statistically unusable at n=352 |

**All 24 gradable cells fail on `pooled_sharpe` alone**; the other five gates pass everywhere. The
best cell reaches 0.617 and then fails TWO gates, because the filtering that lifted the ratio cut
holdout n to 115 and PSR reads sample size.

**The decisive number is not Sharpe.** The R5 baseline's `ci_lo` is **-0.034**. Since a subset
cannot have a tighter confidence interval than its parent, no tightening can produce a subset whose
interval excludes zero. That is a stronger argument than the Sharpe gap because it concerns sample,
not effect size (S6-B1509b).

#### 7.3 Cost model, measured

| quantity | value |
|---|---|
| full factorial | **4,000** |
| subset-safe subspace (derives free per run) | 200 |
| **distinct engine runs** | **20** (4 `swing_length` x 5 EMA `span`) |
| **measured: 1 ticker x 1 config, full window** | **~35 min** (2.11 s/sim-day x 1,003 days) |
| 20 configs at ONE ticker | ~12 h |
| multi-ticker slope | **UNVERIFIED — S6-B1508a** |

**Deliberately not extrapolated to 161 or 503 tickers.** An earlier producer-only estimate came in
**9x light** against the first real engine measurement (L367); per-sim-day cost may amortise across
tickers rather than scale linearly, and a ~6-minute run at 10 tickers settles it.

#### 7.4 Universe finding

The SP50 subset (top 50 by market cap; **50/50 reconciled against T1a, 50/50 with cached OHLCV**)
retains only **31 of 352 fires across 11 of 50 tickers**. All 40 combinations returned
NO_EXIT_SELECTABLE — not a bad result, NO result. **Measure the retention ratio BEFORE running under
any universe restriction, and halt below the gates' n-floor** (L365, S6-B1505c). Two disclosed
limits on the subset itself: only 249 of 503 T1a actives carry `market_cap`, so it is the top 50 of
249 rankable; and selection uses TODAY's cap over a 2022-2026 window, which is survivorship-
flavoured — acceptable for tuning, not for a verdict (S6-B1504a/b).

#### 7.5 What this example changes about the method

1. **Start at the producer layer, always.** The gate expression is not the tunable surface.
2. **Instrument the qualifying event before tuning anything.** Saturation usually means a stale
   member of a disjunction is latching, not that a threshold is loose.
3. **Classify every parameter subset-safe vs fire-adding first.** It decides both the cost model
   and what can be graded offline.
4. **Check retention before restricting the universe.**
5. **A strategy can be un-rescuable for sample reasons rather than edge reasons** — `ci_lo` < 0 on
   the baseline is a stop sign that no amount of tightening addresses.


### B.2 Config assignments as RUN, S6-B1537b (old REFERENCE — ENGINE CONTROLS)

*Source lines 2093-2117, verbatim.*

#### Config assignments as RUN (S6-B1537b, recovered B1915)

The table above gives the sweep knobs and their DEFAULTS. It never recorded
which value each config actually ran, which is the fact `S6-B1537b` says must
never be re-asked. **Recovered from the run's own record,
`output_audit/b1576_par.log`** — not from a plan, a note, or memory:

| config | `SMC_SWING_LENGTH` | `STRAT_EMA_SPAN` | exit | cube rows | wall |
|---|---|---|---|---|---|
| `output_cfg1` | `20` | `200` | 0 | 8,581 | 11,891 s (198.2 min) |
| `output_cfg2` | `10` | `50` | 0 | 10,921 | 11,973 s (199.6 min) |

**`cfg1` is the production anchor** — both knobs at their defaults — so cfg1 vs
cfg2 moves BOTH knobs at once and is not a single-variable comparison. Two
later cubes, `output_w1_sw20_span21` and `output_w1_sw20_span50`, vary the span
alone against `sw=20`.

**Timing measured B1915 from `b1576_cfg1.log` / `b1576_cfg2.log`:** end-to-end
198.1 / 199.5 min, of which the day loop is 195.9 / 197.3 and post-processing
is **2.2 / 2.1 min — 1.1%**. Post-processing is NOT on the slow path, and
re-costing the 20-config sweep on end-to-end rather than day-loop moves it
**32.9 h → 33.3 h (1.2%)**. That costing assumes the **measured** 2-way
concurrency; **3-way and above is unvalidated pending the peak-RSS measurement
(`S6-B1552a`)** — a wall-clock that divides by N says nothing about N copies
fitting in RAM.

### B.3 Demand pruning - measured effect on one strategy (old REFERENCE — WHAT GETS SKIPPED)

*Source lines 2147-2154, verbatim.*

**Measured effect on `smc_breaker_block_long` (1 strategy):**
- Technical: **32 of 33 producers skipped**, 512 → 46 keys, 95.8pct off `compute_all_signals`
- SMC: **3 of 6 primitives skipped** (`retracements` 46.7pct + `fvg` 28.1pct + `bos_choch` 18.1pct of
  SMC cost), 91.5pct off `compute_smc_signals`. `ob`, `liquidity`, `swings` always run.

**SMC redundancy is automatic.** 22 strategies read `smc_*` keys; each keeps exactly the primitives
it needs — verified on `smc_fvg_retest_long` (keeps fvg), `smc_ote_long` (keeps bos_choch +
retracements), `smc_bos_continuation` (keeps bos_choch).

### B.4 Step-2 slate - per-config cost and the applied slate (old STEP 2 ENTRY)

*Source lines 898-922, verbatim.*

**COST, PROJECTED PER CONFIG - NOT FROM THE MEDIAN (S6-B2364).** Source:
output_audit/serial_chain.log, 26 START/DONE timestamp pairs. Step-1 durations at identical
ticker-years range 1.32h (sw30sp50) to 4.04h (sw50sp20), median 1.68h - so runtime is NOT
purely ticker-year-driven and a median-scaled figure is wrong for a SELECTED slate. Scaling
each config by ITS OWN base at 544x4y over 200x1y = 10.88x:

| config | step-1 | step-2 projected | 5h legs |
|---|---|---|---|
| sw50sp50 | 1.71h | **18.7h** | 4 |
| sw30sp150 | 1.59h | **17.3h** | 4 |
| sw50sp20 | 4.04h | **43.9h** | 9 |
| **top-3 serial** | | **~80h (3.3 days)** | |
| top-2, dropping sw50sp20 | | ~36h (1.5 days) | |

**The median-based figure said ~55h and understated by ~25h**, because the third-ranked
config is also the SLOWEST of the 26 - selection on `is_ci_lo` is not independent of runtime.
Same shape as L708: a statistic computed over a population and applied to a selected subset.
**Still an ESTIMATE** - linearity in ticker-years is assumed, and the 1.32-4.04h spread at
constant ticker-years is direct evidence that assumption is imperfect. The first cube settles it.

Applied to the completed b2197 program this yields, in order: **sw50sp50 (+1.250), sw30sp150
(+1.214), sw50sp20 (+0.930)** - the top 3 that advance. The next two under the old
5-slate rule were sw30sp20 (+0.816, first holder of the triplicate signature; sw30sp50 and
sw30sp100 collapse into it) and sw50sp9 (+0.724); both are recorded here so a later
widening does not have to re-derive them.

### B.5 Waterfall instance and cost profile (old STEP 2 EXECUTION)

*Source lines 972-974, 984-987, verbatim.*

**SMC INSTANCE (the campaign this was ruled on, DATED - not the procedure):**
`<C1>`=sw50sp50, `<C2>`=sw30sp150, `<C3>`=sw50sp20, `<K>`=300,
`<STRATEGY>`=`smc_breaker_block_long`.

**COST PROFILE.** Best case 18.7h (config 1 qualifies). Then 36.0h. Worst case 80.0h (all three run
and none qualifies). The waterfall is therefore **never more expensive than the flat top-3 slate and
usually cheaper** - and the rank order happens to be cost-favourable, because the 43.9h config sorts
LAST, so it is only paid for if the two cheap ones both fail.

### B.6 Decisions ruled - all six, and the 2026-08-30 rulings, verbatim

*Source lines 1000-1079, verbatim.*

#### DECISIONS RULED - ALL SIX (owner, 2026-08-29, S6-B2375)

**D1 - RULED: ROBUST. [SUPERSEDED 2026-08-30, S6-B2409 - preserved as history.]** *"D1 robust that
said the config runs to be run in its entirety."* Two things: the stop condition was **ROBUST, not
bare PASS** - a qualifier whose holdout-Sharpe margin was below the 0.333 selection-noise floor was
PROVISIONAL and did **not** stop the waterfall; and **a config always runs to completion** - all
300 combinations are graded before the stop test, so the waterfall never halts mid-config.
**The 2026-08-30 ruling retired the ROBUST half in its entirety** (*"noise floor is 0.333 meaning
that the result has to be more than 1.333 in the holdout period to qualify. Remove the 0.333
selection-noise floor requirement in its entirety"*): the stop condition is now bare PASS over the
six gates. The run-to-completion half of D1 STANDS. Note for the record (L633, disagreement stated
once): D2's no-BH-FDR ruling was recorded as partly weighing on the D1 ROBUST hurdle; with that
hurdle retired, `psr >= 0.95` is the remaining significance-style control on a qualifier.

> **CONSEQUENCE RESOLVED BY THE SAME RULING.** The flagged case - a program terminating NEGATIVE
> while holding a gate-clearing cell - can no longer occur: a gate-clearing cell now stops the
> waterfall itself. Config 1's qualifier (retained by ruling 2 of 2026-08-30, S6-B2410) closes the
> question S6-B2407 raised.

#### DECISIONS RULED 2026-08-30 (S6-B2409 / S6-B2410) - the floor retired; the qualifier retained

**RULING 1 (S6-B2409), owner verbatim:** *"noise floor is 0.333 meaning that the result has to be
more than 1.333 in the holdout period to qualify. Remove the 0.333 selection-noise floor
requirement in its entirety."* Implemented same day: `roster_core.robust_status` ->
`qualifier_margin` (margin as a plain number, no floor, no label); `SELECTION_NOISE_FLOOR` deleted
from the roster builder; the grid payload's `provisional_qualifiers` key -> `qualifiers` (every
PASS row); the postconfig renderers no longer frame any value against a floor; pins rewritten
(test_b2409_*). My prior recommendation of the floor as the grid-stage selection-noise control is
recorded as overruled (L633 - stated once, ruling governs).

**RULING 2 (S6-B2410), owner verbatim:** *"Lets retain the break_pct_max 0.02, close_mitigation
True, age_bars_max None, exit time_stop_10d, tail_n (20) combination."* That is config 1
(sw50sp50)'s qualifying parameter set at its tail_n=20 member - `smc_breaker_block_long`, P1
swing_length=50, P6 span=50, close_mitigation=True, break_pct_max=0.02, age_bars_max=None,
tail_n=20, exit `time_stop_10d`; holdout sharpe 1.152, profit factor 1.937, sortino 1.925, psr
1.0, holdout_n 41, full_period_n 180 (S6-B2399 grid). The three passers were ONE parameter set
differing only in tail_n {10, 20, 2}; the owner's pick resolves that tie explicitly (#165 - no
criterion of mine).

**CONSEQUENCE UNDER THE AMENDED WATERFALL:** config 1 holds a qualifier, so **the stop condition
is MET - configs 2 and 3 are not run** and `smc_breaker_block_long` closes POSITIVE for Step 2.
S6-B2407 (the PROVISIONAL-worth question) closes as mooted. Engine implementation of the retained
combination (battery judgment step 7_implement_in_engine) is ticketed S6-B2411 - the retention
ruling approves the parameter set; the wiring is follow-on work, not auto-executed.

**ROSTER-DOCUMENT ADMISSION (S6-B2413, owner instruction 2026-08-30).** The retained combination
is rendered in PHASE_1B_ROSTER.md under *Step-2 admissions (owner-ruled)* - identity from
`output_audit/phase_1b_step2_admissions.json`, metrics re-derived at render time from the b2399
grid artifact by exact combination+exit match (never hand-copied), refuse-loud when the evidence
row cannot be located or did not PASS. This closes S6-B2411's roster-integration part; its engine
wiring and battery judgment steps remain open.

**D2 - RULED: no BH-FDR.** *"this doesn't apply. Apply config runs we will analyze the 300
combinations and select the one that passes all gates. If its multiple combinations, we select the
one with the best sharpe. No bh fdr needed here."* No multiplicity correction is applied across a
config's 300 combinations. **My recommendation was the opposite and is recorded as overruled** (L633:
the disagreement is stated once, then the ruling governs). **Two things weigh in the ruling's
favour and are worth recording**, since they were not part of my original framing: the D1 ROBUST
requirement is itself a substantial hurdle beyond bare gate-clearing, and `psr >= 0.95` is already a
significance-style gate on the Sharpe estimate - so the procedure is not uncontrolled, it simply
controls selection by MARGIN rather than by family-wise error rate.

**D3 - RULED: best Sharpe.** Where several combinations qualify, **the highest Sharpe advances**.
This supersedes the production-closest convention I recommended. *Reading made explicit:* "Sharpe"
here is the **holdout pooled Sharpe** - the gated quantity at `roster_core.py` `pooled_sharpe`, not
the in-sample `is_sharpe` Step 1 ranked on. **Note this is coherent with D1 rather than in tension
with it:** ROBUST is defined BY the Sharpe margin, so the best-Sharpe qualifier is also the one most
likely to be ROBUST.

**D4 - RULED: confirmed.** The waterfall supersedes the ranked-list goal recorded at S6-B2242. Under
it, a config-1 stop means configs 2 and 3 are never measured and **no cross-config ranking will
exist**. Accepted.

**D5 - RULED: approved.** Order stays the mechanical rank order - sw50sp50, sw30sp150, sw50sp20 -
which is also cost-favourable, since the 43.9h config sorts last and is paid for only if both cheap
ones fail.

**D6 - RULED: closes this strategy.** If all three fail, `smc_breaker_block_long` closes NEGATIVE and
the program moves to the next of the 207-strategy optimisation backlog. **The METHOD is not on
trial** - the negative result is evidence about this strategy.

### B.7 Step-2 pre-triage - the worked example (old STEP 2 PRE-TRIAGE)

*Source lines 1082-1127, verbatim.*

#### STEP 2 PRE-TRIAGE - EXECUTED, AND THE METHOD CHANGED (S6-B2369)

**MANDATORY before any Step-2 cube, PER CAMPAIGN (B3089).** It is not a
one-time step: it projects THIS family's Step-1 `full_period_n` past THIS
campaign's trade floors, so a run recorded for one strategy says nothing about
another. The smc record below is the WORKED EXAMPLE and the method; every new
family runs its own and records the result beside it. **The text previously
read "It has now been RUN, and the answer is recorded here", which for any
reader outside the smc campaign asserted a mandatory gate had already passed.**

**THE METHOD CHANGED, and this supersedes the `measure_fire_count.py` step approved earlier the same
day.** That tool sweeps only 2 of the 6 config axes and counts ENTRY FIRES, an upper bound. The
Step-1 grids already on disk carry `full_period_n` **per combination, for the exit each combination
actually selected, across all 6 axes** - a strictly better instrument requiring no engine run. Two
findings made this possible and are worth recording:

- **Every Step-1 `holdout_n` is EXACTLY 0 - all 5,354 gradable rows across all 26 grids.** Step 1
  runs `2024-05-05 -> 2025-05-05`, ending exactly at `HO_START`, so `roster_core.holdout()` returns an
  empty frame BY CONSTRUCTION. **Therefore `PASS: 0, FAIL: 0` across all 7,800 Step-1 combinations is
  a STRUCTURAL fact about the window, not a quality verdict** - the gate branch has never executed in
  this program, and no Step-1 artifact says anything about whether a combination can clear a gate.
- `full_period_n` IS populated at Step 1 (over its 200 ticker-years), so it projects.

**THE PROJECTION.** Step-1 scope 200 ticker-years; Step-2 full period 544 x 4 = 2,176 (**10.88x**) and
Step-2 holdout 544 x 1 = 544 (**2.72x**). A combination needs Step-1 `full_period_n` > 6.9 for the
75 bar and > 5.5 for the 15 bar, so **the full-period bar binds**.

| config | gradable of 300 | worst `full_period_n` | projects to full / holdout | clear BOTH floors |
|---|---|---|---|---|
| sw50sp50 | 100 | 10 | 109 / 27 | **100 of 100** |
| sw30sp150 | 194 | 11 | 120 / 30 | **194 of 194** |
| sw50sp20 | 100 | 10 | 109 / 27 | **100 of 100** |

**RESULT: 394 of 394 gradable combinations across all three configs project past both trade floors,
the WORST by a 45% margin.** The pre-triage excludes nothing. **Its real value is the inversion it
delivers: the trade floors will NOT be what stops these configs - the four STATISTICAL gates
(pooled_sharpe, profit_factor, sortino, psr) will decide, one way or the other.** This contradicts
the earlier expectation, recorded here so it is not repeated, that the thin-n leaders were the ones at
risk of failing the trade floors.

**LIMITATION, stated so the projection is not over-read:** it assumes the measured 2024-25 fire rate
holds across 2022-2026. **No Step-1 config ran a single day of 2022-23** - that era was excluded until
this same day's ruling admitted it - so the rate in the added two years is UNMEASURED, and 2022 in
particular was a distinct regime. If the rate there is materially lower the projection falls; the
worst margin is 45%, so the rate would have to be roughly a third of the 2024-25 rate in the added
years before the floor binds.

### B.8 Step 2 VALIDATE - the three configs (old STEP 3; this heading read "Step 3 validate" until B3105)

*Source lines 1656-1669, verbatim.*

**THE THREE CONFIGS - SMC INSTANCE (B3089: this is a dated result, not the
procedure).** Derived by the mechanical rule in STEP 2 ENTRY over 26 of 26 smc
Step-1 grids on `step1_ranking[0].is_ci_lo`. Any other family re-derives its own
slate by the same rule; see THE CANDLE INSTANCE below for a second worked
derivation.

| order | config | is_ci_lo | is_sharpe | fires | exit chosen |
|---|---|---|---|---|---|
| 1 | **sw50sp50** | +1.250 | 4.301 | 14 | time_stop_10d |
| 2 | **sw30sp150** | +1.214 | 4.807 | 11 | time_stop_10d |
| 3 | **sw50sp20** | +0.930 | 3.915 | 14 | time_stop_10d |

Recorded so a later widening need not re-derive them: sw30sp20 (+0.816, first holder of a
triplicate signature - sw30sp50 and sw30sp100 collapse into it) and sw50sp9 (+0.724).

### B.9 Step-2 launch instance b2399 - spec and runtime (old STEP 3.2 / 3.3)

*Source lines 1852-1854, 1868-1876, verbatim.*

**SMC INSTANCE (b2399, historical - smc_breaker_block is finalised):** wave b2399_step2_sw50sp50,
arm env SMC_SWING_LENGTH=50 and STRAT_EMA_SPAN=50 (backtest/config.py:2473 reads SMC_SWING_LENGTH).
It predates phase-table injection, so it typed tickers_file and window.

**SMC INSTANCE (b2399, historical):** two heartbeat readings four minutes apart, uncontended -
sim_day_index 6 -> 9 across elapsed_hours 0.2668 -> 0.3335, **3 sim-days in 4.00 minutes = 1.333
min/day at pool_workers 10**, 22.4 h for the window against a manifest projection of 18.7 h scaled
from Step 1, about 20 percent optimistic. **That first attempt was stopped on commit exhaustion**
(owner ruling, option b): PowerShell could not start (Windows 0x5AF, *The paging file is too small
for this operation to complete*), a plain file read raised MemoryError, and GlobalMemoryStatusEx
read **2.08 GB pagefile available at 93 percent load**, then 46.49 GB at 50 percent after the stop.
It relaunched at pool_workers 6, max_legs 10. Those readings were taken against a 63.63 GB commit
limit this box no longer has (47.63 GB after the 2026-09-23 restart).

### B.10 The battery on the first family - accepted asymmetry, spot-check scope, engine knobs (old MANDATORY POST-CONFIG ANALYSIS)

*Source lines 2453-2506, 2512-2532, 2540-2551, 2646-2673, verbatim.*

**ACCEPTED ASYMMETRY - RESTATED 2026-08-21 (owner ruling (b)).** The 2026-08-17 version of this
note said cfg1/cfg2 were degraded *"while the 18 remaining configs carry a live one"*. **That was
false, and the correction matters more than the acceptance.**

`exit_regime_flip` needs TWO inputs - `regime_by_date` and `regime_at_entry` - supplied in two
separate batches. MEASURED via `rc.measure_degraded_exits` on **all four existing cubes**:

```
output_cfg1              time_stop_20d == regime_flip     written Aug 15
output_cfg2              time_stop_20d == regime_flip     written Aug 15
output_w1_sw20_span21    time_stop_20d == regime_flip     written Aug 18 13:21
output_w1_sw20_span50    time_stop_20d == regime_flip     written Aug 18 13:21
```

**Wave 1 is degraded too**, because it ran hours BEFORE B1682 - whose own commit title reads
*"I fixed ONE OF THE TWO things the exit needed, and called it done"*. B1622 supplied the first
input; B1680 then found the fix had never run.

**OWNER RULING 2026-08-21: accept it.** Not re-running wave 1 (~5.8 h) or cfg1/cfg2 (~6.6 h).

**What this commits us to, stated so nobody re-derives it:**

- **All four existing cubes carry `regime_flip` as a 20-day time stop**, i.e. a duplicate of
  `time_stop_20d` under another name. Their effective exit family is **25, not 26**.
- **Every config run from now carries a LIVE `regime_flip`** - both inputs are in the code
  (`backtest.py:2650` sets the field, `:3106` passes it, `exit_strategies.py` injects both).
  **FALSIFIED AT FIRST MEASUREMENT 2026-08-22 (B2018, S6-B2018a P0).** The two first
  post-B1682 cubes (`output_b2016_e1_sw10`/`sw20`) STILL collapse `time_stop_20d ==
  regime_flip`: every regime_flip row exits via the cap branch (`regime_flip_max_days_20`),
  and `regime_changed_during_hold` is `'no'` on all 4,472 sw10 rows while 27 of 172 holds
  span one of the 6 in-window regime transitions. "Both inputs are in the code" was a
  code-presence claim; the runtime says the flip is never seen. Not fixed mid-E1 (frozen
  code keeps arms comparable; the collapse is identical in every arm).
  **FIXED 2026-08-23 (B2043, S6-B2018a)** after the drop-E1 ruling dissolved the hold: the map
  now rides in the pool task payload (the never-called setter and its orphan global are
  DELETED), the flip branch is pin-proven end-to-end through run_exit_comparison, detail rows
  record a real `exit_regime`, and exit_context no longer fabricates "no" for
  regime_changed_during_hold (absent reads "unknown"). Every pre-B2043 cube remains cap-only;
  cubes from now carry a LIVE flip branch - the comparability note above still governs.
- **Therefore `regime_flip` is NOT comparable between the four existing cubes and any later one.**
  Rankings are unaffected - no `regime_flip` appears in either wave-1 top-10 - so what is lost is
  comparability on that one exit, not the identity of the winners.
- **Never quote "best of 26" for these four.** `roster_core.measure_degraded_exits(cube)` MEASURES
  it from any cube, so this needs no date bookkeeping:

```bash
python -c "import sys;sys.path.insert(0,'.');import scripts.roster_core as rc,pathlib; \
  print(rc.measure_degraded_exits(rc.load_cube(pathlib.Path('output_cfg<N>/trade_exit_detail.csv'))))"
```

MEASURED 2026-08-17 on cfg2: **3 collapsed pairs**, not one -
`atr_trail_mae_conditional`==`atr_trail_1x`, `reverse_signal`==`atr_trail_mae_conditional`,
`time_stop_20d`==`regime_flip`. That independently reproduces the known **26 exits -> 23
effective** (L460). **Never quote "best of 26" without running this first.**

**SCOPE, verified against code (B1631):**

| leg | what it does | file |
|---|---|---|
| re-derivation | P1-P6 rebuilt from raw parquet under PIT, calling the vendored LIBRARY | `spot_check_trades.py:58` |
| **engine** | **`compute_smc_signals` called at the same bar with the config's own parameters** | **added B1631** |
| execution | entry is a real trading day, exit >= entry, `hold_days` matches the calendar distance, `pnl_pct` sign-consistent | `spot_check_trades.py:101` |

**OHLCV-only is CORRECT here, and not by luck.** `smc_breaker_block_long` has exactly two gates -
`smc_breaker_block_bullish` and `price_above_ema_{span}` - both OHLCV-derived, and under
`--cube-isolation` `backtest.py:2379-2380` sets `size_pct = CUBE_ISOLATION_SIZE_PCT`, bypassing
tier sizing. That matters because tier GATES ENTRY otherwise (LOW -> 0.0 size -> the trade is
SKIPPED, L418/B1544), which would make `smart_money_score` an unchecked entry input.
**At Phase 1B, with tier sizing live and the full roster running, OHLCV-only coverage is NOT
sufficient** - the smart-money leg re-enters the entry path and must be checked too.

**Two legs could only say THAT they disagreed.** Adding the engine makes it three-way, so a
disagreement localises: engine+cube agreeing against the re-derivation means the CHECKER is wrong
(L457); re-derivation+engine agreeing against the cube means the RUN is wrong.

**Expected: 100pct agreement on all three, 0 execution failures.** Anything less is a finding.

Step 4 is a STANDARD, not a check written for one strategy. OHLCV-only coverage is complete for
`smc_breaker_block_long` because it reads two price-derived signals - **a property of the STRATEGY,
not of the check.** The rest of the roster reads smart-money, news, earnings, short-interest,
index-event and filing signals, and an OHLCV-only re-derivation would certify those **without ever
reading the input that gates them**, producing output identical to a real verification.

MEASURED across the roster: **185 of 222 strategies have at least one input the spot check cannot
verify**; `smc_breaker_block_long` is in the 37 that pass, so THIS sweep is covered - proven, not
assumed. The gate is fail-CLOSED: an unclassified key counts as unverifiable, because an
unrecognised input is precisely the one nobody thought about.

**Before the spot check certifies any strategy, this must exit 0.**

**STATUS 2026-08-17 (B1617 re-verified): all 6 swept parameters REACH the engine.** When this
step was written, four did not - the history is kept because it is what the step exists to catch.

| | status | env knob |
|---|---|---|
| P1 `swing_length` | **IMPLEMENTED** | `SMC_SWING_LENGTH` |
| P2 `close_mitigation` | **IMPLEMENTED (B1616)** | `SMC_OB_CLOSE_MITIGATION` |
| P3 `tail_n` | **IMPLEMENTED (B1616)** | `SMC_OB_TAIL_N` |
| P4 `age_bars_max` | **IMPLEMENTED (B1616)** | `SMC_BREAKER_AGE_BARS_MAX` |
| P5 `break_pct_max` | **IMPLEMENTED (B1616)** | `SMC_BREAKER_BREAK_PCT_MAX` |
| P6 `ema span` | **IMPLEMENTED** | `STRAT_EMA_SPAN` |

*Until B1616 the last four existed ONLY in the offline grader. cfg2's graded winner - 68 fires at
Sharpe 2.239 - would have run live as 420 fires at Sharpe 0.789 with a different exit method,
because the engine applied neither cap. That is `regime_flip` (L461) moved from exits to entry
gates.*

**Because they are now real engine knobs, the remaining admission step is a REPRODUCTION CHECK
that was previously impossible:** re-run the config with the candidate's env knobs set, and confirm
the cube reproduces the graded fire set exactly. **Admission without it ships a backtest nobody has
executed.**

**BLAST RADIUS - set a knob and you move more than one strategy** (MEASURED B1617):
`SMC_OB_TAIL_N` and `SMC_OB_CLOSE_MITIGATION` reach **5** strategies (both breaker legs, both
mitigation-block legs, `strat_pre_rebalance_long`), `close_mitigation` also alters `ob_df` and so
`strat_smc_order_block_bounce`; the two breaker caps reach **2** (LONG and SHORT). Harmless while
the sweep runs ONE strategy under `--cube-isolation`; at Phase 1B, with the full roster in one run,
a knob tuned for the long leg would silently retune five other strategies. S6-B1617b.

### B.11 smc family campaign - pre-gate, wave-1 bands, hub-1 Step 1 (B2690-B2694)

*Source lines 3098-3169, verbatim.*

#### SMC FAMILY CAMPAIGN OPENED - PRE-GATE VERDICT: TWO HUBS + INDEPENDENTS (B2690, owner word 2026-09-11)

Owner word 'Lets start with smc family'. Pre-gate run on the 15 pending members
(breaker_block pair FINALISED and excluded; bos_retest_entry is a funnel qualifier,
roster row 6) - output_audit/b2690_smc_pregate.json, 105 pairs measured, 64 with shared
entries. STRUCTURE: NOT a uniform collapse - a HUB pattern:
- CLUSTER A, hub smc_liquidity_sweep_reversal (T, 2,933 trades / 570 holdout): CONTAINS
  bos_continuation 100pct, discount_long 86pct, premium_short 77pct, equal_highs_sweep
  64pct, ote_long 62pct, ote_short 54pct of those members' trades.
- CLUSTER B, hub smc_order_block_bounce (T, 1,340 / 352): contains mitigation_block
  short 82.5pct / long 80pct (5 and 40 trades - both sub-gate anyway); premium_short
  47pct, discount_long 45pct shared with it.
- QUASI-INDEPENDENT: inverse_fvg (M, 953/231), equal_lows_sweep_long (M, 382/113,
  ~zero overlap), choch_reversal (551/95), fvg_retest_long (61/17, best-exit HO 2.492 -
  thin), fvg_retest_short (288/60).
Best-vs-median exit holdout gaps are wide family-wide (selection inflation visible on
the artifact's face). CAMPAIGN PLAN (B2628 pattern, bands owner-reviewed before any
Step-1 per 11.2c): WAVE 1 = two hub campaigns - liquidity_sweep_reversal and
order_block_bounce, both T-band and offline-free per the B2677 census - each with the
11.2b2 two legs (depth knobs + companion breadth) and contained-sibling pre-registered
passes; WAVE 2 = inverse_fvg + equal_lows_sweep_long; the thin L-band members ride
their hubs' verdicts or wait for the next cube. NEXT: Step-0 knob inventory for the two
hubs, then the band proposal to the owner.

#### SMC WAVE-1 BAND PROPOSAL - AWAITING OWNER REVIEW (B2691, 11.2c gate)

Companion screen for the smc family run IS-only (6,128 entries, 650 signals, one
BH-FDR pass per exit): 100 ts10 + 255 bept survivors, 56 consistent under both
(b2691_smc_companions_{ts10,bept,consistent}.json). PROPOSED Step-1 bands, offline,
levels = retention quantiles 0.2/0.4/0.6/0.8 on each hub's OWN fires at grid time,
all exits with npt barred from selection, per-leg grading, null-perms priced:

HUB 1 smc_liquidity_sweep_reversal (T, 2,933/570) - DEPTH: confirmation-arm split
{either(prod) / choch-only / bos-only} x leg {long/short} (boolean subset-safe
splits; the gate is boolean-only so leg/arm splits ARE the depth axes). BREADTH (one
rep per survivor cluster): monthly_momentum_6m >=, bb_20_20_bandwidth <=,
vp_close_near_poc_pct <=, atr_pct <=, bullish_engulfing =True (long leg only,
thesis-aligned reversal candle), gap_up_2pct =False.

HUB 2 smc_order_block_bounce (T, 1,340/352) - DEPTH: rsi_14 threshold band long
{45(prod), 40, 35, 30} / short {55, 60, 65, 70} (persisted numeric, subset-safe
tightenings) x leg split. BREADTH: same axes minus the engulfing.

Wave-1 trials ~1,300 per hub; multiplicity priced per grid (the B2676 null pattern).
Contained-sibling pre-registered passes ride each hub verdict (B2628). NOTHING RUNS
until the owner's band word; Step-2 needs its own word.

#### SMC HUB-1 STEP-1 LANDED (B2694, owner band word 'Lets proceed with step 1')

scripts/smc_lsr_step1.py on the approved 11-row band: reproduction gate exact (2,933
fires = b2690), 598 graded IS cells, holdout untouched
(output_audit/b2694_smc_lsr_step1.json). READINGS: (1) THREE OF FOUR numeric breadth axes were swept (bb_bandwidth, vp_poc_pct,
atr_pct) and found nothing - best IS 0.284 vs their own 100-perm null q95 0.408,
p 0.2079; the FOURTH, monthly_momentum_6m (the screen's rank-1), was
COVERAGE-SKIPPED at 0.942 < 0.98 and is UNTESTED on this hub, not refuted
(B2696 correction - the artifact's SKIP row had been dropped from the summary).
B2698 (owner option (b) 2026-09-12) RE-SWEPT monthly_momentum_6m under a WIDENED
COVERAGE RULE (grade only the covered 94.2% of IS fires, 5.8% gap disclosed on the
artifact's face; the 0.98 floor stands elsewhere): best cell >=0.0871 (q80) @
breakeven_plus_trail IS 0.486 ci_lo 0.222 n 445/581, and the q40 line 0.475 ci_lo
0.327 n 1335/1710; single-axis permutation null q95 0.235, p 0.0099 - the ONE axis
that was untested is the ONE that clears its own null (the other three sat inside
theirs at p 0.2079). Verdict binds the covered subpopulation only; holdout NOT read
(output_audit/b2698_momentum_resweep.json + standard-form .md). (2) The LEADER is B5 -
bullish_engulfing on the LONG leg: IS 2.078 ci_lo 1.474 at class_time_stop, positive
ci_lo across ~9 exits (not single-exit fragile), n 111 IS / 129 full; DISCLOSURE: the
boolean axes sat outside the numeric null, a 2-candidate x exits search - stated, not
hidden. (3) DEPTH: long >> short everywhere (long/either 0.607 bept vs short negative);
choch_only cells are tiny (n 10-41 - the arm split mostly collapses to bos). POWER for
the candidate: full 129 >= 75, projected holdout ~18 >= 15 - both floors clear on
counts. PRE-REGISTRATION CANDIDATE: LONG leg + bullish_engulfing confirmation; Step-2
one read awaits the owner's word (S6-B2694a).

**Dated 2026-10-19 (S6-B3213, B3139q-r72n):** the owner ruled LEAVE ('Fable mode / Approve all recommendations'). Of the 15 members this campaign opened, the 4 that became campaign
subjects are recorded in output_audit/owner_campaign_opens.json (S6-B3194); the other 11
read NOT-STARTED, because the owner's 2026-09-13 revert to per-strategy isolation
(S6-B2764) retired the plan for them to ride the hubs' verdicts.

### B.12 Hub-1 depth - STEP 0 done and the producer reach (old §11.2b2b, §11.2s item 2)

*Source lines 3621-3642, 3971-3973, verbatim.*

STEP 0 DONE (B2706): all three hub-1 producer knobs are engine-reachable -
SMC_SWING_LENGTH (B1616), SMC_LIQUIDITY_RANGE_PCT + SMC_EVENT_RECENCY_BARS
(B2706, bite-proven on cached data, pinned test_b2706). The 44-config
factorial awaits Step 1: band spec + manifest + prelaunch gate + the venue
word (B2107 rules).

**SHARED-PRODUCER RESIM REUSE (B2707, owner philosophy verbatim 2026-09-12:
"we will do a resim and re use the data for shared producer fot offline
cube generation").** A producer-band resim is a FAMILY asset, never a
one-strategy expense: the P1-P3 knobs are GLOBAL, so one variant config
recomputes every smc_* signal, and every strategy whose gate reads them
fires against the variant in the same run. THEREFORE each variant config
MUST run with the FULL smc consumer set active (Step-1 spec enumerates the
consumers by grepping every gate expression for smc_* keys - no
strategy-subset pruning that drops a family member), persist
signals_at_entry as standard, and carry the variant identity in the cube
dir name + run_manifest (the icg wave pattern). Each landed variant cube
then serves later smc campaigns' depth legs OFFLINE **within its producer reach, which B2735 MEASURED rather than assumed: a SMC_SWING_LENGTH factorial reaches 19 of the 22 consumers (17 of 22 reachable AND open, the 2 breaker legs being admitted-closed), because `swing_highs_lows(swing_length)` feeds exactly four primitives - `ob`, `bos_choch`, `liquidity`, `retracements` (smc_ict.py:375/453/503/559). It reaches NEITHER of the swing-independent sources: `fvg` takes no swings (smc_ict.py:298) and dealing-range is a raw high/low window (smc_ict.py:583), so smc_fvg_retest_long, smc_fvg_retest_short and smc_inverse_fvg read only swing-independent keys and their depth needs its OWN axis (SMC_LIQUIDITY_RANGE_PCT feeds `liquidity`; the FVG parameters are a separate lever). Producer map: output_audit/b2735_smc_producer_map.json** - hub 2
(order_block_bounce) and the Wave-2 independents take their producer-band
depth from these 44 cubes with ZERO additional engine hours, the same way
offline campaigns filter R5 today. The band_coverage_gate accepts these
cubes as resim evidence via resim_configs / --resim-evidence.

2. **OPEN consumers only:** the subset excludes ADMITTED strategies (the launch gate
   refuses them - B2731, banked lines are closed) and every B2825 terminal status. The
   smc precedent: 19 of 22 consumers in reach, 17 reachable AND open.

### B.13 The factorial lineage behind the coordinate-descent interaction check (old §11.2b2d item 4)

*Source lines 3662-3668, verbatim.*

   **INTERACTION CHECK (B2823, owner-approved 2026-09-16 closing S6-B2822d):** after the
   CD passes converge, run ONE confirmation config at the predicted joint optimum IF that
   point differs from every already-run config - cost at most 1 extra run against the ~23
   a two-axis grid saves - and record predicted-vs-measured in the campaign row. A
   material gap re-opens the full-grid question FOR THAT FAMILY. Lineage: the programme's
   one resim success, the breaker's admitted sw50sp50 line, came from a FACTORIAL, and
   coordinate descent alone cannot see a joint optimum off its axes.

### B.14 B2701 - hub-1 Step 2, the one holdout read

*Source lines 4044-4072, verbatim.*

#### B2701 - smc hub-1 STEP-2: the one holdout read, CLEAN NEGATIVE (2026-09-12)

Owner word verbatim: "proceed, engulfing + momentum q40 both pre-registered"
(S6-B2694a). F4 honored: the two-cell pre-registration was COMMITTED
(output_audit/b2701_prereg.json, 301cded1a) before the reader existed. ONE
offline read graded the holdout six-gate line for every Step-1 cell x exit
(602 lines meeting the 15-trade holdout floor; the remainder sat below it).

VERDICT - NO ADMISSION, pre-registration SPENT:
- Cell A (bullish_engulfing long @ class_time_stop): IS 2.078 -> HOLDOUT
  -0.37 (ci_lo -1.722, n 18); 2 of 6 gates (both count legs only). The
  Step-1 leader did not survive its first out-of-sample contact.
- Cell B (monthly_momentum_6m >= -0.1122 q40, covered subpop @
  breakeven_plus_trail): HOLDOUT 0.331 (ci_lo -0.02, n 375); 5 of 6 gates -
  pf 1.566, sortino 1.744, psr 0.9952, both counts - failing ONLY
  pooled_sharpe (0.331 < 1.0). A real but sub-bar signature.
- 0 of 602 lines clear all six (best peeked 0.565) - the whole grid is
  below the bar out of sample, so nothing was lost by pre-registering.
- Controls (11.2b2): engulfing on pead control lift -0.393; momentum lift
  +0.038 - no general-structure story.

Campaign disposition - CORRECTED B2702 (owner-caught; the original line
here read CLOSED-NEGATIVE): the OFFLINE leg (8 of 11 Table A axes: arm,
leg, six breadth axes) is NEGATIVE out of sample; the DEPTH leg over the
producer bands (P1 swing_length, P2 liquidity_range_pct, P3
event_recency_bars - resim) was NOT RUN and is Priority 1 (S6-B2702a,
band + venue word pending). The strategy carries NO verdict until the
depth leg runs; production unchanged meanwhile. Artifacts: b2701_smc_lsr_step2.json + .md (Step-2 unified
form, full length).

### B.15 Hub-1's depth campaign blocked on registration (old §11.2b2c)

*Source lines 4074-4144, verbatim.*

#### 11.2b2c HUB-1's DEPTH CAMPAIGN IS BLOCKED ON REGISTRATION, AND THE FIRST ATTEMPT GRADED THE WRONG STRATEGY (B2731-B2737, owner-caught 2026-09-12)

**What was attempted and retracted.** The S6-B2702a depth factorial was
launched twice - b2709 (pilot) and b2712 (config 1) - and BOTH declared
`smc_breaker_block_long` as the graded strategy. That strategy is ADMITTED to
Phase 1B at S6-B2410 (holdout 1.152), so the runs re-searched a banked
decision while hub-1, the actual subject, rode along UNGRADED as one of 21
riders. MEASURED: config 1 spent 2.41 h (elapsed_s 8668,
b2712_smc_sw10_wave_summary.json results[0]) and left 305 hub-1 entries
unread in its cube. **Every number reported from b2712 is RETRACTED as
campaign evidence** - its Table C funnel row and Table D ranks 12/13 (is_ci_lo
+0.803 n 13, +0.766 n 12) describe the closed strategy. Owner ruling, verbatim:
*"We stop testing the strategies once they are in the phase 1B unless you get
specific over rides from me!!"*

**Why it could happen, stated as a REGISTRATION fact rather than an excuse.**
MEASURED at B2737: **1 of 22 smc consumers has a SPECS entry in
`producer_variant_table` and is a registered post-config battery family - and
it is `smc_breaker_block_long`, the admitted one.** `launch_refusals` refuses
any graded strategy with no SPECS entry (S6-B2573b: the battery would fail
closed at landing AFTER the engine spend), so hub-1 was NOT launchable, and
the only launchable smc strategy was the one that must not be re-tested. The
generic family adapter exists (S6-B2573a, `tools` block per SPECS entry); the
hub-1 INSTANCE was never registered.

**Two gates now close the class:**
- **B2731** - `phase1b_admitted()` + `_admitted_retest_refusals()`, wired into
  `launch_refusals`: an ADMITTED graded strategy is REFUSED AT LAUNCH. The
  escape is the owner's dated words in the spec under
  `owner_override_retest_admitted[<strategy>]`; a bare boolean is refused
  (L789). Verified retroactively against the real `b2712_smc_sw10_spec.json` -
  the refusal fires. Pin `test_b2731`, five arms. CHECKLIST #304 / L791.
- **B2733** - a HOLE in B2731 found one batch later: it read only
  `phase_1b_step2_admissions.json`, while PHASE_1B_ROSTER.md retains
  `smc_breaker_block_short` and `pead_short_negative_yoy_growth` as Step-2
  admissions that appear NOWHERE in that JSON. Both sources now unioned,
  fail-closed; admitted set 14 -> 16. Pin `test_b2733` guards its own premise.

**Blast radius, measured not assumed (B2734, #237 sweep over 70 of 70
manifests, classified per L643): 3 DEFECTS** - b2207a_lockprobe_p1, b2709
pilot, b2712 - all three `smc_breaker_block_long`. **59 ran in the correct
search-then-admit order, including 18 of 18 `icg_*` configs, so the
institutional campaign is CLEAN.** Also measured: only 2 of 70 cubes declare
`cube_riders`, which bounds the offline salvage to swing_length=10 and
retracts an overclaim quantified over all variant cubes.

**THEREFORE the ruled order for hub-1 (11.2b2b unchanged: DEPTH is Priority 1,
BREADTH Priority 2).** Hub-1's BREADTH leg is already SPENT - 8 of 11 Table A
axes ran offline and B2701's single holdout read was a clean negative (0 of 602
lines clear six gates). Its DEPTH leg over the producer bands (P1
swing_length, P2 liquidity_range_pct, P3 event_recency_bars) remains the ONLY
unrun mandatory leg, so the strategy still carries NO verdict (CHECKLIST #299
/ L785). The sequence, each step gated by 11.2c:

1. **REGISTER hub-1** - a SPECS entry with its Table A producer bands plus a
   `tools` adapter block, and registration as a post-config battery family.
   Without this the launch gate refuses, correctly. (S6-B2732a)
2. **BAND REVIEW** - the owner reviews hub-1's depth band (the three producer
   knobs and their levels) before anything runs.
3. **OFFLINE SALVAGE FIRST, ZERO ENGINE COST** - b2712's cube already carries
   305 hub-1 entries at swing_length=10, so config 1 of the depth band is
   gradable by re-pointing the graded subset at hub-1 and re-running the
   battery. This is the B2707 reuse doctrine paying for itself against the
   misaim.
4. **THE REMAINING ENGINE CONFIGS** - re-specced with hub-1 graded and the full
   smc consumer set as riders (B2707), at the ruled Step-1 shape (200 tickers x
   1 year ending at the IS/HO boundary, injected by `phase_table.resolve` and
   not typeable). Measured rate 2.41 h/config. Venue word required (B2107).
5. **G1 + G2 RIDE IT** - per B2735 the same cubes serve the depth legs of 17 of
   22 open consumers offline, which is why G1 and G2 are worked as one campaign
   rather than nineteen.

### B.16 The first worked boolean formula (old §6.1's example, moved B3096 after an audit found it in neither file)

*Source lines 372-410, verbatim.*

```
=============================== PRODUCER LAYER ===============================

P1  swings  =  swing_highs_lows( ohlc, swing_length = 20 )
                   -> a bar is a swing high if its high is the highest
                      across swing_length bars BEFORE and AFTER it
                   PARAMETER: swing_length = 20   (library default is 50)

P2  ob_df   =  ob( ohlc, swings, close_mitigation = False )
                   -> emits, per detected block:  OB (+1 bull / -1 bear),
                      Top, Bottom, MitigatedIndex
                   PARAMETER: close_mitigation = False
                      False -> a block counts as mitigated when the HIGH/LOW
                               pierces it
                      True  -> only when the CLOSE pierces it  (stricter)

P3  events  =  ob_df[ OB != 0 ].tail( 20 )
                   PARAMETER: tail N = 20     (hardcoded literal, not an argument)

P4  per event e:   e.is_mitigated = ( MitigatedIndex > 0 )
                                    AND ( MitigatedIndex < today_index )
                   -> no parameter; derived from P2's MitigatedIndex

P5  per event e:   e.broken_up    = ( close > e.Top )
                   -> no parameter; strict inequality, zero buffer

P6  ema_50_200 =  compute_ema_sma( df )      # pairs (9,21),(20,50),(50,200)
       price_above_ema_200  =  close > EMA(close, span = 200)
                   PARAMETER: span = 200, emitted only from the (50,200) pair

=============================== STRATEGY LAYER ===============================

breaker_bullish  =  AT LEAST ONE event e in P3 satisfies ALL of:
                        ( e.OB == -1 )          <- bearish block      [from P2]
                        AND ( e.is_mitigated )                        [from P4]
                        AND ( e.broken_up )                           [from P5]

fires            =  ( breaker_bullish )  AND  ( price_above_ema_200 ) [from P6]
```

---

## C. INSTITUTIONAL FAMILY (CLOSED)

### C.1 Current programme - institutional_committed_growth_long Step 1 (S6-B2481..B2499)

*Source lines 3245-3382, verbatim.*

#### CURRENT PROGRAMME — institutional_committed_growth_long STEP 1 (S6-B2481..B2499, 2026-09-01)

**Inventory** — `SPECS["institutional_committed_growth_long"]` in
`producer_variant_table.py`: 9 parameters P1-P9. P1-P3 NOT-SWEPT-BY-DESIGN (PIT
lag / share-class floor / gap tolerance — availability and hygiene, not edge
knobs). The per-level free/resim split corrected the factorial 31,500 → 700
(L726). **Ruled Step-1 design: 17 engine configs** — baseline + P4 {2,3,6,8} +
P5 {2,3,6,8} + P6 {1.0,1.25,1.5} + P9 spans {9,20,50,100,150} — **plus 4 FREE
cache-graded levels** (P7 {5,11,14}, P8 {6}) that need no engine run because both
counts persist in `signals_at_entry` — coverage is NOT 100 % (B2569 correction of
this line's own claim, L749 class): measured 96.2 % of fired rows carry the
committed key on R5 (S6-B2504) and 93.83 % on cfg1 (23 resume-restored rows empty,
S6-B2512; span9/span20/span50 measure 100 %). **The free levels are graded on
EVERY landing by the battery** (`step2_free_levels`, reproduction-gated, B2569) —
the one-time R5-cube grading at S6-B2504 was the N1 class bug, not the design.
P7 resim {1,2} and P8 resim {2,3} are recorded in the band and deliberately NOT
scheduled — **and are UNRUNNABLE as specced: the screener hardcodes both
thresholds (screener.py:6646-6648) and no env knob exists** (§0.7
band-completeness defect; owner decision S6-B2569a: strike, or build the knob and
schedule 4 configs at ~+10-12 h serial).
The P9 band excludes producer-offered span 21 (owner directive 2026-08-31; the
b2197 ledger measured it a near-duplicate of 20 that did not earn a run).

**Mechanism (S6-B2484)** — the persistence producer is parameterised via env
`INST_MIN_CONSECUTIVE_QUARTERS` / `INST_GROWTH_LOOKBACK_QUARTERS` /
`INST_GROWTH_MULTIPLE`, with variant artifacts written to tagged caches via
`INST_PERSIST_CACHE_TAG` through ONE shared helper (`persistence_cache_dir`)
imported by producer AND consumer so the two cannot drift. Untagged = the
production path the rest of the 13F family reads, byte-identical (defaults ARE
production; 60-ticker equivalence run recorded 0 mismatches, S6-B2484). The
`persistent_holders_4q`/`_8q` chains (other strategies' inputs) are deliberately
untouched.

**Offline pre-screen (S6-B2485, corrected S6-B2498)** — all 11 producer configs
materialised at a MEASURED 283 s/config (~52 min; the shipped 104.6 s claim was a
warm one-snapshot sample, understated 2.7×). The screen compares the PRIMARY and
FALLBACK partitions pairwise (both Jaccards; a duplicate verdict needs both high)
plus per-year fallback rate against that year's baseline, over the full artifact
AND the 200-ticker sweep universe. Artifact: `output_audit/b2485_prescreen.json`.
**Results:** `minq2`/`minq3` are NEAR-DUPLICATES of baseline on both partitions
(primary 0.940/0.964, fallback 0.906/0.929) — dropping them from the engine queue
saves ~3.4 h of ~29 h, an owner decision. `mult1.5`/`lookback2`/`minq8` nearly
TRIPLE the 2022 fallback rate (0.329/0.304/0.253 vs baseline 0.124) — the B1230
fallback-switch hazard MEASURED: those configs shift the strategy's early-year
identity toward the fallback arm. Fallback membership diverges MORE than primary
on all 11 baseline pairs, which is why the primary-only screen was corrected. The
screen CANNOT see which fallback members clear `institutional_increased >= 5` —
that column is not in the artifact; the residual stays with the engine.

**Status (B2531, 2026-09-02) — cfg1 LANDED and configs 2-17 are RUNNING.**
VERIFIED against primaries, not against this document: `output_icg_cfg1/
engine_state.json` reads `status: complete`, `trade_log.parquet` holds 373
trades, and all nine post-config ledger steps are terminal ({DONE, N/A}, gate
`verify_postconfig_complete.py` COMPLETE). Best of 24 exits ranked
`breakeven_plus_trail` at is_sharpe 0.263 / is_ci_lo -0.087 on 8,952 IS rows —
Step-1 is ranking only, no admission (B1608). One open finding: 23 of 373 rows
carry an empty `signals_at_entry`, RCA CLOSED at S6-B2512 (they are exactly the
closed trades restored at `resume_sim_day=47`; historical, unrecoverable, and
they gate nothing).

**BOTH OWNER RULINGS ARE RESOLVED — the text below this paragraph said they were
pending, and that staleness nearly produced a wrong call.** S6-B2491 is
IMPLEMENTED in `backtest/engine/backtest.py::kill_decision`: the cap gates on
ACTIVE hours — wall-clock minus CREDITED machine sleep, where only gaps of
30 minutes or more earn credit — and BOTH gating sites (the supervisor thread
and the in-loop cap) call that one function. The fail direction is conservative:
with no credit accrued it reduces exactly to the old wall-clock kill. There is
no wall-clock backstop, deliberately: a 3x backstop was designed and then killed
by its own boundary matrix, because any overnight sleep exceeds 3x a sane cap
and it would have killed the very incident it was meant to survive (L734).
S6-B2481 (resume go) was given and the resume landed. Reading the superseded
text, an overnight chain looks unlaunchable; the code had already closed it
(L664 — a secondary record preserving a state the primary has moved past).

**THE TWO HOUR FIGURES ARE DIFFERENT THINGS, and this section previously used
only one of them.** **5 h is the CEILING** — the owner's hard cap (B2107, raised
from 3 h on 2026-08-24), which no local run may exceed. **4.0 h is the value
actually ENFORCED** — `leg_cap_hours` in every spec, passed to the engine as
`--max-run-hours` (`run_wave.py:173`). cfg1 used 4.0 and all 16 B2527 specs use
4.0. So the engine kills a leg at 4.0 h of ACTIVE time; 5 h is the bound that
choice has to respect.

**Launch path for configs 2-17 — EXECUTED 2026-09-02 (B2527/B2529), chain RUNNING.**
The owner's go was given in the launch turn; 16 specs (`output_audit/
b2527_icg_*_spec.json`) run serially under one detached Task Scheduler task via
`run_serial_chain.py`, ordered by expected information so an early halt loses
least: the 5 unmeasured P9 spans, then the 3 producer configs the S6-B2485
pre-screen measured as most divergent, then the unranked middle, then
`minq3`/`minq2`, which that same pre-screen measured as near-duplicates of
baseline. Pre-launch gates all executed: `prelaunch_gate.py` exit 0 (it failed
exit 3 first, on field names — which is why it is run and not assumed), tickers
sha256-pinned at 200, subset asserted SOLO and confirmed at runtime by
`[B1425 STRATEGY_SUBSET_FILE] requested 1, matched 1/219`, and all 11 tagged
precomputes asserted present because a missing cache falls back to the untagged
production artifact and would run a silent duplicate of the baseline. Projection
38-47 h serial from cfg1's measured rate. Two defects were caught before they
cost a night: the detached task's `ExecutionTimeLimit` was 12 h against a 38-47 h
chain (B2528), and `launch_detached` reported success on a DENIED registration
(S6-B2529a, still open). The original note follows.

**Launch path for configs 2-17 (original)** — no new code: `run_wave.py` arms already carry
per-arm env (run_wave.py:190-202), so a wave spec whose arms set
`INST_PERSIST_CACHE_TAG=<tag>` (producer configs) or `STRAT_EMA_SPAN=<span>`
(P9 configs) launches the set under the existing chain, monitor and post-config
battery. The spec + manifest are written at launch time per §1.0-§1.3; launch
requires the owner's explicit go in the launch turn.

**Couplings and cautions** — TWO couplings, one per knob class, and both make
every config in this programme SOLO-SUBSET-ONLY. (1) env knob: `STRAT_EMA_SPAN`
is read by smc_breaker_block_long / _short AND this strategy
(screener.py:4407/4442/6656) — never set it on a multi-strategy run. (2)
artifact tag (S6-B2499b, found auditing consumers): `INST_PERSIST_CACHE_TAG`
re-routes the WHOLE persistence artifact for the engine process, and
`committed_growth_holders` is ALSO consumed by `strat_simple_below_ema_50_short`
(screener.py:6144, the B1422 selectivity gate) — so a tagged producer-config run
with more than the target strategy in its subset silently alters that
strategy's gate input too. `strat_institutional_multi_quarter_persistence_long`
(screener.py:6611) reads `persistent_holders_4q`, which this sweep measurably
does not move. Table D's `sw`/`sp` and all D-2 axes are smc-spec keys (see
§6.4b caveat, S6-B2500).

**Free-level status (B2569 — supersedes the "cheapest next action" line that stood
here, which pointed at S6-B2501 work EXECUTED 2026-09-01 and then superseded by the
per-config directive).** The battery now grades the P7/P8 free levels on every
landing (`step2_free_levels`), gated on reproducing the landed baseline at
production levels first. Executed retroactively on all 4 landed cubes — every one
reproduces (span9 609/609, span20 531/531, span50 405/405, cfg1 350/350 covered
with the 23 S6-B2512 rows counted and excluded) — and the verdict with its
denominators is: **0 of 4 free levels beat baseline on ANY landed config (0 of 16
level×config cells); every P7 tightening costs 31-79 % of fires and drops top
ci_lo; p8_6 is a 4-6-trade no-op.** Artifacts:
`output_audit/output_icg_*_free_levels.json`; audit `output_audit/b2569_icg_programme_audit.md`.

**Step-1 leaderboard after 4 of 17 landings (ranking only, no admission — B1608):**
span9 `regime_flip` is_ci_lo **+0.167** / is_sharpe 0.489 / 609 fires; span20
`breakeven_plus_trail` −0.015 / 0.300 / 531; span50 `breakeven_plus_trail` −0.067 /
0.288 / 405; cfg1 (baseline, span200) `breakeven_plus_trail` −0.087 / 0.263 / 373.
The span axis is measuring as the live one; span100/span150 land next in the chain.

### C.2 Companion screen, companion-axis result, 13F depth, admission doctrine applied, full grid, composite variant test (B2657-B2674)

*Source lines 2873-2966, 2981-2998, verbatim.*

#### COMPANION-SIGNAL SCREEN - institutional family (B2657, owner green-light 2026-09-09)

**The owner's challenge:** the 20-strategy institutional family failed on low sharpe, yet
institutional direction should indicate momentum - so what separates its WINNING trades from its
losers? **Instrument:** `scripts/institutional_companion_screen.py` - 3,719 unique IS entries
(29,411 fires deduplicated across the collinear family), 595 persisted signals tested against
per-trade pnl at TWO fixed exits (time_stop_10d + breakeven_plus_trail; no exit selection), one
BH-FDR at q=0.05 per run, and only SAME-SIGN survivors under both exits kept: **29 of 595**.
Artifacts: output_audit/b2657_inst_companions_{ts10,bept,consistent}.json. A SCREEN, not a gate.

**THE PATTERN (top consistent discriminators):** price-momentum confirmation. pct_from_avwap_20low
tops the list (Q5-Q1 spread +40.8 pnl points at ts10, +43.9 at bept; Q5 mean +40.97 vs Q1 +0.21 on
n 3,464) with pct_from_avwap_50low, xs_max_anomaly, roc_12, pct_change_10d, rsi_9, ppo_hist and
bb pctb behind it - institutional fires on an ALREADY-CONFIRMED tape win; institutional
accumulation against a flat tape is the family's noise. Macro overlays survive too
(cot_copper_commercials rho +0.15-0.18, cot_ndx/dxy pctiles, gold_silver), and sector_strongest_rs
is NEGATIVE (-34 to -37: the most-crowded sector underperforms). Notably: no raw VOLUME metric
survived both-exit FDR - the tape confirmation that matters is PRICE, not volume.

**Why this is immediately actionable at zero engine hours:** the top discriminators are PERSISTED
MAGNITUDES, so a companion-confirmation axis (e.g. pct_from_avwap_20low >= t) is a TIGHTENING and
sweeps offline through `offline_level_sweep.py` on any institutional strategy's existing fires -
the S6-B2657a campaign. The 13F DEPTH producers (fund segregation / conviction size / breadth /
skilled-subset - S6-B2656's directions) are separately buildable from the cached vendor data:
sec13f + sec13fchanges schemas VERIFIED (Fund, Ticker, ReportPeriod, filing Date for PIT, Value,
Shares, Change, Change_Pct, Held) - S6-B2657b.
#### COMPANION-AXIS CAMPAIGN RESULT - the control REFUTES the institutional reading (B2658)

**S6-B2657a executed with the pre-declared control, and the control decided it.** The roc_12
companion axis swept offline on the institutional representative vs the pead control (same
levels {-999 sentinel, -6.5, -2.2, 0, 2.14, 6.99}, IS-only, artifacts
output_audit/b2658_{icg_companion,pead_control}_step1.json):

| roc_12 >= | icg IS sharpe (lift) | control IS sharpe (lift) |
|---|---|---|
| none | 0.537 | 0.748 |
| 2.14 | 0.614 (+0.077) | 1.458 (+0.710) |
| 6.99 | 0.658 (+0.121), n 235 | 1.620 (+0.872), n 141 |

**Verdict with denominators: the tape-confirmation lift is a GENERAL momentum effect, 6x
stronger on the event-driven control than on the institutional representative (+0.710 vs +0.121
at the 2.14 level) - the B2657 screen's discriminators were measured across the pooled family
(3,719 entries) where cross-sectional spread dominates, and do NOT rescue icg within-strategy.**
NO forward pre-registration is written for icg on this evidence: its best filtered cell (IS
0.658) sits far under the 1.0 gate before any holdout decay. The pead lift is noted as context
only - that family is CLOSED and admitted; its drift-tightening already banks the momentum-
adjacent effect. The remaining live path for the owner's institutional conviction is the 13F
DEPTH producers (S6-B2657b): fund skill/type/size from data_prefetch/quiver/institutional
(1,942 per-ticker files, panel spans 2015-03-31..2025-12-31 measured on MSFT - the bulk
sec13f/sec13fchanges globals are single-snapshot 500k-row caps and are NOT the historical
source).
#### 13F DEPTH PRECOMPUTE BUILT - forward-usable, with a measured density caveat (B2659)

**S6-B2657b delivered.** `scripts/build_13f_depth_precompute.py` streams the 1,941 per-ticker
fund-level files (89 empty, reconciling the b2635 census exactly) into two derived tables under
data_prefetch/derived/inst_depth_13f: depth_by_ticker_quarter (60,627 rows - held/init/exit/
add/reduce counts, breadth_delta, init value sums, small-filer vs mega-filer segregation at
<100 / >500 positions, availability_q90 PIT stamp) and fund_scale (117,729 fund-quarters).
VERIFIED at build: breadth identity 0 violations of 58,775; PIT impossibilities 0 of 60,627;
one raw recount exact (44 = 44).

**THE HONEST LIMIT, measured:** panel density ramps 344,688 -> 967,066 funds-held across the
last 10 quarters (2.8x), so n_init / n_exit conflate real initiations with coverage growth -
HISTORICAL breadth flows are not backtestable from this panel as-is. Density-robust columns:
n_add / n_reduce (intersection-based). Depth GATES therefore ride the FORWARD window (the same
posture as the b2652-class preregistrations), and a full historical 13F snapshot feed is the
data-acquisition decision S6-B2659a puts to the owner.
#### ADMISSION DOCTRINE RULED + the icg companion holdout read (B2660, owner 2026-09-10)

**OWNER RULING (supersedes the forward-window conditionality):** *"As long as the strategy
works well in the holdout period and clears all gates it is good enough to go to phase 1b."*
A cell clearing all six live gates on the holdout IS admissible regardless of prior reads or
selection provenance; provenance labels (peeked etc.) stay on rows as information, and forward
registrations become ADDITIONAL evidence, never a strike condition. The selection-inflation
risk was flagged and stands on record; the ruling is the owner's.

**Applied immediately:** the icg roc_12 companion cells were graded on the holdout
(output_audit/b2660_icg_companion_step2.json): **0 of 156 (cell, exit) lines clear all six
gates** - best cell (roc>=6.99, ma_exit_ema9) holdout sharpe 0.485, 4 of 6. S6-B2657a is
CLOSED FAIL under the owner's own standard as well.
#### THE FULL INSTITUTIONAL GRID - 299 all-six-gate holdout qualifiers across 17 of 20 (B2662)

**Owner-directed breadth (after catching the narrow B2658 execution):** all 20 institutional
strategies x 7 axes (ask-1 knobs institutional_new_positions / institutional_increased - both
PERSISTED numerics - plus ask-2 companions xs_max_anomaly, roc_12, cot_copper_commercials,
sector_strongest_rs as an avoid-gate, pct_from_avwap_20low) x retention levels x 26 exits =
**13,104 trials, 11,544 above the power floor, 299 clearing ALL SIX holdout gates, spread over
17 of 20 strategies** (scripts/institutional_companion_grid.py; output_audit/b2662_inst_grid).
Axis mix among qualifiers: xs_max_anomaly 153, sector-avoid 61, copper commercials 37,
new_positions 32, roc_12 7, avwap 5, increased 4. Top lines: HO sharpe 3.132 (breakout_
confirmation + xs_max_anomaly, n 34/128), 2.877, 2.723. Under the B2660 admission doctrine
every qualifier is admissible; the 13,104-trial max-selection risk is DISCLOSED on the artifact
and stands flagged. OWNER SCOPE DECISION (S6-B2662a): admit what - all, top-1 per strategy, or
review-first; and gate-wiring (NEW-GATE class) needs per-strategy approval regardless.

#### COMPOSITE VARIANT TEST - the upgrade thesis fails on this data (B2674, owner-ruled)

S6-B2654 executed per the owner's 'Test composite upgrades' ruling (2026-09-10):
scripts/composite_variant_test.py graded the 3 tightened _has_smart_money_buy variants
across the 7 hard-gate consumers (8 call sites minus the B1195 annotation-only one) x
all exits = 728 lines, IS + all-six holdout gates, faithfulness gate on baseline
reconstruction (output_audit/b2674_composite_variant_test.json). VERDICT, denominators
on their face: v1(drop institutional_buy) = v2(strong-replaces-buy) SET-IDENTICAL on 7
of 7 (measured, not assumed); v3(drop cfo) is a NO-OP on 7 of 7 (identical n and
metrics - the cfo leg admits zero unique fires anywhere, generalising the peadsm 4-of-4
overlap); v1 removes 8-17pct of fires and makes the two already-passing cells slightly
WEAKER (mfi 1.267 -> 1.127; xs_low_beta 1.510 -> 1.480 holdout at ts10). 0 of 7
consumers improve their six-gate outcome under any variant -> the composite stays AS-IS,
now on evidence rather than caution; ceo/director loosenings remain next-cube.
SIDE-FINDING: xs_low_beta_with_smart_money_long BASELINE clears all six non-npt gates
(ts10 HO 1.510 psr 0.995 PF 2.286 n 73/452; also r_multiple_2r 1.296) and sits in
NEITHER the roster nor the admissions - candidate ticketed S6-B2674a for the owner
(IS -0.198: the IS/holdout inversion travels as a provenance label).

### C.3 Two-legs lineage (old §11.2b2)

*Source lines 3584-3589, verbatim.*

Lineage: the institutional family got both legs only after an owner catch (B2658 narrow
-> B2662 full grid); top_decile then ran depth-only (B2667: 3 own-knob axes, zero
companion axes - output_audit/b2667_topdecile_step1.json) because the rectification was
recorded family-locally. A campaign spec queued BEFORE a template change is re-checked
against the template AT EXECUTION. Both legs stay inside the standing approval flow
(11.2c): bands reviewed before Step 1, one owner-worded Step-2 read, admissions ruled.

---

## D. PEAD FAMILY (CLOSED)

### D.1 Campaign - pead_long_high_yoy_growth_only, Step 1 offline through family closed (B2633-B2651)

*Source lines 2748-2871, verbatim.*

#### CURRENT CAMPAIGN - pead family / pead_long_high_yoy_growth_only (B2633, owner go 2026-09-07)

**Pre-gate EXECUTED first (scripts/family_pregate.py, artifact
output_audit/b2633_pead_pregate.json) - and it SPLITS the family, the first live proof the
instrument earns its place:**
- **LONG cluster (the campaign):** representative `pead_long_high_yoy_growth_only` (2,116 R5
  trades, T-band, best-exit holdout 0.844 vs MEDIAN-exit 0.228 - the large selection lift is
  stated up front per the B2631 objection); `pead_long` (138 trades, 87% contained in the
  representative, holdout n=4 ungradable) and `pead_with_smart_money_long` (656 trades, 88%
  contained) close by pre-registered sibling pass after the representative's verdict, the B2628
  pattern.
- **SHORT cluster (NOT campaigned on this evidence):** `pead_short` + `pead_short_negative_yoy_growth`
  - 87% mutually overlapping, ZERO overlap with the longs, and NEGATIVE holdout everywhere
  (best -0.237/-0.390, medians -1.4 to -1.6). They ride the mirror policy; no engine hours.
- `pead_with_insider_confirmation_long`: no rows in the R5 cube (no-cell bucket) - nothing to
  measure offline; falls to the loosening programme.

**Phase 0 - DONE at B2634, and Step 1 DONE at B2638 (see the STEP-1 LANDED OFFLINE section below, which supersedes the 'next' framing in this paragraph).** Producer surface
read so far: backtest/signals/pead.py (`compute_pead_signals`, drift_window_days=60) and
backtest/signals/earnings_surprise_yoy.py (YOY_GROWTH_LONG_THRESHOLD +0.05 /
SHORT -0.05); gates `within_pead_window AND yoy_surprise_high` (screener.py:5041). The
inventory MUST prove each parameter reaches the engine (SS11.2 gate 2 - the S6-B2569a
unrunnable-level class: a threshold hardcoded at the producer with no env knob cannot be swept
as specced) and enumerate the transitive closure down to the earnings data source. No engine
launch before the SPECS entry, Table A, and the ruled Step-1 design exist - and none without
the owner's launch word.

#### STEP-1 LANDED OFFLINE - pead_long_high_yoy_growth_only (B2638, council 2026-09-07)

**THE CAMPAIGN NEEDS ZERO ENGINE HOURS, and that is now MEASURED, not assumed.** Every
magnitude the two live gates threshold was persisted at fire time: coverage 2,116 of 2,116
fires = 1.000, and re-applying the PRODUCTION levels returns 2,116 of 2,116 landed fires
= 1.0000. So a tighter level is a SUBSET of the landed fire set, and Step-1 is a filter,
not a simulation. Instrument: `scripts/offline_level_sweep.py` (generic - the axis map is
an argument, pead is its first caller, per the owner's run-producers-once directive).
Artifact: `output_audit/b2638_pead_step1_is_surface.json`.

**CORRECTION to the B2634 Table A framing.** That table listed SEVEN parameters. Reading
the producers shows only TWO of the 7 reach THIS strategy's gate: P3 `drift_window_days`
gates `within_pead_window` (pead.py:179) and P6 `YOY_GROWTH_LONG_THRESHOLD` gates
`yoy_surprise_high` (earnings_surprise_yoy.py:81). P4/P5/P7 gate `pead_positive_surprise` /
`pead_negative_surprise` (pead.py:259-265), which screener.py:5041 never reads - they are
SIBLING knobs, live for the short and standard variants only. Table A is the FAMILY's
producer surface; this strategy's search space is 3 x 5 = 15 cells, all 15 gradable.

**Step-1 result (IN-SAMPLE ONLY, 2022-05-05..2025-05-05; no gates per B1608; holdout NOT
read).** Best pooled Sharpe over 26 exits per cell:

| drift window | yoy>=0.05 | 0.10 | 0.20 | 0.35 | 0.50 |
|---|---|---|---|---|---|
| <=20d | 1.473 | **1.475** | 1.347 | 1.300 | 1.261 |
| <=40d | 1.003 | 1.094 | 0.968 | 0.841 | 0.800 |
| <=60d (production) | 0.748 | 0.851 | 0.772 | 0.714 | 0.721 |

**The drift-window axis is monotone at 5 of 5 threshold levels** (tighter window strictly
better, every time) - which is the Bernard-Thomas PEAD prediction that drift is strongest
immediately post-announcement and decays. Five independent confirmations of one ordering is
a structural signature, not a lucky cell. **The surprise-size axis is NOT monotone**: it
peaks at 0.10 and decays in 3 of 3 rows - consistently, so the shape is real, but bigger
surprises do not help.

**The variance-mining hypothesis is REFUTED for this grid.** The council's Contrarian and
Outsider both predicted the winner would be the tightest, smallest-n cell winning on noise.
Measured: the tightest cell (20d / 0.50, 384 IS trades) ranks 5th at 1.261; the winner
(20d / 0.10) holds 792 IS trades of the 1,694 available and 196 holdout trades. The lift
comes from the axis with the literature prediction, not from sample shrinkage.

**PRE-REGISTRATION (recorded BEFORE any holdout read - that ordering is the whole point).**
Cell: `drift_window_days<=20, yoy_growth_long_threshold>=0.10, exit time_stop_10d`.
**Trials searched: 390** (15 cells x 26 exits) - the number a grid-stage multiplicity
correction needs, and which B2376 measured as ABSENT from the pipeline (BH-FDR runs at the
roster stage across strategies; PSR is a single-candidate statistic, blind to trials).

**The candidate-cap objection, costed and void (L645).** A tightened gate could only be
non-exact if the engine had TRUNCATED candidates at `max_candidates_per_day=30`, since the
freed slots would hold trades never simulated. MEASURED: pead has a 48-fire day against
that cap, which is positive evidence the cap did not apply - `backtest.py:2417` bypasses it
under cube isolation (`_cand_iter = candidates if self.cube_isolation`). Subsetting is
exact for this cube. The sweep re-checks this per strategy and DISCLOSES when a cube offers
no such evidence.

**NOT on the critical path: the family battery adapter.** The 9-step post-config battery
fires only from the engine's landing hook (`run_phase1a.py:713`). No engine run means no
landing, so the adapter buys this campaign nothing; it stays ticketed for whenever a pead
engine run is actually launched.

**STEP 2 EXECUTED (B2644, owner-fired 2026-09-08: 'build the reader and run step 2').**
Reader: `scripts/offline_holdout_read.py` (all 390 lines in one read per the F5 design; refuses
a second read of the spent holdout). Artifact: `output_audit/b2644_pead_step2_holdout.json` +
its table. **VERDICT: FAIL, 5 of 6 gates.** The pre-registered cell's holdout: sharpe **1.148**
vs the 1.0 bar (PASS, +0.148 over the gate), PF 1.91 vs 1.3 PASS, sortino 2.366 vs 1.0 PASS,
n 196 holdout / 988 full PASS+PASS - **the single failing gate is PSR, which returns None**
(denominator_invalid: 1 - skew x SR + excess_kurt/4 x SR^2 = 1 - 1.334x1.148 + 0.181x1.318 =
-0.29, computed from the cell's own moments). MEASURED across the read: PSR is None on 46 of
390 lines whose median holdout sharpe is 1.264, vs 0.382 for the 344 computable lines - the
gate goes incomputable precisely on strongly-skewed winners. Whether an incomputable PSR reads
FAIL (current, fail-closed) or NOT-EVALUABLE (the B2012 three-state precedent for inf PF) is an
OWNER DECISION - S6-B2644a - because it decides this admission; changing a gate after it failed
the cell in front of me is the B2459 class and was not done. Peek bound (diagnostic, labelled):
25 of 390 peeked lines clear all six gates, sharpe 1.001..1.463; none can be promoted off this
read. The Step-1 selection VALIDATED out of sample: production cell holdout 0.844 -> chosen
cell 1.148.

**CORRECTION (B2651, owner-caught 2026-09-08).** pead_with_smart_money_long was earlier waved off as "contained, adds nothing" - WRONG on two counts: containment bars a second independent BET, not a better strategy, and the collinearity ruling cited is a compute-economy rule that does not apply to a zero-engine-hour campaign (L775). Graded honestly on the holdout its IS-star cell is ungradable (n=13) and 0 of 48 IS-selected cells clear 6/6, but 1 hindsight cell clears at holdout sharpe 1.308 > the parent's 1.148 - so it gets its OWN pre-registered Step-2 (S6-B2651), not a dismissal. **RULED 2026-09-09 (option 1; a peeked-admission option was chosen and rolled back the same turn):** the winning old-holdout cell is FORWARD pre-registered - committed before any post-2026-05-05 data exists (output_audit/b2652_peadsm_forward_prereg.json) - and gets ONE six-gate read on the first cube spanning >= 12 forward months; qualify -> roster, else the strategy closes FAIL with no re-pick. 

**FAMILY CLOSED (B2645-B2647, owner rulings 2026-09-08).** The representative was ADMITTED to
PHASE_1B_ROSTER.md (B2645: psr noted missing under ruling (a); B2646's units fix then made psr
COMPUTE at 0.9998 - 6 of 6 gates, no ruling needed - and re-judged the whole roster funnel,
3 -> 7 graded cells, deployable 15). Its declared mirror `pead_short_negative_yoy_growth` is
counted in the roster roll-up. The two contained longs closed by the PRE-REGISTERED sibling
pass (output_audit/b2647_pead_sibling_pass_prereg.json committed BEFORE grading, results in
b2647_pead_sibling_pass.json): `pead_long` 87% contained, own grade BELOW_POWER_FLOOR (holdout
n=4); `pead_with_smart_money_long` 88.3% contained, own IS-selected line holdout sharpe 0.17 /
psr 0.635 - both CONTAINED-IN-ADMITTED-REPRESENTATIVE per the rule fixed in advance.
`pead_short` stays un-campaigned (negative holdout throughout the pre-gate);
`pead_with_insider_confirmation_long` has no rows in the EXIT-EXPANDED cube - CORRECTED at B2649: the trade log holds 10 CLOSED trades for it (2022-11..2025-05, dropped at cube expansion, cause UNKNOWN - RCA S6-B2649c); 10 trades in 4 years is 7.5x under the 75-trade full-period gate by construction, the insider-cluster leg being True on ~1 of 140 base pead bars. NEXT per the working order:
`rsi_oversold_with_smart_money_long` (FLAGGED consolidate-before-tune, S6-B2418), then the
macd family through the collinearity pre-gate.

**OPEN, owner-gated: the single holdout read.** It is a one-way door - firing it ends the
pre-registration for this strategy forever, and the production cell's holdout (0.844 best
exit) is already known. Recommended gating: run the permutation / block-bootstrap null over
the same 390-trial max-selection FIRST, so the holdout number is read against a calibrated
threshold instead of a bare 1.0. See S6-B2638a/b/c.

### D.2 PEAD resim knobs wired + exploratory bucket reconciled (B2686/B2687)

*Source lines 3081-3096, verbatim.*

#### PEAD RESIM KNOBS WIRED + EXPLORATORY BUCKET RECONCILED (B2686/B2687, owner word 2026-09-11)

S6-B2645a EXECUTED: PEAD_DRIFT_WINDOW_DAYS + PEAD_YOY_LONG_THRESHOLD env knobs wired at
signal_loader.py's two bare call sites - kwargs built only when set, production
byte-identical unset; pinned by test_b2686_pead_env_knobs_reach_the_producers (recorder
arms both directions). The admitted pead cell (drift<=20 / yoy>=0.10) is now
RESIM-CAPABLE; the SPECS entry's engine-reachability note corrected in place
(producer_variant_table.py). Band membership for any resim sweep stays a band-review
call (11.2c).

S6-B2636a EXECUTED (build) - premise decayed and re-measured: the importable registry
EXISTS (multiple_testing_correction.EXPLORATORY_STRATEGIES:70, 25 live members) vs 51
docstring-marked; reconciliation in output_audit/b2687_exploratory_reconciliation.json
- 33 marked-not-in-registry + 7 in-registry-unmarked. MEMBERSHIP is owner-ruled: the
33-name promotion menu awaits the owner's word (S6-B2687a); the 7 unmarked need only
cosmetic docstring lines.

### D.3 The first offline campaign's measurements (old §11.2b)

*Source lines 3495-3500, 3565-3567, verbatim.*

Step 1 is a filter over the existing cube. MEASURED for `pead_long_high_yoy_growth_only`: signal
coverage 2,116 of 2,116 fires, and re-applying the production levels returns 2,116 of 2,116
landed fires - so the subset is exact and the whole Step-1 grid costs no engine time.
**Wall-clock MEASURED: 103.9 s** for 15 cells x 26 exits = 390 gradings, dominated by loading the
4.9M-row cube CSV - against 16-40 h for one engine config. This is the owner's
run-producers-once directive in its strongest form: the producers already ran, in R5.

  N x M cells. Only the UNPREDICTED axes spend multiplicity budget. MEASURED for pead: the
  drift-window axis is monotone at 5 of 5 levels of the surprise-size axis (the Bernard-Thomas
  prediction), while surprise-size peaks mid-range at 0.10 in 3 of 3 rows.

---

## E. CROSS-SECTIONAL MOMENTUM (xs_momentum_top_decile, vwap_extension, xs_low_beta)

### E.1 Top_decile breadth Step 1 landed offline (B2673)

*Source lines 2967-2980, verbatim.*

#### TOP_DECILE BREADTH STEP-1 LANDED OFFLINE (B2673, owner word 'Proceed' 2026-09-11)

First campaign run under 11.2b2's two-legs rule and the first use of the extracted
scripts/breadth_step1_grid.py (parameterized by strategy - the L754 contract; the
institutional grid remains the family-hardcoded first instance). Base = the ADMITTED depth
line (xs_momentum_12_1 >= 0.529); reproduction gate matched the admission artifact exactly
(IS 0.751, full n 128). 7 companion axes x IS-retention-quantile levels x exits = 650
graded IS lines, 0 axes coverage-skipped, npt excluded from ranking, HOLDOUT UNTOUCHED
(output_audit/b2673_topdecile_breadth_step1.json). Power floors (15 holdout / 75 full,
counts only): 4 of 7 axes have a viable line; best = pct_from_vwap >= 36.63 /
time_stop_10d, IS 1.928 (ci_lo 0.521) n 52/84 vs base IS 0.751. Step-2 one holdout read is
S6-B2671c, awaiting its own owner word; any qualifier gets the pead control-family
comparison (promoted B2658 rule) before an admission proposal.


### E.2 Top_decile Step 2, the vwap-extension pair, the option-C re-ruling, xs_low_beta (B2678-B2685)

*Source lines 3021-3079, verbatim.*

#### TOP_DECILE BREADTH STEP-2 READ + CONTROL VERDICTS (B2678, owner word 2026-09-11)

S6-B2671c executed on the owner's word ('S6-b2671c proceed'; DISCLOSED-RE-READ - the
subject holdout was first read at B2668, disclosure accepted). ONE read of all 650
registered b2673 cells via scripts/breadth_step2_read.py (shared build_frame with
Step-1 so the steps cannot drift; fail-closed --ruling):
**66 of 650 cells clear all six non-npt gates**
(output_audit/b2678_topdecile_breadth_step2.json). Baseline = the admitted depth line,
HO 2.183 n 41/128 at ts10 - REPRODUCED exactly by the monthly_above_sma_12 cell, which
is a measured NO-OP on this base (True on 128 of 128 base fires), an incidental
verification of the B2668 admission. CONTROL VERDICTS (pead control, promoted B2658
rule): pct_from_vwap's big lift (HO 3.085 vs 2.183) is CONTROL-REFUTED as general
structure (control lift +0.864 vs subject +0.90); monthly_above_sma_12 likewise
(+0.776). news_sentiment_30d >= 0.188 is the one subject-specific axis (control lift
-0.019) and adds +0.13 HO at a LOWER ci_lo (0.494 vs 0.586) on fewer holdout trades
(32 vs 41). Admission options ticketed S6-B2678a for the owner; recommendation: admit
nothing new - the depth line stands as top_decile's final form.

#### VWAP-EXTENSION STANDALONE PAIR WIRED + PROXY READ (B2680, owner word 2026-09-11)

S6-B2679 executed on the owner's word ('Lets build and test such strategies'): Class 7
pair strat_vwap_extension_momentum_long/_short wired same-turn (221 -> 223 registered,
both EXPLORATORY + DO-NOT-DEPLOY pending cube; threshold 35.0 CHOSEN - midpoint of the
owner-approved ~35-40 band, to be band-swept at the pair's OWN Step-1 on next-cube
fires; mirror per B1382, asymmetry surfaced; lint pin
test_b2680_vwap_extension_pair_fires_correctly; four F-002 pins -> 223; roster + drift
snapshot regenerated). PROXY FEASIBILITY READ (PROXY-POPULATION label - entries are
bars where SOME recorded R5 strategy fired, 52,725 unique, coverage 1.0000; NOT the
standalone's true universe; output_audit/b2680_vwap_extension_proxy.json): 6,550
long-proxy entries -> holdout 0.228 at breakeven_plus_trail, -0.349 at time_stop_10d -
0 of 2 exits near the gates. HONEST REVISION: the filter's lift lives in the
INTERSECTION with already-selective entries (top_decile 3.085, pead control 1.708),
not in the raw condition on a broad population - the standalone thesis is WEAK at the
naive threshold on the proxy; the next cube gives the true-universe verdict.

#### TOP_DECILE RE-RULED TO OPTION C - the breadth stack ADMITTED (B2684, owner word 2026-09-11)

S6-B2678b: the owner re-ruled the B2678a option-A decision to OPTION C on the B2682
per-year evidence (filtered beats base 4 of 4 gradable years; 2022 = abstention).
Admitted line: depth xs_momentum_12_1 >= 0.529 AND breadth pct_from_vwap >= 36.6266,
time_stop_10d - HO 3.085 ci_lo 1.200 psr 0.999 PF 4.829 n 32/84, IS 1.928; metrics
re-derived fresh and asserted equal to the b2678 Step-2 row (fail-closed) in
output_audit/b2684_topdecile_breadth_admission_grid.json; admission entry SUPERSEDED in
place with the full chain (B2668 -> B2678a A -> B2678b C) and labels
CONTROL-REFUTED-ATTRIBUTION + DISCLOSED-RE-READ + GRID-SELECTED. Deployable stays 28
distinct (same strategy set); the B787 EXPLORATORY tag rides; engine wiring of BOTH
added gates remains the S6-B2411-class NEW-GATE build. The A-ruling's rationale (one
tape factor double-counted across strategies) survives as a PORTFOLIO-level concern -
flagged for the Phase-1B blended review where max_drawdown/calmar re-engage.

#### XS_LOW_BETA ADMITTED AT BASELINE (B2685, owner word 2026-09-11)

S6-B2674a resolved by 'All open tickets implement now': xs_low_beta_with_smart_money_long admitted at its BASELINE time_stop_10d line - no
added gate, so no engine change is needed for this row. HO 1.510 psr 0.995 PF 2.286
n 73/452, IS -0.198 (the IS/holdout-inversion label rides). Metrics re-derived fresh
and asserted equal to the B2674 measurement row (fail-closed) in
output_audit/b2685_xslowbeta_admission_grid.json; roster re-rendered -> 29 distinct
(test_b2417 moved 28 -> 29). Surfaced by an owner-ruled measurement, not a search grid;
it also clears at r_multiple_2r (1.296), so the line is not single-exit fragile.

### E.3 Approval-flow violation lineage, L779 (old §11.2c)

*Source lines 4007-4011, verbatim.*

The B2660 admission doctrine (all-six-holdout-gates = admissible) sets the CRITERION; it does
not waive the per-stage APPROVALS above. Violation lineage: L779 - the top_decile campaign ran
band design, the Step-2 spend and admission on 'start the queued campaign' alone; the owner
caught it and RATIFIED the admission after the fact (2026-09-10), and this section exists so
ratification is never needed again.

---

## F. CANDLE FAMILY (three_white_soldiers / three_black_crows_short - ADMITTED 2026-09-26, B3115)

### F.1 The candle instance - second worked derivation, S6-B3089 (old STEP 3)

*Source lines 1679-1768, verbatim.*

#### THE CANDLE INSTANCE - SECOND WORKED DERIVATION (S6-B3089, 2026-09-23)

Added because the Step-2 procedure had been written as one campaign's story:
61 family-specific tokens across 42 lines, including procedural steps reading
*"Config 1 = sw50sp50"* and a MANDATORY pre-triage marked *"It has now been
RUN"*. A rule with two instances is much harder to mistake for a narrative.

**FAMILY:** `three_white_soldiers` (candle_anatomy). `<K>` = 1 knob-cell x 24
registered exits per config, NOT 300.

**STEP-1 BASIS, verified not assumed.** 18 landed configs, `_sweep_200.txt`
(200 tickers, confirmed 200 lines), window `2024-05-05 -> 2025-05-05` - so
exactly **200 ticker-years**, which is what makes the 10.88x Step-2 scaling
apply unchanged. Each config's cube holds `rows / results_n_exits` trades per
cell; verified `rows / 24 == fires == admit.full_period_n` on 18 of 18.

**THE SLATE, by the mechanical rule in STEP 2 ENTRY** (rank on
`step1_ranking[0].is_ci_lo`, duplicate-signature collapse, ties to the
deterministic lower config index, take the first 3). No signature collapsed -
all 18 best-rows carry distinct signatures:

| order | config | knobs (body/step/wick) | is_ci_lo | is_sharpe | IS n | tier |
|---|---|---|---|---|---|---|
| 1 | **c14** | 0.5 / 0.0 / 0.3 | +0.225 | 0.993 | 98 | MID |
| 2 | **c08** | 0.3 / 0.0 / 0.3 | +0.075 | 0.630 | 181 | DEEP |
| 3 | **c13** | 0.5 / 0.0 / None | +0.067 | 0.720 | 137 | DEEP |

Next two, recorded so a later widening need not re-derive them: c01
(+0.048, n 560) and c04 (+0.040, n 240).

**READ THE TIER BEFORE THE RANK.** The slate leader is the SHALLOWEST of the
three - n=98 against 181 and 137 - and across all 432 graded cells only **10
carry a positive lower bound**. This is the effect the tier column exists to
expose (RANK IS NOT TRUSTWORTHINESS), and it is why the tier column was
restored to the unified renderer at B3088.

**PRE-TRIAGE (mandatory, run for THIS family per B3089).** Step-1 scope 200
ticker-years; Step-2 full period 544 x 4 = 2,176 (**10.88x**), Step-2 holdout
544 x 1 = 544 (**2.72x**). Projecting each config's WORST per-cell count:

| config | worst Step-1 n | projects to full (bar 75) | projects to holdout (bar 15) | verdict |
|---|---|---|---|---|
| c14 | 98 | 1,066 | 267 | **clears both** |
| c08 | 181 | 1,969 | 492 | **clears both** |
| c13 | 137 | 1,491 | 373 | **clears both** |

**RESULT: the pre-triage excludes nothing, by a margin of more than 13x on the
binding bar.** As in the smc campaign, the trade floors will not be what
decides this strategy - the four statistical gates will. **The same limitation
rides:** no candle Step-1 config ran a day of 2022-23, so the fire rate in the
two added years is UNMEASURED.

**COST, projected per config from ITS OWN Step-1 base (S6-B2364's rule, never a
median):**

| config | step-1 measured | step-2 projected at 10.88x | legs at the 4.5h cap |
|---|---|---|---|
| c14 | 1.989h | **21.6h** | 5 |
| c08 | 2.004h | **21.8h** | 5 |
| c13 | 1.506h | **16.4h** | 4 |
| **slate serial, if the waterfall never stops** | | **~59.8h (2.5 days)** | 14 |

The waterfall means only config 1's 21.6h is committed at launch. **B2107's 5h
hard cap is satisfied by LEGGING, not by shortening the run** - `leg_cap_hours`
4.5 with `max_legs` 6 - which is the sanctioned mechanism and the one the smc
Step-2 template uses.

**SPEC SHAPE - the window and universe are NOT typed.** `phase_table.resolve(2)`
injects window `2022-05-05 -> 2026-05-05` and `output_audit/r5_universe_544.txt`
from the phase table above, and `spec_refusals` refuses a spec that types them
(B2713/L788). A Step-2 candle spec therefore declares `step: 2`,
`step1_cube: false`, the leg cap, an explicit `pool_workers`, and one arm
carrying the config's four `CANDLE_*` env knobs - and nothing else about scope.

**THE 2026-08-30 AMENDMENT (S6-B2409).** The original D1 stop condition was *qualifies AND is
ROBUST* - ROBUST meaning the holdout Sharpe cleared the 1.0 gate by more than the 0.333
selection-noise floor (i.e. holdout > 1.333). The owner retired that floor and the
ROBUST/PROVISIONAL split **in their entirety**: clearing the six gates IS qualification and IS the
stop condition. In code, roster_core.qualifier_margin(holdout_sharpe) reports the margin over the
live pooled gate as a plain number - no floor argument, no label - and the grid payload's
qualifier key is `qualifiers` (every PASS row). The old mechanics (robust_status, the floor
constant, the provisional_qualifiers key) are removed and pinned removed
(test_b2409_floor_retired_margin_measures_live_gate). Applied retroactively to config 1: its 3
gate-clearing combinations (one parameter set, tail_n variants) are QUALIFIERS, so **the waterfall
stop condition is MET at config 1 and configs 2/3 are not run**. The owner retained the tail_n=20
member (ruling 2 of the same date, S6-B2410).

**NO separate baseline run is needed** (L423) - all six gates are ABSOLUTE thresholds, so admission
depends on a candidate's own metrics. Valid on the appended universe because `--cube-isolation`
bypasses the candidate cap (backtest.py:1763).

### F.2 Step-2 launch instance c14 - spec, the drift incident, runtime (old STEP 3.2 / 3.3)

*Source lines 1847-1850, 1832-1845, 1862-1866, verbatim.*

**CANDLE INSTANCE (three_white_soldiers c14, B3089):** output_audit/b3089_candle_tws_c14_step2_spec.json;
arm env CANDLE_N_BARS=3, CANDLE_MIN_BODY_PCT=0.5, CANDLE_MIN_STEP_PCT=0.0, CANDLE_MAX_WICK_PCT=0.3
(backtest/config.py:2487-2490 - the wick knob's None level is the empty string); fires_at_production
199 from the family's step-0.5 smoke.

- **`allow_engine_drift: true` IS THE TEMPLATE VALUE - `false` KILLS A MULTI-LEG WAVE AT ITS
  FIRST LEG BOUNDARY AFTER ANY COMMIT (S6-B3093).** `drift_check` in `scripts/launch_sweep.py` has
  TWO halves: it refuses whenever HEAD differs from the manifest's `frozen_sha` - so a queue row
  or a monitor report refuses the next leg exactly as an engine commit would - AND it refuses when
  an engine-consumed path is DIRTY (uncommitted; launch_sweep.py:77-81). **`true` turns off BOTH**
  (launch_sweep.py:70-71 returns before either runs), so the rule it leaves is *no engine EDIT OR
  commit until landing*, and the monitor must `git status` the engine paths, not only `git log`.
  (B3094 CORRECTION: this bullet first said the check *does not look at engine code* - false.) This project commits every turn (CHECKLIST #67 / #94). **MEASURED
  2026-09-24:** the candle c14 Step-2 wave ran leg 1 to its 4.5 h cap at sim-day 329, then leg 2
  was REFUSED because four queue-only commits had moved HEAD; `git diff` over `backtest/` between
  the pinned sha and HEAD was empty. With `true`, the safety rests on the rule the `run_wave.py`
  B2174 comment names - **no engine edit or commit until the wave lands** - so keep it. `false` is right
  only for a single-leg run. Pinned by
  test_b3093_drift_check_refuses_any_commit_not_only_engine_commits (renamed B3099, when the content
  compare shipped: test_b3093_drift_check_compares_content_not_shas).

**CANDLE INSTANCE (three_white_soldiers c14, pool_workers 6):** leg 1 of attempt 2 ran uncontended
from sim-day 0 to 329 inside its 4.5 h cap - **49.49 s/sim-day** by the B2127 rate line in
output_audit/b3091_c14_step2_launch.log - so the whole window is about 13.8 h. Free commit fell to
**1.58 GB** at 02:49 and Windows grew the system-managed page file, taking the commit limit from
47.63 to 49.65 GB, with no low-memory event (output_audit/c14_step2_monitor_readings.jsonl).

### F.3 Actuation measurement, S6-B2860 (old §11.0b)

*Source lines 3413-3418, 3420-3424, verbatim.*

**THE CLASS.** Table A may define a band for a producer parameter that the producer does not
contain. MEASURED at S6-B2860: the candle anatomy bands P1.1-P1.4 named n_bars, a body
percentage, a step magnitude and a wick cap; `compute_candles` had the literal 3 inside
`range(1,4)` and NO body, step or wick test at all. Three of the four parameters did not exist
in any form. The ruled Step-1 SEARCH is *all fire-adding configs*, so with no actuator the
search had nothing to vary and 54 configs would have produced 54 BYTE-IDENTICAL runs.

**WHY IT SURVIVED.** `validate_spec` refused a resim level with no env NAME, and offered the
escape *strike them or add the knob*. It never checked that a declared name is READ: a spec
declaring `CANDLE_TOTALLY_FAKE_KNOB_NOBODY_READS` validated CLEAN (measured B2866). So the
escape could be satisfied by typing a name - the L751 class, where a flag accepted, stamped
into the artifact and never applied is worse than one that errors.

### F.4 Regime-map evidence on the soldiers' own cubes (added B3096 from ledger rows S6-B3094c / S6-B3095)

Source: the ledger rows S6-B3094c (restated at B3095 on this family's artifacts only) and S6-B3095 in `EXECUTION_QUEUE.md`, 2026-09-24. c14's Step-1 cube came from a RESUMED invocation (its gate receipt carries `--resume-from-checkpoint`) and records real regime flips only from 2025Q1 - 23 of its 98 `regime_flip` rows; c08 and c13 ran fresh (no resume flag) and record them from 2024Q3. A resume of the c14 Step-2 wave would carry the regime map only for days from 330 on. The owner answered option (a) - fix the engine first, rebuilding the map and its day-to-day state at every leg start - and then said "Pause" before any edit; the fix is BLOCKED on the owner's word (runbook §4.8).

**UPDATE B3098 (2026-09-24).** The owner lifted the pause ("Approve all other recs") and fix (a) landed at B3098: at every resume the engine replays the regime classifier over each day the resumed loop skips, writes `regime_map_coverage.json` at the run end and records every boundary in `resume_boundaries.json`. MEASURED on a deliberately narrow run - 20 large-cap tickers, three_white_soldiers at production params, 2024-05-06..2024-09-03: split into 9 legs at 8 resume boundaries, it matched the same run in one go row for row in the cube, with the regime map 83 of 83 days in both (`output_audit/b3098_resume_equivalence.json`). The c14 Step-2 wave above was discarded by the owner (S6-B3092); c14's Step 1 is re-run fresh on the B3098+ engine to re-rank it against c08 and c13 before Step 2 restarts (S6-B3094d).

### F.5 The Step-0.6 survival example, S6-B2822 (old §11.2 row 0.6, with its table header)

*Source lines 3477-3478 and 3481, verbatim - the old §11.2 table's header and its row 0.6, joined as one table.*

| Step | Do | Command / mechanism | Must leave | Gate to the next step |
|---|---|---|---|---|
| 0.6 | **BRANCH: is every swept level OFFLINE-FREE?** For each parameter, ask whether the MAGNITUDE it thresholds was persisted in `signals_at_entry` at fire time. If EVERY scheduled level is a tightening of a persisted magnitude, Step 1 needs NO engine run - go to SS11.2b and skip steps 1-1.4. If ANY level loosens, or reads a magnitude the cube does not carry, that level is engine-only and the normal path applies to it | `scripts/offline_level_sweep.py` (its four refusals answer this mechanically: reproduction, coverage, join, truncation) | the decision recorded in the spec's `note` and in the queue row, per parameter | a level called free must REPRODUCE the landed fire set at the production values - anything below 1.0 means the persisted magnitude is not the quantity the engine thresholded, and the sweep refuses. **B2822 branch for the 38 changed-since-R5 (11.2b4): run the SURVIVAL FILTER FIRST and reproduce against the SURVIVING subset** - for a strategy whose entry condition moved, the raw landed set contains old-gate fires by construction and a 1.0 reproduction against it is impossible for the wrong reason (morning_star survives 46.2%); the free-level contract binds the current-gate fires |

### F.6 The two-Sharpe-column ruling and its measurement on this family's configs (old §6.4, S6-B3021)

*Source lines 472-472, verbatim.*

**TWO SHARPE COLUMNS, OWNER RULING 2026-09-23 (S6-B3021 option c).** The single column `best IS-Sharpe` NAMED a maximum and CARRIED the Sharpe of the best-`is_ci_lo` row. Selecting on `is_ci_lo` is correct and deliberate (L455 - a higher Sharpe can carry a negative lower bound); the LABEL was not, and it silently broke the B2182 diagnostic below, which states that `max - median` IS the selection artifact. MEASURED across the 14 landed candle configs: 2 disagree - `candle_tws_c06` printed 0.310 against a true max of 0.379 and `candle_tws_c12` printed 0.205 against 0.394, both maxima sitting on a DIFFERENT exit - so the artifact read 0.651 and 0.703 against a true 0.720 and 0.892. **`max IS-Sharpe` is computed over the GRADED POPULATION, the same rows as the median, never over `step1_ranking`** (top 10 by ci_lo, a SELECTED set - L708): the two coincide for candle at 24 graded rows and need not for a family with hundreds of combinations, and `max - median` must come from one population or it is not a difference. Pinned by `test_b3023_table_c_carries_max_and_selected_sharpe_separately`, whose fixture asserts the two columns DISAGREE (a fixture where they match would stop testing the thing) and which checks `max >= selected` across every landed candle artifact.

---

## G. FAMILY EXAMPLES OF CLASS-LEVEL COMMANDS AND ARTIFACTS

### G.1 Step 0.5 smoke - the first family's instrument (old STEP 0)

*Source lines 1305-1311, verbatim.*

Instrument the qualifying event first. **FAMILY EXAMPLE (smc) - generic form (SS11.2 step 0.5):
count the strategy's fires on 6 megacaps at production params via the producer or precompute
(institutional used `build_institutional_persistence_precompute.py` + a `python -c` count):**
```bash
PYTHONPATH=. python scripts/instrument_breaker_block.py --ticker AAPL \
  --start 2022-05-05 --end 2026-05-05 --out output_audit/<STRATEGY>_instr.json
```

### G.2 Step-1 spec and knob examples (old STEP 1.3)

*Source lines 1476-1483, 1488-1500, verbatim.*

```bash
#### spec: copy output_audit/b2527_icg_span50_spec.json, change ONLY strategy_subset / wave / arms[0].env
PYTHONPATH=.:scripts python scripts/launch_detached.py --chain --batch <bNNNN> \
  --specs output_audit/<bNNNN>_<STRATEGY>_cfg<N>_spec.json [more specs, information order] \
  [--wait-for output_audit/<running wave>_wave_summary.json]
#### -> Task Scheduler task stockpicks_chain_<bNNNN>_<ts> (observe it Running - S6-B2529a);
#### per spec: run_wave.py -> launch_sweep.py -> prelaunch_gate.py -> run_phase1a.py, gate_receipt.json
```

```bash
STRATEGY_SUBSET_FILE=output_audit/_subset_<STRATEGY>.txt \
OPTIMIZATION_MODE=1 \
SMC_SWING_LENGTH=<P1_value> STRAT_EMA_SPAN=<P6_value> \
PYTHONPATH=. python backtest/run_phase1a.py \
  --tickers-file output_audit/_sweep_200.txt \
  --phase 1a-beta --cube-isolation \
  --no-agents --no-news --no-git --no-walk-forward \
  --screen-pool-workers 3 \
  --start 2024-05-05 --end 2025-05-05 \
  --max-run-hours 4.0 \
  --output-dir output_<STRATEGY>_cfg<N>
```

### G.3 Grader and renderer examples (old STEP 2 GRADE)

*Source lines 1603-1611, 1627-1637, verbatim.*

**FAMILY EXAMPLE (smc) - generic form: the family grader named in SS11.1 R4 (institutional:
`grade_institutional_config.py --cube output_icg_<cfg> --min-consecutive-quarters <P4>
--growth-lookback-quarters <P5> --growth-multiple <P6> --span <P9>`); the battery runs it on every
landing (B2520), so this hand form is for a re-grade only:**
```bash
PYTHONPATH=.:scripts python scripts/tighten_breaker_block.py \
  --cube output_<STRATEGY>_cfg<N>/trade_exit_detail.csv \
  --out output_audit/<STRATEGY>_cfg<N>_grid.json
```

**Generate the locked artifact. Since B2579 (S6-B2573c) `--keys` DEFAULTS to the family's own
`tools.grid_keys` (smc `close_mitigation,break_pct_max,age_bars_max,tail_n`; institutional
`combo`), so pass it only to override - the smc keys spelled out below are that default, not a
value to copy onto another family:**
```bash
PYTHONPATH=. python scripts/producer_variant_table.py \
  --strategy <STRATEGY> \
  --results output_audit/<STRATEGY>_cfg<N>_grid.json \
  --keys close_mitigation,break_pct_max,age_bars_max,tail_n \
  --out output_audit/PRODUCER_VARIANT_TABLE_<STRATEGY>.md
```

### G.4 Battery step 2 - family grader and free-levels commands (old MANDATORY POST-CONFIG ANALYSIS step 2)

*Source lines 2392-2427, verbatim.*

#### 2. Grade - with the CONFIG'S OWN parameters (PER FAMILY - B2569 generalisation)

**This step is family-dispatched, never strategy-specific prose.** The battery
(`run_postconfig.py::FAMILIES`) fails CLOSED on a strategy with no registered grader; this doc
previously showed only the smc command, which is how an entire analysis step (free levels) got
executed once at strategy level and never per config (the N1 class bug, b2569 audit). The step
has TWO legs on every landing and step 2 is DONE only when BOTH succeed:

**(a) the family grader, at the manifest's own parameters (FAMILY EXAMPLES - both registered
families. Since B2579 a third family is ONE declaration: a `tools` adapter block in its SPECS entry
(keys / grid_keys / grade / spot_check / single_combination, optional free_levels + engine_anchors),
from which `run_postconfig.family_entry` builds the row - an incomplete block is not a family and
`run_postconfig.FAMILY_REFUSALS` says which piece is missing, so the B2578 launch gate refuses the
spec before the engine spends the hours):**
```bash
#### smc_breaker_block family:
PYTHONPATH=".;scripts" python scripts/tighten_breaker_block.py --cube output_cfg<N>/trade_exit_detail.csv \
  --swing-length <THE SW THIS CONFIG RAN> --min-n 10 --out output_audit/<batch>_cfg<N>_grid.json
#### institutional_committed_growth family:
PYTHONPATH=".;scripts" python scripts/grade_institutional_config.py --cube output_icg_<cfg> \
  --min-consecutive-quarters <P4> --growth-lookback-quarters <P5> --growth-multiple <P6> --span <P9>
```
**Parameters MUST match the run.** The smc grader RE-DERIVES every fire; a mismatch silently
drops the fires that do not reproduce - cfg2 lost 167 of 420 that way (L454); the union
diagnosis-loss gate aborts above 2pct. The institutional grader REFUSES non-production P7/P8
values (L751 - they are artifact stamps, not filters).

**(b) the FREE levels of every PERSISTED parameter, on THIS config's cube:**
```bash
PYTHONPATH=".;scripts" python scripts/grade_free_levels_institutional.py --cube output_icg_<cfg>
```
Levels come from SPECS `free_band` (single source). The tool gates itself: every covered landed
trade must RE-PASS the production gate offline (REPRODUCTION line printed) before any level is
graded - a reproduction failure exits 2 and the battery FAILS step 2 closed. Empty
`signals_at_entry` rows (S6-B2512 class) are counted and excluded, never silently failed. A new
family's free-levels grader is part of registering the family, not a later enhancement.

### G.5 Battery step 4 - the first family's spot-check command

*Source lines 2509-2511, verbatim.*

```bash
PYTHONPATH=. python scripts/spot_check_trades.py   --cube output_cfg<N>/trade_exit_detail.csv --n 50   --swing-length <SW> --ema-span <SPAN>
```

### G.6 The pre-B3096 run table's family examples (old §11.2, STEP 0-4 numbering)

*Source lines 3477-3478, 3480-3480, 3482-3482, verbatim.*

| Step | Do | Command / mechanism | Must leave | Gate to the next step |
|---|---|---|---|---|

| 0.5 | Instrument ONE ticker at the production params to see fires exist (family example: `instrument_breaker_block.py` for smc; institutional used the precompute builder + a `python -c` count). Generic form: count fires of the strategy on 6 megacaps at production params | family script or `python -c` | a fire count > 0 recorded in the spec's `note` | fires > 0 (a 0 here is a producer defect, not a search) |

| 1 | Write ONE spec per fire-adding combination (`output_audit/<batch>_<cfg>_spec.json`: `strategy_subset`, `tickers_file` = `_sweep_200.txt`, window, `arms[0].env` with every knob, `max_run_hours` <= 5, `resume`); copy an existing spec (`b2527_icg_span50_spec.json`) and change ONLY the knob values + names | spec file | the spec, diffed against its template in the turn | every knob in `arms[0].env` is a declared SPECS knob at a band level - `launch_refusals` (B2578) refuses the spec otherwise, and `launch_sweep.arm_env_matches` refuses an UNSET or mismatched one in the process env |

### G.7 Recovery-probe template (old §11.2l L3)

*Source lines 3946-3947, 3951-3951, verbatim.*

| # | Do | Mechanism | Artifact | Gate to next |
|---|---|---|---|---|

| L3 | **RECOVERY PROBE - where feasible (owner-ruled 2026-09-16).** FEASIBLE = the producer recomputes offline from cached OHLCV (the diagnose_* pattern; smc primitives and derived-precompute families qualify). Run the producer at each looser level over the L0 population's bars; measure the share gaining the binding leg; scale to a projected fire count, STATED AS A LOWER BOUND (bars where no consumer fired are invisible). A band whose probe projects BELOW the 100 floor is proposed only with a PROBE-BELOW-FLOOR label. INFEASIBLE producers are labelled PROBE-INFEASIBLE with the reason, and **starvation alone plus the owner's band word suffices** | a diagnose_-family script per producer (diagnose_smc_lsr is the template) | the probe artifact with per-level recovery shares | probe run, or PROBE-INFEASIBLE named |

### G.8 Table C / Table D / exit-registry artifacts of the first family (old §6.4-§6.5)

*Source lines 487-487, 509-513, 573-578, 593-598, 613-628, verbatim.*

**Superseded text (B2138/B2141, kept for lineage).** The funnel row itself carries the BAND VALUES, comma-separated and semicolon-delimited: `P1=20(fixed); P2=False,True; P3=1,2,3,5,10,20; P4=60,120,180,250,None; P5=0.01,0.02,0.03,0.05,None; P6=200(fixed)` - the values for each SEARCHED axis and the fixed VALUE for the two cross-config axes. B2141 replaced counts with values because two configs that searched DIFFERENT grids of the same width are indistinguishable by count alone. The delimiter is a SEMICOLON: a pipe splits the cell into six columns and destroys the table, which is what the first render showed. Values sort numerically through ONE shared helper used by both this column and the block below (L593: two sorts of the same values diverge on the first edit) - so a pasted row says which axes carried the search without a second table. P1 and P6 are read from the artifact's own `config` block, which `tighten_breaker_block.py` has recorded since B2138; before that they were written NOWHERE, which is why a swing-10 cube could be re-graded as swing-20 (S6-B2136) and why pre-B2138 artifacts read `?` there.

**PARAMETERS TESTED (added B2137, owner directive; family-complete since B2585).** Beneath the funnel, a second block names the bands each config exercised, one column per parameter of its family - the same derivation and the same markers as the funnel cell above, so the two renders cannot contradict each other. For the SMC family that is P1..P6, read from the result rows' own parameter keys; for the institutional family it is P1..P9:

| config | P1 swing_length | P2 close_mitigation | P3 tail_n | P4 age_bars_max | P5 break_pct_max | P6 span |
|---|---|---|---|---|---|---|
| `cfg1` | not recorded | 2: False, True | 6: 1, 2, 3, 5, 10, 20 | 5: 60, 120, 180, 250, None | 5: 0.01, 0.02, 0.03, 0.05, None | not recorded |

**TABLE D-2 IS RETIRED — B2725, OWNER CATCH. Its axis columns are now columns of TABLE D itself, and the landing report emits no D-2 section.** MEASURED CAUSE: there were TWO Table D renderers. `table_d_render.py` was built to the B2699 ruling (one unified table, a column per producer band) and renders the OFFLINE level-sweep artifacts; `producer_variant_table.table_d` renders the GRID artifacts and kept this split, which B2723 then wired into every landing - making the shape the owner had rejected the one MECHANICALLY REGENERATED per config. The duplicated `sw`/`sp` columns are gone because they ARE P1 and P6. Pin: `test_b2725_landing_table_d_is_unified_with_every_producer_band` (five arms, fail-proofed by deleting a band from the header); CHECKLIST #303 / L790. The superseded rationale is preserved below for lineage and NO LONGER GOVERNS. A second
table rather than more columns because at 18 columns a markdown table wraps, which
is exactly how Table C lost four columns three times. Columns: `# | config |
P1 swing | P2 close_mit | P3 tail_n | P4 age_bars | P5 break_pct | P6 span |
npt_excl`. P2-P5 were already in every ranked row's `admit` dict and simply never
displayed — hiding four of six swept axes was a display defect, not a data gap.

**SCOPE CAVEAT (S6-B2499 audit finding):** the `sw`/`sp` columns and ALL SIX D-2
axes are read from HARDCODED keys of the smc_breaker_block spec
(`P1_swing_length`, `close_mitigation`, `tail_n`, `age_bars_max`, `break_pct_max`,
`P6_span`). A grid from another family renders `None` in those cells — it degrades
legibly rather than crashing, but reusing Table D for the institutional family
needs a per-strategy axis map keyed off SPECS. Ticketed S6-B2500.

**`regime_flip` is NOT a third deprecation - it was FIXED, and the difference is measurable per
cube.** The recorded defect (L526 / S6-B1771) is real and permanent for the cubes it describes:

| cube | era | regime_flip rows | real flips | fallback `regime_flip_max_days_20` |
|---|---|---|---|---|
| `output_cfg1` | pre-B2043 | 330 | **0** | 330 (100pct) |
| `output_w1_sw20_span21` | pre-B2043 | 320 | **0** | 320 (100pct) |
| `output_b2114_ref` | post-B2043 | 95 | **42** | 53 (56pct) |

B2043 root-caused it: `set_worker_regime_map` was defined and NEVER CALLED (one occurrence in
the codebase - its own definition), beside a placeholder that fabricated a "no" answer. Both
fixed; the flip branch went live. `roster_core.measure_degraded_exits` confirms it per cube -
the four pre-fix cubes still collapse the `time_stop_20d`/`regime_flip` pair, and the post-fix
reference cube lists only `reverse_signal` -> `atr_trail_1x`. **This is why the runbook measures
degeneracy per cube (#252) instead of maintaining a list: a hand-kept list of broken exits goes
stale the moment one is repaired, and a stale list nearly retired a working exit at B2139.**

---

## H. SHARED LAUNCH MEASUREMENTS (both families)

### H.1 The memory-ceiling rules as written with both families' measurements (old STEP 3.3)

*Source lines 1878-1893, verbatim.*

**Three rules this produced, each of which cost something to learn:**

- **A pyramid alongside a live wave is not free.** On the smc b2399 run the engine alone ran 48-58 GB committed of 63.63;
  engine **plus** a pytest run hit 62.03 GB with **1.61 GB free** - the exhaustion class S6-B2237
  records as having killed three prior runs. Do not run the full suite against a live wave.
  **SEQUENCE IT BEFORE THE LAUNCH - there is no leg-boundary window (B3091).** This bullet used
  to say *defer the commit to a leg boundary*, and the third bullet below measured why that
  cannot work: run_wave's leg loop respawns the engine and *the tree came back within
  seconds*. So every commit that needs a pyramid is made and pushed BEFORE the wave launches,
  and the next one waits for landing. **MEASURED AGAIN 2026-09-23 (S6-B3091):** the candle
  Step-2 wave at pool 6 ran beside two pyramids; Windows logged low-virtual-memory events at
  22:56, 23:10 and 23:12 (a pytest at 11.1 GB, then an engine worker at 5.5 GB), the box became
  unresponsive and was restarted from the Start menu, and the run died at sim-day 19 of 1,003.
  `scripts/pyramid_gate.py` now records `engine_inflight` from the engine's own
  `run_heartbeat.json`, because its `chain_inflight` field reads only `serial_chain.log` and
  printed **none** at both ends while that wave ran - a direct run_wave launch never writes there.

### H.2 Monitoring rates (old STEP 3.4)

*Source lines 1911-1913, verbatim.*

- **The diff interval must exceed the expected per-unit time.** At the campaign's own measured rate
  (CANDLE INSTANCE 49.49 s/sim-day; SMC INSTANCE about 1.3-2.0 min/day), a
  60-second window showing no movement is normal, not a stall.

**UPDATE B3114 (2026-09-26) - c14 STEP 2 FAIL; STEP 3 BREADTH RUN ON THE OWNER'S WORD; ITEM 9 RULED (c) FORWARD PRE-REGISTRATION.** The c14 Step-2 restart landed COMPLETE (4 legs, 3 clean resume boundaries, battery exit 0, landing dce47e5d4) and graded FAIL - the IS-selected exit's holdout sharpe -0.051 on 191 of 955 trades (output_audit/output_candle_tws_c14_step2_step2_b0.5_s0.0_w0.3_grid_auto.json). The owner halted the waterfall (c08/c13 holdouts unspent) and invoked Step 3 breadth on c14: the two-exit companion screen over 1,275 R5 fires (459 signals, 9+7 FDR survivors, 5 sign-consistent) clustered to B1 cot_ndx_mmoney_pctile_3y (ge) + B2 sector_strongest_rs (le), band approved (B3 short_interest_observations struck as a coverage proxy); the 192-trial grid on c14's OWN fires (breadth_step1_grid.py --cube-dir, S6-B3112c tooling) headlined B1>=0.8462 IS 1.509 on 161 of 764, priced at p=0.005 by the exact-search permutation null; the ONE holdout read (b3114, ruling verbatim, DISCLOSED-RE-READ) found 1 of 192 cells clearing all six gates - B1>=0.637 at class_time_stop, HO 1.779 psr 0.9653 n 36/343 WITH is_sharpe -0.421 (inversion disclosed) - and the control comparison refuted the universal-overlay alternative (lift -0.664 on the control's own fires). OWNER RULING 2026-09-26 'C approved': no admission; the cell is FORWARD PRE-REGISTERED confirm-or-strike in output_audit/b3114_tws_c14_breadth_forward_prereg.json (b2652 form: one hypothesis, one read, >=15 forward trades after 2026-05-05 or it expires). The campaign closes with the thread parked on the forward trigger.

**UPDATE B3115 (2026-09-26) - ADMISSION SUPERSEDES THE (c) PARKING.** Hours after ruling (c), the owner ruled verbatim: 'Approved add this cell to the phase 1B roster along with the mirror short strategy.' three_white_soldiers is ADMITTED at the c14 breadth line (producer n_bars 3/body 0.5/step 0.0/wick 0.3 + cot_ndx_mmoney_pctile_3y >= 0.637, exit class_time_stop; HO 1.779 psr 0.9653 PF 2.154 sortino 2.873 n 36/343; labels GRID-SELECTED-OWNER-RULED + DISCLOSED-RE-READ + IS-HOLDOUT-INVERSION with IS -0.421) as admissions entry 15 (S6-B3114b), rendered into PHASE_1B_ROSTER.md by the S6-B2413 identity-only pipeline - the renderer gained the read-tool evidence dialect (all_live_gates/full_n) as S6-B3114b's pinned helpers. The REGISTERED mirror strat_three_black_crows_short is counted per the standing mirror policy (pattern-only; the breadth filter has no ruled economic mirror - asymmetry surfaced). The b3114 forward registration STAYS LIVE as additional evidence per the B2660 doctrine (never a strike condition post-admission). Deployable total 29 -> 31 distinct (15 Step-2 admissions).
---

## I. BOLLINGER FAMILY (bollinger_lower - CLOSED BY THE OWNER, NOTHING ADMITTED)

Appended B3127 (2026-09-29, S6-B3120h): the campaign records owed by runbook 4.7/4.8/4.9,
written from the committed artifacts named per section. bollinger_lower is a DUAL strategy
(long lower-band reclaim / short upper-band reclaim) gated on the STRAT_EMA_SPAN trend leg.

### I.1 T3 band ruling and R1 registration

- **T3/Q2 owner ruling 2026-09-27, verbatim: "Q2 approved one line change fix. I want to test
  various spans."** The one-line fix made the gate SPAN-KEYED (screener.py:1856-1857 reads
  s.get(f"price_above_ema_{STRAT_EMA_SPAN}") / below_ema_{...}); the approved span band is
  production 200 + resim {9, 20, 21, 50, 100, 150, 250}.
- **R1 (B3119):** SPECS["bollinger_lower"] promoted from PHASE0 with the full tools adapter
  (spot_check_bollinger.py / grade_bollinger_config.py / grade_free_levels_bollinger.py);
  ONE engine axis - STRAT_EMA_SPAN drives BOTH the P3 (short) and P4 (long) legs. EMA_PAIRS
  is the producer actuator for non-default spans (250).
- **Records repair (B3127, S6-B3120h):** table_a_bands._EMA200 now DERIVES the band + actuator
  from the SPECS entry (the stale [150,200,250]/env-None literal had reverted every
  regeneration); build_table_a extracts span-keyed f-string legs and counts the one env knob
  ONCE in the factorial (ENGINE RUNS 8, was double-counted). Pins: test_b3119e + test_b3120h.

### I.2 Step-1 span chain (7 of 7 COMPLETE) and its rank-1 table

Chain of 7 configs, 1y x 200 tickers each, engine-invoked battery terminal on every landing;
CHAIN DONE, monitor retired (S6-B3119). Family grades are NET of cost (grade_bollinger_config
is roster_core-delegated), IS-only, a ranking and never an admission. Rank-1 cells per span
(output_audit/output_bl_spanNNN_spanNNN_grid_auto.json):

| span | exit | is_ci_lo | is_sharpe | fires |
|---|---|---|---|---|
| 9 | breakeven_plus_trail | +0.582 | 0.957 | 308 |
| 250 | reverse_signal | +0.295 | 0.502 | 698 |
| 100 | breakeven_plus_trail | +0.240 | 0.548 | 414 |
| 150 | breakeven_plus_trail | +0.124 | 0.396 | 539 |
| 50 | breakeven_plus_trail | +0.042 | 0.530 | 162 |
| 20 | regime_flip | -0.361 | 0.979 | 37 |
| 21 | regime_flip | -0.458 | 1.030 | 29 |

### I.3 Multiplicity null

B2676 joint shuffle, 200 permutations, seed 20260928
(output_audit/b3119_bollinger_step1_null.json): long p 0.010, short p 0.149,
campaign p 0.0199.

### I.4 Per-leg breadth grids and free levels (bases stated per artifact)

- **Breadth (per leg, GROSS basis - breadth_step1_grid scores raw pnl_pct; S6-B3122 class):**
  output_audit/b3119_bollinger_lower_grid_long.json rank-1 time_stop_10d is_ci_lo 1.858 /
  is_sharpe 2.816; ...grid_short.json rank-1 regime_flip 0.318 / 1.76. Rankings only; no
  holdout read.
- **Free levels (NET since B3123 - S6-B3120f):** all 7 span free-level artifacts
  (output_bl_spanNNN_spanNNN_free_levels.json) re-graded on the roster basis
  (clip +/-300, minus 0.2) behind a fail-closed score-reproduction gate - each reproduces its
  landed family grade on 24 of 24 exits, 0 mismatches. The span-9 p8-tight cell reads
  regime_flip ci_lo 0.659 (n 281) vs production regime_flip 0.580: like-for-like gain +0.079.
  The earlier gross +0.769-vs-+0.684 pair is RETRACTED (L877); free-level cells are IS-only
  and take no holdout read in Step 2 (owner-approved pre-registration item 2, 2026-09-29).

### I.5 Step-2 slate, pre-triage and cost (runbook 4.7/4.8)

- **Mechanical slate on step1_ranking[0].is_ci_lo:** (1) span 9 +0.582 n 308, (2) span 250
  +0.295 n 698, (3) span 100 +0.240 n 414 - 0 ties, all DEEP tier (n >= 100). Waterfall runs
  config 1 first; stop on qualification.
- **4.8 pre-triage projection:** smallest slate config (span 9, 308 Step-1 fires) projects
  ~3,351 full-period trades (x10.88) against the 75 floor - clears.
- **Step-2 cost from each config's own Step-1 elapsed_s (x10.88 ticker-years):** span 9
  6,423 s -> 19.4 h; span 250 6,626 s -> 20.0 h; span 100 7,111 s -> 21.5 h; ~5 legs each at
  the 4.5 h leg cap.
- **Owner-approved pre-registration (2026-09-29, "Approve all recs" on the B3122 council
  items):** (1) NET basis written down before the read; (2) production slate only - free-level
  cells not read; (3) up to 3 looks at one holdout, counted in the multiplicity block;
  (4) costs as above; (5) whether an all-three fail counts toward S6-B2178c's re-raise
  trigger remains the owner's, needed only after results.

### I.6 Step-2 waterfall results - configs 1 and 2 (2 of 3 holdout looks spent)

Appended B3139q-r17 (2026-10-01). Window IS 2022-05-05..2025-05-05, holdout
2025-05-05..2026-05-05, 544 tickers; NET basis (pre-registration item 1). Each verdict is the
six LIVE_GATES on the holdout of the exit selected on IS rows only
(rc.select_exit objective=gates), read from each cube's
output_audit/output_bl_step2_p4_NNN_p4_NNN_grid_auto.json step2 block:

| config | span | IS-selected exit | IS n / sharpe | holdout n / sharpe | sortino | PF | psr | full n | gates | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9 | breakeven_plus_trail | 1272 / 0.694 | 465 / 0.422 | 1.282 | 1.681 | 0.9999 | 1737 | 5 of 6 | FAIL |
| 2 | 250 | breakeven_plus_trail | 4116 / 0.425 | 1456 / 0.526 | 1.529 | 1.894 | 1.0 | 5572 | 5 of 6 | FAIL |

- **The failing gate is the same on both: pooled_sharpe** (holdout Sharpe below the 1.0 bar,
  roster_core min_sharpe_overall). Profit factor, sortino, psr and both trade floors pass on both.
- **Config 1** landed 2026-09-30 (chain b3131, 5 legs). **Config 2** ran 3 CAP_STOP legs to sim
  day 914 (INCOMPLETE_MAX_LEGS 2026-10-01 12:22Z), resumed on the owner's word "Continue" from
  the day-914 checkpoint (chain b3119f_cfg2e, one leg), landed COMPLETE 2026-10-01 16:09:55Z;
  battery exit 0, 9 of 9 steps recorded, 0 lens findings, landing commit 83faf4be2.
- **Waterfall state (runbook 4.8):** no config has qualified, so config 3 (span 100) is next. It
  spends the third and last pre-registered holdout look and launches only on the owner's word
  (S6-B3139ab). If it also fails, D6 closes bollinger_lower NEGATIVE for Phase 1B and
  pre-registration item 5 goes to the owner.

### I.7 Step 2 closed by owner ruling; Step 3 BREADTH opened (2026-10-01)

- **Owner ruling 2026-10-01, verbatim:** *"Lets not run step 2 config 3 and directly go to step 3
  breadth"*. Config 3 (span 100) is NOT run (S6-B3139ab DROPPED on this ruling). Step 2 closes
  with 2 of 3 slate configs read, both FAIL 5 of 6 on pooled_sharpe (I.6) - a ruled departure from
  the 4.8 waterfall, stated here so it is never read as a completed slate (D6 did not fire).
- **Step 3 BREADTH (runbook 3.6) state at opening:** items 1-4 DONE at B3119 - 13 axes on the
  production base (R5 cube, span 200), per leg, under the T3 band ruling of 2026-09-27; items 5-6
  re-run on the NET basis (pre-registration item 1) after S6-B3139ag made both breadth
  instruments basis-explicit (the B3119 grids scored raw pnl); item 7 - ONE holdout read of the
  registered cells - waits for its own owner word (runbook 0.6), would be the third look at the
  bollinger_lower holdout (pre-registration item 3) and carries the DISCLOSED-RE-READ label;
  items 8-9 follow it.
- **Open for the owner after results:** pre-registration item 5 was written for an all-three-
  configs fail; Step 2 closed at two by ruling, so whether this counts toward S6-B2178c's re-raise
  trigger is the owner's to rule when the breadth verdict exists.
- **Items 5-6 RESULTS, NET basis (B3139q-r19; output_audit/b3139_bollinger_lower_breadth_net_
  {long,short}.json, production base = R5 cube, the B3119-reviewed 13 axes, IS only):**
  long 806 trials / 806 graded, base time_stop_10d IS sharpe 0.200 net (0.337 gross) n 577; rank-1
  by is_ci_lo cot_rut_commercials_net_pct <= -0.0668 @ time_stop_10d IS 2.643, ci_lo 1.693, n 120;
  joint-shuffle null p = 0.01 (200 perms; null max p95 1.894). Short 780 trials / 754 graded, base
  IS -0.799 net (-0.676 gross) n 615; rank-1 by is_ci_lo defensive_leadership @ time_stop_10d IS
  1.558, ci_lo 0.852, n 206; null p = 0.0547 (null max p95 1.693) - the short search is NOT priced
  below 0.05. Both multiplicity blocks reconcile (806 = 806; 780 = 780).
- **Controls and caveats:** a GROSS re-run of each leg reproduces the committed B3119 grids exactly
  (806/806 and 754/754 cells, max is_sharpe diff 0.0). On this pre-B3098 multi-leg R5 cube
  regime_flip returns figures identical to time_stop_20d on both legs (runbook 4.8) - never read a
  regime_flip cell as its named exit. The rendered Table D drops 208/806 long and 156/754 short
  rows (axes adx and below_ema_N, whose signal keys are not SPECS display labels - S6-B3139an);
  neither leg's top cell is among them (best hidden: long 0.478, short 0.26 ci_lo).
- **Item 7 (the holdout read) waits for the owner's word** (S6-B3139am).
- **The long leg's rank-1 axis is NOT point-in-time (B3139q-r20, EXECUTED measurement; S6-B3139ar,
  owner decision).** The grid reads cot_rut_commercials_net_pct from the R5 trade log's
  signals_at_entry, stored with as_of = entry_date (1622 of 1622 reproduced) against Tuesday-dated
  CFTC reports published on Friday. Under a 3-day release lag 366 of 1192 IS fires and 269 of 430
  holdout fires change value, and the rank-1 cell (le -0.0668 @ time_stop_10d) moves from IS 2.643
  / ci_lo 1.693 / n 120 to 2.195 / 0.646 / n 44 - 76 of its 120 members were in it on reports not
  yet public (the re-grade first reproduced 104 of 104 committed COT cells per leg exactly). The
  file behind the axis holds only the MICRO E-mini Russell 2000 contract, over 67 of ~156
  in-sample weeks (S6-B3139at). The read must not spend the holdout on these cells as graded:
  option A recomputes COT axes point-in-time in the shared loader and re-runs items 5-6; option B
  drops the COT axis and re-runs items 5-6 with the null re-priced (recommended). The short leg's
  rank-1 cell is not a COT cell.
- **Table D re-rendered full-length (B3139q-r20, S6-B3139an + S6-B3139z):** 806/806 long and
  754/754 short rows now render (adx and below_ema_N rows sit in P9's and P3's columns, named as
  companion rows); bands come from SPECS per the owner's S6-B3139o ruling (P3/P4 the 8-span band,
  the PHASE0 pre-registration disclosed). Rank 1 is unchanged on both legs; the short leg's top 12
  changed in 5 positions, where hidden below_ema_9/50 rows outrank the rows shown before.

### I.8 Step 3 items 5-6 re-run without the flagged axes (S6-B3139ar, 2026-10-06)

- **Owner ruling 2026-10-06** (packet row 16, recorded in S6-B3139br): option B, every-flagged.
  Step 3 drops the COT axis cot_rut_commercials_net_pct (read before CFTC released it, S6-B3139as)
  and the 13F axis institutional_new_positions (rows 1, 3 and 4 of the availability sweep); items
  5-6 re-run and the null is re-priced.
- **Run (B3139q-r48):** scripts/breadth_step1_grid.py, 11 axes, NET basis, R5 cube, IS only, joint
  shuffle null 200 permutations seed 20260928 - every setting of the B3139q-r19 run except the two
  axes. Artifacts output_audit/b3139ar_bollinger_lower_breadth_net_{long,short}.json and their
  Table D renders, all rows (650 and 600 non-barred cells). The B3139q-r19 artifacts stay as the
  record of the 13-axis search.
- **Control:** both legs reproduce their base (long IS 0.200 n 577, short IS -0.799 n 615), and every
  row on a retained axis is identical to the committed grid (676 of 676 long, 624 of 624 short).
  The two dropped axes carried 130 trials on each leg.

| leg | trials (was) | best cell by IS ci_lo | null p (was) | null max p95 (was) |
|---|---|---|---|---|
| long | 676 (806) | pct_from_vwap >= 40.4792 @ reverse_signal: IS 1.411, ci_lo 0.911, n 116 | 0.0896 (0.01) | 1.485 (1.894) |
| short | 650 (780) | defensive_leadership @ time_stop_10d: IS 1.558, ci_lo 0.852, n 206 (unchanged) | 0.0547 (0.0547) | 1.693 (1.693) |

- **Reading:** the long leg's search priced below 0.05 only through the COT cell. Without it, neither
  leg's best breadth cell beats the joint-shuffle null at 0.05. The null prices the search, never
  performance (its own label).
- **Caveat carried from I.7:** on this cube regime_flip returns figures identical to time_stop_20d;
  the long leg's 4th and 5th rows and the short leg's top two rows are such pairs.
- **Item 7 (the one holdout read) stays held** for the owner's own word (S6-B3139am).

### I.9 Step 3 item 7 - the one holdout read, both legs (S6-B3139am, 2026-10-06)

- **Owner word 2026-10-06, verbatim:** *"S6-B3139am read"* - given against packet row 17, which
  named this the THIRD look at the bollinger_lower holdout (after Step-2 configs 1 and 2). Label
  DISCLOSED-RE-READ / GRID-SELECTED on both artifacts; controls as ruled in row 17.
- **Defect fixed before the read:** the per-leg filter sat in breadth_step1_grid.main(), outside
  the shared loader build_frame, so breadth_step2_read graded a per-leg Step-1 artifact's cells on
  BOTH legs' fires. build_frame now owns the filter and the reader takes the leg its Step-1 artifact
  recorded. Control: both I.8 grids re-run on the moved filter reproduce their committed rows, null
  and ranking exactly (676 of 676 long, 624 of 624 short).
- **Read:** scripts/breadth_step2_read.py over every registered cell of the I.8 artifacts, NET
  basis, six LIVE_GATES. Artifacts output_audit/b3139am_bollinger_lower_step2_read_{long,short}.json.

| leg | cell-exits read | all-six qualifiers | over cells | IS sharpe < 0 among them | best by holdout ci_lo |
|---|---|---|---|---|---|
| long | 676 | 26 | 9 (axes adx, bb_10_20_pctb, bb_20_15_pctb, pct_from_vwap) | 7 | adx <= 25.142 @ time_stop_10d: HO 1.684, ci_lo 0.850, psr 1.000, PF 2.478, n 149 / 495, IS 0.262 |
| short | 624 (598 holdout-gradable) | 2 | 1 (defensive_leadership) | 0 | defensive_leadership @ r_multiple_3r: HO 1.333, ci_lo -0.042, n 62 / 268, IS 0.851 |

- **Control comparison (item 8), same axis and level on the control's own fires:** on
  pead_long_high_yoy_growth_only, adx <= 25.142 @ time_stop_10d lifts holdout sharpe +0.567 and
  pct_from_vwap >= 40.4792 @ class_time_stop lifts +1.107 - those filters improve an unrelated long
  strategy too, so part of their effect is market structure, not bollinger_lower's edge;
  bb_10_20_pctb <= 0.1828 @ class_time_stop LOWERS the control (-0.121). On
  pead_short_negative_yoy_growth, defensive_leadership @ r_multiple_3r lifts +0.268.
- **Caveats carried:** the search was not priced below 0.05 at Step 1 (I.8: long p 0.0896, short p
  0.0547); 26 of 676 long cell-exits clearing the gates is a holdout scan of the whole registered
  set, not one pre-chosen line; 7 of the 26 carry a negative in-sample Sharpe (IS-holdout
  inversion); one long row is regime_flip, identical to time_stop_20d on this cube (I.6); band
  coverage is incomplete on both legs, so no failure verdict is declarable for the short leg.
- **Admission is the owner's decision** (S6-B3139bt). Nothing is admitted by this read.

### I.10 Campaign closed by owner ruling, nothing admitted (S6-B3139bt, 2026-10-06)

- **Owner word 2026-10-06, verbatim:** *"Close"* - answering S6-B3139bt (admit adx <= 25.142, admit
  bb_10_20_pctb <= 0.1828, or close). bollinger_lower is closed for Phase 1B on both legs: Step 2
  read 2 of 3 configs (both FAIL 5 of 6 on pooled_sharpe; config 3 not run by the 2026-10-01
  ruling), and the Step-3 breadth read (I.9) is spent. No line is admitted.
- **Record:** output_audit/owner_campaign_closures.json carries the closure, so the strategy status
  view reads DONE-OWNER-CLOSED - terminal, out of every work lane, reopened only on the owner's word.
  The campaign's Table A file and artifacts stay as its record.
- **Pre-registration item 5 is now the owner's question** (S6-B2178c): whether this closure counts
  toward that ticket's re-raise trigger. It was written for an all-three-configs fail; Step 2 ended
  at two by ruling, and Step 3 found holdout qualifiers that were not admitted.
- **Item 5 answered 2026-10-13** (owner, approving the recommendation: *"Approve all other
  recommendations"*): the closure does NOT count toward S6-B2178c's re-raise trigger. The
  trigger is a second programme at the institutional shape - 16 configs, 5 of 15 clean positive,
  nothing clearing the bar; bollinger_lower ran 7 Step-1 configs (I.2), read 2 Step-2 configs
  (I.6), and its Step-3 read found 26 long qualifiers clearing the six gates (I.9; none admitted,
  and I.11 measured them indistinguishable from chance) - a different shape. S6-B2178c stays
  DEFERRED, trigger unfired; its b2182 package is redrafted before any re-raise.

### I.11 Were the Step-3 holdout qualifiers noise? Measured after the closure (S6-B3139bw, 2026-10-07)

- **Owner question 2026-10-07, verbatim:** *"i closed because you said qualifying cells were just
  noise in step 3. Is that true?"* The closing recommendation had led with the Step-1 in-sample
  search test (p 0.0896) - evidence about the wrong sample (L904). This section is the holdout's own test.
- **Method:** scripts/breadth_holdout_null.py re-scores the read's own 650 long and 600 short non-npt
  cell-exits on the read's own frame and grade, after 300 joint shuffles of the signal vectors within
  each period (seed 20261007): each cell keeps its exact in-sample and holdout trade counts; only the
  link between a fire's signals and its outcome is broken. Reproduction: the qualifier sets match
  the read exactly, and two independent scratch runs gave identical numbers.

| leg | qualifiers | chance (shuffled) | p | best holdout lower bound | best-of-shuffle median / p95 | p |
|---|---|---|---|---|---|---|
| long | 26 over 9 cells | median 27, mean 29.6 | 0.53 | 0.850 (adx <= 25.142 @ time_stop_10d) | 0.62 / 1.20 | 0.25 |
| short | 2 over 1 cell | mean 2.0, median 1 | 0.42 | 0.069 | 0.02 / 0.56 | 0.41 |

- **Why chance produces so many:** the unfiltered long leg already ran a holdout Sharpe of 0.828 at
  time_stop_10d over 237 trades (0 of 25 exits pass the six gates unfiltered), so a random subset of
  45-196 of those trades crosses the 1.0 bar by sampling alone.
- **Reading:** on this holdout neither the number of qualifiers nor the best cell is distinguishable
  from what random filters of the same sizes produce. The null's known bias - random subsets spread
  over time while real filters cluster - makes its p-values too small if anything, so this verdict is
  conservative. The closure (I.10) stands on this evidence; reopening stays the owner's word.
- **Owner ruling the same day:** S6-B3139bu declined ("1 decline") - a closure of a strategy not on
  the roster is recorded in the status view and not enforced by a refusal.

### I.12 Closure reconfirmed on the holdout's own test (S6-B3139by, 2026-10-07)

- **Owner word 2026-10-07, verbatim:** *"Ok close the strategy"*, given after the I.11 chance test.
  The I.10 closure stands, now resting on the holdout's own evidence rather than the in-sample test
  first cited for it (L904). The closure record in output_audit/owner_campaign_closures.json carries a
  `reconfirmed` entry with these words. No open ticket is campaign work on bollinger_lower: of 14
  non-terminal tickets, 2 name it, and both are programme-level (S6-B2178c, the re-raise question;
  S6-B3139bx, the chance test inside every read).

## J. PAIRS FAMILY (pairs_mean_reversion_long / pairs_mean_reversion_short - ADMITTED 2026-10-13)

### J.1 The campaign in one place (the tickets carry the figures)

- **Step 1, route A** - five configs over the Engle-Granger significance and the z-score window:
  S6-B3140 (5 of 5 landed and reported).
- **Step 2** - the production config (S6-B3140) and route-A config 2 (S6-B3154, chain b3154; its one
  holdout read failed pooled_sharpe at 5 of 6 gates). The step-2 spec sizing that launch needed by hand
  is now generated (S6-B3154a).
- **Step 3 BREADTH, items 1-9 on both Step-2 cubes** - S6-B3145: the in-sample grid and its
  multiplicity price (items 5-6), the ONE holdout read, DISCLOSED-RE-READ (item 7), the control
  comparison on pead_long_high_yoy_growth_only (item 8), the read's own chance price
  (scripts/breadth_holdout_null.py, 300 shuffles per subject), and the admission
  proposal (item 9).
- **Open on the family:** none. S6-B3140b was EXECUTED at B3139q-r69l - Table D now reads the
  free-levels factorial, and output_audit/b3140_pairs_step1_table_d.md is re-rendered. S6-B3155 (the
  pairs signal mixes two OHLCV caches; the admitted cell holds no CVNA fire) was DROPPED by the
  owner 2026-10-13 (*"B3145a B3155 B3145b drop these as the strategies have already been admitted"*);
  its final-bar half is not pairs-only and is carried as S6-B3155a
  (output_audit/b3155a_final_bar_cache_probe.json), EXECUTED at B3139q-r69n on the owner's
  ruling 2026-10-14 (*"S6-B3155a b"*): 493 engine-cache final bars confirmed wrong against
  Yahoo (479 partial sessions, 14 stale volumes) and rewritten from the prefetch for runs launched after the repair; the pairs admitted
  line has 0 graded exits on that bar (output_audit/b3155a_final_bar_exposure.json).

### J.2 Step 4 - ADMITTED by owner ruling (S6-B3145, 2026-10-13)

- **Owner, verbatim:** *"Recommended: A Approved. Fable mode. Add to phase 1B strategy roster"* - option A of the item-9 proposal.
- **The line:** production config (PAIRS_EG_SIGNIFICANCE 0.05, PAIRS_Z_WINDOW 60) + breadth
  `cot_copper_commercials_net_pct >= -0.14 at multi_tier_partial`, the section 6.3 pick (the highest holdout Sharpe of the all-six qualifiers on both
  subjects). NET basis: holdout Sharpe 4.024, ci_lo 1.878, psr 1, PF
  5.194, sortino 12.541, n 39 of 1890 full period; in-sample Sharpe
  -0.22. Rendered in PHASE_1B_ROSTER.md from the read artifact; deployable total 33
  distinct.
- **Labels:** GRID-SELECTED-OWNER-RULED, DISCLOSED-RE-READ, IS-HOLDOUT-INVERSION, CONTROL-THIN (the
  control holds 5 holdout trades under the filter, so attribution to the pairs signal is
  unmeasured), ONE-EPISODE-HOLDOUT.
- **ONE-EPISODE-HOLDOUT, measured after the ruling and before the row landed:** all 39 holdout trades
  entered 2025-05-05..2025-05-08 - 4 entry days, 39 tickers - one
  episode at the start of the holdout. Option B (route-A config 2 + atr_pct >= 4.365 at
  ma_exit_ema9) has 166 holdout trades over 101 entry days across
  13 months; a swap was put to the owner (S6-B3145a), who DROPPED it 2026-10-13 (the words
  under J.1): option A stands.
- **Point in time:** both Step-2 cubes ran on code containing the COT release-date fix
  265c12ccb (S6-B3139as); 0 of 39 holdout entries fall in a
  deliberately wide 2025 shutdown-backlog window.
- **Mirror:** `pairs_mean_reversion_short` REGISTERED and counted; the copper COT filter is not
  mechanically mirrored. It is a roster member and stays closed at launch: the owner DROPPED the
  S6-B2420 Step-2 override extension 2026-10-13 (S6-B3145b, the words under J.1). Its own R5 holdout (net, best exit by in-sample
  gates) is Sharpe -0.184, lower bound -0.375, 1,378 trades, 2 of 6 gates - DROP; the
  default-add directive keeps it as a stated override (S6-B3168).
- **Table A charter:** archived to `archive/2026-10-13-pairs-admission-table-a/` when the row left
  the TIGHTEN lane on admission (S6-B3167; the B3116 precedent for three_white_soldiers).
- **Evidence:** output_audit/b3145_pairs_admission_checks.json, output_audit/b3145_pairs_prod_holdout_null.json,
  output_audit/b3145_pairs_breadth_step3_read_checks.json. Admission is not deployment.

## K. VOLUME_PROFILE FAMILY (naked_poc_retest_long - CLOSED BY THE OWNER)

### K.1 Pick and baseline (B3139q-r69q, owner word 2026-10-14: "Lets start with naked poc retest long")

- **Why this strategy:** the only pure-TIGHTEN-lane strategy already at 5 of 6 admission gates at the
  production config. Baseline from the roster artifact (output_audit/b1453_phase_1b_roster.json, R5 row,
  holdout leg, net basis): holdout Sharpe 0.555 (gap 0.445 to the 1.0 gate), PF 2.209, sortino 1.907,
  psr 1.0, holdout n 413, full-period n 1788; in-sample Sharpe 0.524 - sign-agreeing, no IS/holdout
  inversion. Best exit (in-sample selection): breakeven_plus_trail.
- **Duplicate check:** max Jaccard of fire sets vs the admitted lines 0.4955 (vs
  institutional_multi_quarter_persistence_long), below the 0.70 de-dup bar - measured at S6-B3116b
  (output_audit/b3116_tighten_lane_rank.json).
- **Gate body (screener.py, verbatim in Table A):** naked_poc_count > 0 AND
  naked_poc_nearest_distance_pct < 0.02 AND price_above_ema_200.

### K.2 Campaign state (W-T, runbook section 3.2)

- **T0 CONTEXT:** done - status row quoted in S6-B3171; prior tickets were a ranking read (S6-B3116b)
  and a process close (S6-B3142), no prior grid, so the campaign starts at Step 0 artifacts intact.
- **T1 SURVIVAL:** identity - changed_since_r5 False; surviving fires 1788 of 1788.
- **T2 TABLE A:** regenerated this batch (strategy_optimisation/tighten/naked_poc_retest_long.md).
  Depth free band, measured on the surviving fires: naked_poc_nearest_distance_pct tighter ceilings
  0.0028 / 0.0059 / 0.0096 / 0.0141 retaining 20/40/60/80 pct of fires; naked_poc_count floor at 6
  retains 1788 of 1788 (the count knob has NO offline bite on these fires - stated to the owner at T3).
  Producer knobs P2.1-P2.3 (period_lookback, n_periods, n_bins) and the P1.1 ema-span SWAP are
  RESIM-side, DEFINED-NO-ACTUATOR - they need the SPECS entry and env actuators before any engine leg.
  Every B-row census key is NEW-GATE (standing owner rule 2026-08-10): none runs without the T3 word.
- **T3 OWNER BAND REVIEW: words received 2026-10-14 - see K.3.** The SPECS_PHASE0 entry is written
  (F1, the bollinger B3118 precedent).

### K.3 T3 band words received (2026-10-14, recorded at B3139q-r69r)

- **Owner, verbatim:** "P2.2 need lower bands than 126. Quarterly, monthly and weekly" /
  "P2.3 add 20" / "P3 add looser bands".
- **Recorded as:** period_lookback band [5, 21, 63, 126, 252] (weekly 5 / monthly 21 / quarterly 63
  trading days - the words landed on the row holding 126, which Table A numbers P2.1; the owner
  wrote P2.2); n_bins band [20, 30, 40, 50]; distance ceiling gains RESIM looser levels, values
  0.03 / 0.04 / 0.05 PROPOSED at 1.5x/2x/2.5x production (criterion stated), pending the owner's
  own numbers. Open reading question (flagged, non-blocking): if the three words meant CHUNK
  duration, the cut is n_periods 4/12/50 at lookback 252.
- **Measured pairing constraint** (volume_profile.py:166-173 - a chunk under 5 bars is skipped;
  pinned by test_b3171): lookback 5 yields zero POCs at every banded n_periods; lookback 21 yields
  POCs only at n_periods 4.
- **Actuation (B2866):** NAKED_POC_LOOKBACK, NAKED_POC_N_PERIODS, NAKED_POC_N_BINS,
  NAKED_POC_MAX_DISTANCE_PCT - env-backed in backtest/config.py, consumed at the screener
  naked-POC block and gate; defaults are production, behaviour identical with no env set
  (pinned both ways by test_b3171).
- **SPECS_PHASE0 entry written (F1);** the engine resim levels are held ADAPTER-PENDING in the
  entry (validate_spec B2883 refuses resim levels without a complete battery adapter) and land
  with S6-B3171a before any engine leg.
- **NEXT:** the offline Step-1 grid (F3) on the free band - 4 tighter distance ceilings + count
  floors 1/2 (no-bite verified at grid time) x 24 exits, in-sample only, permutation null,
  next_pivot_target barred. Engine legs wait on the adapter and the owner's budget word.

### K.4 Chunks re-read + offline Step-1 grid (2026-10-14, B3139q-r69s)

- **Owner, verbatim:** "Chunks" / "Then offline step 1 grid". The T3 quarterly/monthly/weekly words
  are chunk durations: n_periods band [4, 6, 8, 12, 50] (chunks of 63/21/5 trading days over the
  252-bar window; 4 was already banded); the lookback row returns to its prior bracket [126, 252].
  Pairing (compute_period_pocs' own guard; pinned test_b3171): n_periods 50 pairs only with
  lookback 252. Engine side stays ADAPTER-PENDING (S6-B3171a).
- **Step-1 grid (F3):** output_audit/b3171_naked_poc_step1_is_surface.json + Table D (offline form)
  beside it. Reproduction 1.0000, coverage 1.0000, 15 of 15 cells, 390 trials, in-sample window
  2022-05-05..2025-05-05, holdout not read.
- **Result - the depth surface is FLAT.** Best cell [count ge 1, distance le 0.0028]: IS Sharpe
  0.620 over 281 IS trades (breakeven_plus_trail) vs production 0.558 over 1,375. Count floors'
  no-bite verified at grid time (ranked rows identical in triplets). The 100-perm permutation null
  (synthetic, prices the search) puts best-of-grid q95 at 0.917 - observed 0.620, p 0.6733.
- **Recommendation delivered in-turn:** do not spend the Step-2 holdout read on the depth cell;
  the fork (breadth leg / spend the read / engine legs) is the owner's word.

### K.5 Breadth leg items 1-2: companion screen + clusters (2026-10-14, B3139q-r69t)

- **Owner, verbatim:** "Proceed with A" - the runbook 3.6 breadth leg.
- **Screen (item 1):** institutional_companion_screen.py --family naked_poc, IS window only,
  defaults min-side 100 / min-n 500. 1,375 unique IS entries x 522 signals per exit; BH-FDR
  q=0.05 per run. Survivors 24 (time_stop_10d) / 67 (breakeven_plus_trail); 22 in both, 22 of 22
  sign-consistent. Artifacts: output_audit/b3171_npoc_companions_{ts10,bept,consistent}.json
  (+ ranked .md beside each run). Effects GROSS of trading cost; a SCREEN, never a gate.
- **Clusters (item 2, one rep per producer family, criterion = highest joint |effect|, #165):**

  | cluster | rep (proposed op) | ts10 / bept effect | members folded |
  |---|---|---|---|
  | vol regime | vix_term_backwardation eq_true | +2.77 / +7.56 | vix_term_contango, vix_vix3m_ratio |
  | po3 | po3_accum_range_pct ge | +2.43 / +7.63 | po3_accumulation_active (eq_false) |
  | ticker volatility | xs_beta ge | +2.44 / +6.18 | atr_pct, bb_10_20_bandwidth, bb_10_20_squeeze, xs_beta_decile, xs_max_anomaly, xs_avoid_high_max |
  | cot | cot_rut_commercials_net_pct le | -2.10 / -6.84 | cot_copper_commercials_net_pct, _pctile_3y (OPPOSITE sign: copper keeps HIGH) |
  | momentum | xs_momentum_decile ge | +2.68 / +5.52 | xs_momentum_top_decile, xs_momentum_top_quintile |
  | avwap | pct_from_avwap_20low ge | +1.70 / +6.20 | (none; FLAGGED adjacent to the depth distance axis) |
  | sector | sector_strongest_rs le | -0.98 / -3.60 | (none) |
  | pivots | near_r1_wide eq_false | -1.36 / -2.94 | (none) |
  | pairs | pair_zscore_signed ge | +0.94 / +3.03 | (none) |

- **Registration waits on the owner's word** (every B-row is NEW-GATE; S6-B3117 precedent:
  SPECS rows land after the T3 ruling, bands = QUANTS on the subject's own fires at grid time).

### K.6 B-row registration (2026-10-14, B3139q-r69u)

- **Owner, verbatim:** "Approve all recs" = register B1-B6, strike B7-B9; the P6 looser
  distance levels 0.03/0.04/0.05 stand APPROVED (RESIM, adapter-pending S6-B3171a).
- **Registered (SPECS_PHASE0, validate_spec CLEAN):** B1 vix_term_backwardation eq_true,
  B2 po3_accum_range_pct ge, B3 xs_beta ge, B4 cot_rut_commercials_net_pct le,
  B5 xs_momentum_decile ge, B6 pct_from_avwap_20low ge (coverage caveat 91.8pct < 0.98,
  expected COVERAGE-REFUSED at grid time). Struck: sector_strongest_rs, near_r1_wide,
  pair_zscore_signed. Bands = QUANTS on the subject's own IS fires at grid time.
- **Pins:** test_b3171 SPECS pin extended (B-rows, struck-absent, caveat, resim-mutation RED).
- **Next:** breadth Step-1 grid (IS-only, net basis, leg long, 100-perm null); the Step-2
  holdout read waits on the owner's own word.

### K.7 Breadth Step-1 grid + permutation price (2026-10-14, B3139q-r69v)

- **Run:** breadth_step1_grid.py, 5 of 6 registered axes (B6 COVERAGE-REFUSED at 0.919 vs the
  0.98 floor, recorded), IS only, NET basis, leg long, 442 trials / 442 graded, reproduction OK
  (base ts10 net IS 0.325 over 1,375). Artifact output_audit/b3171_npoc_breadth_step1.json;
  band ruling verbatim on its face; status stamp d576e819d.
- **Price:** observed best 2.431 vs 100-perm null q95 1.0225, p 0.0099 (SYNTHETIC; prices the
  search). The depth leg priced at p 0.6733 - breadth carries the information, depth does not.
- **Ranked head:** vix_term_backwardation require_true @ time_stop_10d IS 2.431 ci_lo 1.578
  n 146/173; cot_rut_commercials_net_pct le -0.0812 @ ts10 1.682 n 313/444; xs_beta ge 1.2485
  1.332; po3_accum_range_pct ge 0.1011 1.293; xs_momentum_decile ge 9 1.116.
- **Next gate (owner's word):** the ONE Step-2 holdout read of the registered cells
  (breadth_step2_read.py --ruling; holdout null runs inside it; DISCLOSED-RE-READ rides).

### K.8 Step-2 holdout read (2026-10-15Z, B3139q-r69w)

- **Owner, verbatim:** "Read". One read of the 17 registered cells x 24 exits (442 cells, 425
  gradable non-npt), NET basis, DISCLOSED-RE-READ provenance recorded.
  Artifact output_audit/b3171_npoc_breadth_step2_read.json.
- **Result - READ LEG NEGATIVE:** 0 of 425 clear all six gates. IS rank-1
  (vix_term_backwardation @ ts10, IS 2.431) -> holdout 0.261 ci_lo -1.634 n 27 (IS/HO
  inversion). Closest: same axis @ class_time_stop, holdout 1.283 pf 3.294 n 27/173, fails
  psr only (INCOMPUTABLE at n 27); not rescuable, the read is spent.
- **Chance price (internal 300-shuffle holdout null, SYNTHETIC):** null mean 0.30 qualifiers
  (p95 2.0) vs 0 observed; family-best ci_lo 0.341 at p 0.236 - chance-shaped.
- **Standing after the read:** depth leg FLAT (p 0.6733), breadth read NEGATIVE; the
  engine-side axes were never run (no failure verdict, #299) and stay adapter-pending
  (S6-B3171a). The campaign-disposition fork is the owner's word.

### K.9 Engine leg ruled + slate costed (2026-10-15, B3139q-r69x)

- **Owner, verbatim:** "Engine" + "How many configs will be run? Whats the ETA?"
- **Slate arithmetic (derived from the registered bands, pairing guard applied):**
  single-axis = 11 configs, 40.3-46.2 h serial (~2 days) at 3.66-4.2 h/config (charter
  cost line / B2107 measured rate), each under the 5 h Step-1 cap; full factorial = 143
  configs, 523-601 h (~22-25 days), not recommended. Local serial chain; no cloud spend.
- **Critical path:** S6-B3171a adapter (DEFERRED -> OPEN, trigger fired) lands first;
  launch then waits on the owner's slate word ("11" / name knobs / "all 143").

### K.10 Engine adapter complete (2026-10-15, B3139q-r69y..r70b, S6-B3171a)

- **Four pieces, four gated batches:** grade_npoc_config.py (r69y, commit 3a30a2c36),
  spot_check_npoc.py (r69z, 3659e8033 - the B2870 drift gate caught the undeclared consumer
  and was fed same batch), grade_free_levels_npoc.py (r70a, 153b3b45d - the leg-population
  freeze earned its fifth member; compliance note vs #196/L801 in the queue), SPECS promotion
  (r70b: PHASE0 -> SPECS moved-never-copied, complete tools block, resim bands LIVE,
  validate_spec CLEAN + family_refusal green executed).
- **Each leg mutation-proven in its own batch** (ENV_OF drift / wrong-window leg A /
  fail-open landed bound / stripped tools block - every proof RED then restored
  byte-identical).
- **Launch state:** waits on the owner's slate word only ("11" / name knobs / "all 143");
  prelaunch gate + detached chain + per-landing battery are the launch turn's checklist.

### K.11 Slate approved - 11-config Step-1 chain (2026-10-15, B3139q-r70c)

- **Owner, verbatim:** "11 approved". make_spec.py generated 11 Step-1 specs
  (launch_refusals clean on each; fires_at_production 164 per config from the status
  artifact): P2 lookback 126; P3 n_periods 4/8/12/50; P4 n_bins 20/30/50; P6 ceiling
  0.03/0.04/0.05. Window/universe injected by phase_table at launch (B2713).
- **Launch:** detached hidden chain (launch_detached --chain, the r68m launcher),
  commit-then-launch so the last full pyramid precedes the wave; hourly monitor cron armed
  in the launch turn; battery + landing report per config automatic (B2520).
- **ETA:** 40.3-46.2 h serial (charter cost line / B2107 measured rate).

### K.12 Configs 1-7 run record (2026-10-15..16, B3139q-r70e..r70t; S6-B3171, S6-B3171b)

- **Ran: 7 of the 11 approved configs, all COMPLETE** (serial_chain.log `finished` lines):
  config 1 P2 lookback 126 (2026-10-15 19:23:27Z); configs 2-5 P3 n_periods 4 / 8 / 12 / 50
  (22:45:39Z; 2026-10-16 02:27:09Z, 05:47:27Z, 08:41:42Z); configs 6-7 P4 n_bins 20 / 30
  (11:20:21Z, 15:19:38Z; config 7 landing commit 9ec36536e).
- **Dropped by the owner** (2026-10-16, verbatim "Finish config 7, then stop"): configs 8-11 -
  P4 n_bins 50 and P6 distance ceilings 0.03 / 0.04 / 0.05 - NOT RUN. Those levels are
  untested by the owner's word, not by a result.
- **Configs 1-2 landed ungradeable** (battery exit 2; landing commits 00034d5cf, 6c128e1c4):
  each arm's env recorded 1 of the family's 4 graded knobs and the battery fails closed on a
  missing one. The engine ran production values for the unrecorded knobs (the env actuators
  default to production), so both cubes are valid; both were hand-graded on both legs with
  the disclosure recorded on each artifact (S6-B3171b part b, r70i and r70k).
- **Specs 3-11 regenerated** with companion knobs pinned at production (e077a2510); configs
  3-7 then graded unaided, battery exit 0 on 5 of 5. The class fix - make_spec pins every
  battery knob the spec does not sweep, and the launch gate refuses a spec missing one
  (S6-B3171b part a) - lands in the same post-chain batch as this entry.

### K.13 P1 actuated + EMA-span chain (2026-10-16..17, B3139q-r70u..r71c; S6-B3175)

- **Owner, verbatim:** "P1 - need configs to include ema bands" and "run spans 9, 20, 50,
  100, 150" (span 21 dropped as a near-duplicate of 20).
- **P1 actuated** in 09b87b2a2: the gate reads `price_above_ema_{STRAT_EMA_SPAN}` (default
  200, so production fires are unchanged); SPECS P1 band 9/20/50/100/150/200; STRAT_EMA_SPAN
  is the fifth knob of the grade and spot-check legs. **K.2's line calling the P1.1 ema-span
  swap DEFINED-NO-ACTUATOR is SUPERSEDED by this entry, not edited** (this log is append-only).
- **Configs 1-7 keep their grades**, but their manifests record no STRAT_EMA_SPAN, so a
  battery re-run of any of them now refuses (fail closed).
- **Chain** stockpicks_chain_b3175_1792170779, launched 2026-10-16 17:13Z, one config per span
  with P2/P3/P4/P6 pinned at 252/6/40/0.02. State when this entry was written
  (2026-10-17 03:00Z): span 9 COMPLETE 2026-10-16 20:29:46Z and span 20 COMPLETE
  2026-10-17 00:20:28Z, battery exit 0 on both; span 50 running (day 191 of 250); spans 100
  and 150 queued. Step 1 totals 12 engine configs (7 + 5); the ranking against configs 1-7
  is reported at CHAIN DONE and recorded in the next entry.

### K.14 EMA-span chain complete; Step-1 ranking of all 12 configs (2026-10-17, B3139q-r71i; S6-B3175, S6-B3183)

- **Chain** stockpicks_chain_b3175_1792170779 finished: 5 of 5 spans COMPLETE, battery exit 0 on
  5 of 5. Landing records (output_audit/postconfig_landings.jsonl, local times converted to UTC):
  span 50 03:51:52Z, span 100 06:31:22Z, span 150 09:08:19Z on 2026-10-17 (spans 9 and 20 in K.13).
  Engine hours per run_heartbeat.json: span 9 3.25, 20 3.82, 50 3.50, 100 2.63, 150 2.59.
- **Ranking**, each row read from its own config's grid file (output_audit/output_npoc_s1_*_grid_auto.json),
  best exit by is_ci_lo, the in-sample lower confidence bound and the ranking key. Step 1 ranks;
  it admits nothing (owner ruling B1608). breakeven_plus_trail is the best exit in 12 of 12 configs,
  24 exits graded in each.

| rank | config (one knob moved; the rest at production 200 / 252 / 6 / 40 / 0.02) | trades | is_sharpe | is_ci_lo |
|---|---|---|---|---|
| 1 | P2 lookback 126 | 559 | 0.523 | 0.262 |
| 2 | P1 EMA span 20 | 659 | 0.509 | 0.257 |
| 3 | P3 n_periods 8 | 537 | 0.521 | 0.257 |
| 4 | P3 n_periods 50 | 600 | 0.499 | 0.248 |
| 5 | P1 EMA span 50 | 543 | 0.514 | 0.241 |
| 6 | P4 n_bins 20 | 527 | 0.503 | 0.236 |
| 7 | P3 n_periods 12 | 576 | 0.485 | 0.228 |
| 8 | P3 n_periods 4 | 492 | 0.499 | 0.224 |
| 9 | P1 EMA span 100 | 523 | 0.495 | 0.223 |
| 10 | P4 n_bins 30 | 516 | 0.487 | 0.215 |
| 11 | P1 EMA span 9 | 765 | 0.450 | 0.211 |
| 12 | P1 EMA span 150 | 510 | 0.428 | 0.153 |

- **No all-production config ran in this Step-1 window**, so no row's margin over production is
  measured here; each row is one knob moved with the other four at production.
- **Interaction check (runbook 4.4 rule 4, S6-B3183):** the predicted joint point, from each knob's
  best is_ci_lo level among the levels that ran, is P1 EMA 20 + P2 lookback 126 + P3 n_periods 8 +
  P4 n_bins 20 + P6 0.02 (P6 at production: its levels were dropped by the owner 2026-10-16). It
  differs from every config run, so it is ONE extra engine config; put to the owner, NOT launched.

### K.15 Campaign closed by the owner (2026-10-18, B3139q-r72c; S6-B3202)

- **Owner, verbatim (2026-10-18):** "Given low sharpe i do not think there is a likelyhood that
  this strategy will pass. Lets mark this strategy as done and move to next."
- **Disposition, every leg named (#298/L785):** DEPTH offline grid FLAT (best 0.620 vs 100-perm
  null q95 0.917, p 0.6733; K.4); DEPTH engine leg NEGATIVE - 12 Step-1 configs, best is_ci_lo
  0.262 at is_sharpe 0.523, 12 of 12 below production's own IS Sharpe 0.558 over 1,375 (K.14);
  engine configs 8-11 of the approved 11 (P4 n_bins 50; P6 0.03/0.04/0.05) NOT RUN by the
  owner's 2026-10-16 word - untested by word, not by result. BREADTH Step-1 significant (2.431,
  p 0.0099; K.7), but the one Step-2 holdout read is SPENT and NEGATIVE - 0 of 425 cells clear
  the six gates, IS rank-1 inverted (2.431 -> holdout 0.261 ci_lo -1.634), family-best
  chance-shaped p 0.236 (K.8). The S6-B3183 interaction-check config is DROPPED unrun on the
  same ruling.
- **Records:** output_audit/owner_campaign_closures.json gains the naked_poc_retest_long row
  (reader: build_strategy_status::load_owner_closures -> DONE-OWNER-CLOSED, a NEVER_REOPEN
  lane); status view rebuilt in the same batch. The family's holdout read stays spent.
- **Programme note:** the close triggered the owner-directed RCA on the tightening workflow -
  output_audit/b3203_tightening_workflow_rca.md (S6-B3203); decision tickets S6-B3204..S6-B3207.

## L. MEAN-REVERSION FAMILY (cmf_flip - CLOSED, NO READ)

### L.1 Opened (B3139q-r86; owner word 2026-10-21, verbatim "Approve all recs execute", approving S6-B3232 (a); S6-B3246)

- **Why this strategy:** rank 1 of the long-campaign shortlist as built at B3139q-r85
  (output_audit/b3232_long_campaign_shortlist.json at c52cbf68b - an opened campaign leaves
  the open population, so later builds omit it), in the cheapest lane, TIGHTEN. The order is a
  SELECTION on in-sample evidence, never a holdout prediction: long side 128.8 projected Step-1
  fires, in-sample best exit breakeven_plus_trail, in-sample Sharpe 0.569, 4 in-sample gates
  cleared. The holdout is read only on the owner's own word (runbook 0.6).
- **Gate (screener.py strat_cmf_flip):** long cmf_cross_up AND rsi_14 < 50 AND
  po3_accum_range_pct >= 0.0458; short cmf_cross_dn AND rsi_14 > 50 AND the same po3 floor AND the
  borrow gate. A dual strategy: 1753 long and 1241 short R5 fires.

### L.2 Campaign state (W-T, runbook 3.2)

- **T0:** status row quoted in S6-B3246; the fire logic changed since R5 (the B1422 po3 floor).
- **T1:** survival 0.7515 (long 0.7992, short 0.6841) - every later grade reads the surviving fires.
- **T2:** strategy_optimisation/tighten/cmf_flip.md, re-rendered at the r93 build (S6-B3270:
  per-side bands - the r86 render offered mixed-population quantiles, the r92 audit's headline).
  Offline depth: po3 floor 0.0561 / 0.0693 / 0.0867 / 0.1203 (keeps 80 / 60 / 40 / 20 pct of all
  2,250 survivors - a both-sides leg), rsi_14 long ceiling 35.49 / 40.16 / 43.52 / 46.57 (keeps
  20 / 40 / 60 / 80 pct of the 1,401 long survivors), rsi_14 short floor 53.11 / 55.866 / 59.542
  / 64.152 (keeps 80 / 60 / 40 / 20 pct of the 849 short survivors). The producer bands (cmf
  window and cross level, rsi span) need the engine and have no knob. 655 B-row candidates, every
  one NEW-GATE.
- **T3:** awaits the owner's band words; the SPECS_PHASE0 entry is written from the approved band.
- **T3 RULED (B3139q-r105):** owner word 2026-10-22, verbatim "Approve all recs" / "Implement now", on the r104 close's decision 3 ("Band reviews: cmf_flip (S6-B3246), williams_r_oversold (S6-B3247), squeeze_breakout (S6-B3248, including the new prior-squeeze row)") where the recommendation was "Approve as rendered". The approved band is the r93 render of strategy_optimisation/tighten/cmf_flip.md as it stood at HEAD ad6fa4c94: P3 po3 floor 0.0561 / 0.0693 / 0.0867 / 0.1203 (both sides), P4 rsi_14 long ceiling 35.49 / 40.16 / 43.52 / 46.57, P5 rsi_14 short floor 53.11 / 55.866 / 59.542 / 64.152; the producer bands (P2.1 cmf window, P2.2 cross level, P4.1/P5.1 rsi span) stay DEFINED-NO-ACTUATOR; the 655 B-row candidates are NOT in the approved band (every one is NEW-GATE, which takes its own per-strategy approval, runbook 0.6). **What waits:** F1 (the SPECS_PHASE0 entry) edits scripts/producer_variant_table.py, which is inside the running LEVER4 chain's leg-code closure (launch_sweep.leg_code_closure, 71 files at HEAD), and require_band_ruling refuses the grid for a strategy with no entry (B2855) - so F1 and the T4 per-side sweeps (long: rsi_14 lt + po3 ge; short: rsi_14 gt + po3 ge; offline_level_sweep.py --direction --survival, S6-B3290) run at CHAIN DONE under S6-B3289. No grid has run; the holdout is untouched.
- **F1 REGISTERED (B3139q-r106):** SPECS_PHASE0['cmf_flip'] in scripts/producer_variant_table.py, written from the approved band - P6 po3 floor (4 free levels, both legs), P7 rsi_14 ceiling (LONG, 4 free levels), P8 rsi_14 floor (SHORT, 4 free levels); P1-P5, P9 DEFINED-NO-ACTUATOR, P10 owner-gated; validate_spec clean; baseline measured from the R5 trade log (see the entry). The CHAIN DONE hold on F1 is lifted (the LEVER4 chain landed 12:09Z 2026-10-23).
- **T4 PER-SIDE SWEEPS (B3139q-r107):** LONG - cmf_flip long: production reproduces 1.0000 of its fires (coverage 1.0000, 1753 landed fires, 0 unmatched join rows; the survival filter dropped 352 leaving 1401); 25 of 25 cells graded over 650 trials; best cell rsi_14 lt 50.0, po3_accum_range_pct ge 0.1203 at regime_flip with IS sharpe 1.195 on 290 IS trades; production ranks 23 of 25; the 100-permutation null prices the best cell at p 0.3366 (null 95th percentile 1.807); holdout NOT read; status stamp 4a0836878. SHORT - cmf_flip short: production reproduces 1.0000 of its fires (coverage 1.0000, 1241 landed fires, 0 unmatched join rows; the survival filter dropped 392 leaving 849); 24 of 25 cells graded over 650 trials; best cell rsi_14 gt 59.542, po3_accum_range_pct ge 0.1203 at ma_exit_ema9 with IS sharpe 0.716 on 39 IS trades; production ranks 17 of 24; the 100-permutation null prices the best cell at p 0.3663 (null 95th percentile 1.604); holdout NOT read; status stamp 4a0836878. Artifacts output_audit/b3289_cmf_flip_long_step1_is_surface.json and output_audit/b3289_cmf_flip_short_step1_is_surface.json (Table D renders beside them). The one-shot holdout read of a preregistration candidate is the owner's decision (S6-B3246).

### L.3 Closed (B3139q-r109; owner word 2026-10-24, verbatim "approve all recommendations", on the r107 close's recommendation for S6-B3246: spend no read)

- **T5 (breadth):** not run - the depth sweeps found nothing worth a read; waived with that reason.
- **T6 NOT SPENT:** neither leg's best cell beats the search's own permutation null (long p 0.3366,
  short p 0.3663; production ranks 23 of 25 and 17 of 24 in its own surface, b3289_cmf_flip_long /
  _short step1 artifacts). No holdout read; the pre-registration is unspent.
- **T7:** no proposal. **T8:** at the r109 build the status view reads STALLED-CAMPAIGN and the
  long-campaign shortlist ranks cmf_flip first again; S6-B3303 asks the owner for a terminal lane
  for a campaign closed without a read. The mirror rule (m) is unaffected: nothing was admitted.

### L.4 The lane (B3139q-r115; owner word 2026-10-26, verbatim "Approve all recs fable mode", on the r113 close's recommendation (a) for S6-B3303)

- **CLOSED-NO-READ:** scripts/build_strategy_status.py reads this part's T6 NOT SPENT entry
  (load_no_read_closures) and the view gives cmf_flip the terminal status CLOSED-NO-READ, ranked
  below DONE-OWNER-CLOSED and outside every work lane; the long shortlist leaves it out. Its
  Table A file stays in strategy_optimisation/tighten/ as a departed record, as an outright
  closure's does. Reopening is the owner's word.

## M. MOMENTUM FAMILY (williams_r_oversold - CLOSED BY THE OWNER)

### M.1 Opened (B3139q-r86; owner word 2026-10-21, verbatim "Approve all recs execute", approving S6-B3232 (a); S6-B3247)

- **Why this strategy:** rank 2 of the r85 shortlist, TIGHTEN lane, EXPLORATORY-tagged. In-sample
  only: long side 122.0 projected Step-1 fires, best exit breakeven_plus_trail, in-sample Sharpe
  0.281, 3 in-sample gates cleared.
- **Gate (screener.py strat_williams_r_oversold):** long (williams_r_oversold OR rsi_2 < 5) AND
  price_above_ema_200 AND cmf_positive; short (williams_r > -20 OR rsi_2 > 95) AND below_ema_200
  AND cmf_negative AND the borrow gate. 1327 long and 1208 short R5 fires.

### M.2 Campaign state (W-T, runbook 3.2)

- **T0:** status row quoted in S6-B3247; the fire logic is unchanged since R5 (S6-B3235's measure).
- **T1:** identity - survival 1.0 on both sides.
- **T2:** strategy_optimisation/tighten/williams_r_oversold.md, re-rendered at the r93 build
  (S6-B3270: per-side bands). Offline depth: the oversold threshold -85 / -90 on the persisted
  williams_r, the rsi_2 escape hatch long
  < 3 and short > 97 (list bands since S6-B3228), cmf_positive > 0.02 / 0.05 and cmf_negative <
  -0.02 / -0.05; the short williams_r `> -20` leg measured NOT an AND-leg of either side
  (production satisfaction long 0 pct, short 85 pct - an OR-arm member; the r86 render's floors
  -19.89 / -13.08 were mixed-population levels, and its band now waits on the arm structure at
  the T3 review, S6-B3270). **No engine axis moves this gate
  today:** its trend legs read the literal 200 keys, so the STRAT_EMA_SPAN rows read
  DEFINED-NO-ACTUATOR since S6-B3253 (they had claimed 8 engine runs). 651 B-row candidates,
  every one NEW-GATE.
- **T3:** awaits the owner's band words.
- **T3 RULED (B3139q-r105):** owner word 2026-10-22, verbatim "Approve all recs" / "Implement now", on the r104 close's decision 3 ("Band reviews: cmf_flip (S6-B3246), williams_r_oversold (S6-B3247), squeeze_breakout (S6-B3248, including the new prior-squeeze row)") where the recommendation was "Approve as rendered". The approved band is the r93 render of strategy_optimisation/tighten/williams_r_oversold.md at HEAD ad6fa4c94: P6.2 williams_r oversold -85 / -90 (long; strict lt on the persisted williams_r), P9 the rsi_2 hatch long < 3 / 5 and short > 95 / 97, P3.1 cmf_positive > 0.02 / 0.05 (long), P2.1 cmf_negative < -0.02 / -0.05 (short). The short williams_r > -20 arm carries NO band - it is an OR-arm member, not an AND-leg (S6-B3270's measure), and the render offered none; the P1/P4 ema span rows stay DEFINED-NO-ACTUATOR; the 651 B-rows are NEW-GATE and outside this approval. The OR arm is what the T4 sweep must reproduce: offline_level_sweep.py's @group axes (S6-B3290) OR williams_r:lt with rsi_2:lt on the long leg (production -80 / 5) and AND the cmf axis. **What waits:** F1 and the T4 per-side sweeps at CHAIN DONE (S6-B3289), for the same closure reason as L.
- **F1 REGISTERED (B3139q-r106):** SPECS_PHASE0['williams_r_oversold'] - P7 williams_r threshold (LONG OR-arm, 2 free levels), P9 rsi_2 hatch long (1), P3 cmf_positive (2), P2 cmf_negative (SHORT, 2), P10 rsi_2 hatch short (1), P8 williams_r > -20 held with no band; P1/P4/P5/P6 DEFINED-NO-ACTUATOR, P11 owner-gated; validate_spec clean; the OR arms are written as the @group axes the sweep takes.
- **T4 PER-SIDE SWEEPS (B3139q-r107):** LONG - williams_r_oversold long: production reproduces 1.0000 of its fires (coverage 1.0000, 1327 landed fires, 0 unmatched join rows; the survival filter dropped 0 leaving 1327); 18 of 18 cells graded over 468 trials; best cell williams_r lt -90.0, rsi_2 lt 3.0, cmf gt 0.05 at time_stop_10d with IS sharpe 0.592 on 267 IS trades; production ranks 14 of 18; the 100-permutation null prices the best cell at p 0.0396 (null 95th percentile 0.557); holdout NOT read; status stamp 4a0836878. SHORT - williams_r_oversold short: production reproduces 1.0000 of its fires (coverage 1.0000, 1208 landed fires, 0 unmatched join rows; the survival filter dropped 0 leaving 1208); 6 of 6 cells graded over 156 trials; best cell williams_r gt -20.0, rsi_2 gt 95.0, cmf lt 0.0 at breakeven_plus_trail with IS sharpe -0.198 on 911 IS trades; production ranks 1 of 6; the 100-permutation null prices the best cell at p 1.0 (null 95th percentile -0.16); holdout NOT read; status stamp 4a0836878. Artifacts output_audit/b3289_williams_r_oversold_long_step1_is_surface.json and output_audit/b3289_williams_r_oversold_short_step1_is_surface.json. Preregistration candidates: long williams_r lt -90.0 and rsi_2 lt 3.0 and cmf gt 0.05 at time_stop_10d; short NONE - the best cell (williams_r gt -20.0 and rsi_2 gt 95.0 and cmf lt 0.0 at breakeven_plus_trail) has IS sharpe -0.198, so no level in the band beats zero in-sample and there is nothing to read on the holdout. The holdout read is the owner's decision (S6-B3247).
- **T5 STEP-2 READ (B3139q-r114; the owner approved the read 2026-10-24, and S6-B3295 (a), ruled 2026-10-26 'Approve all recs', let it run):** the first attempt REFUSED before any holdout cell was read - production reproduced 0.2298 of the fires against the sweep's 1.0000, because offline_holdout_read rebuilt the axes without the S6-B3290 OR group and ANDed the williams_r and rsi_2 arms (S6-B3313, fixed and pinned). Re-run: verdict **FAIL** - the pre-registered cell williams_r lt -90.0, rsi_2 lt 3.0, cmf gt 0.05 at time_stop_10d: holdout Sharpe 0.639 on 125 trades (full 392), PF 1.402, sortino 0.869, PSR 0.9204; 3 of 6 live gates pass (failed: pooled_sharpe, sortino, psr). Reproduction 1.0, band coverage complete with the surface counted; peek bound 0 of 468 other lines clear all gates (diagnostic, never promotable). The short leg had nothing to read (S6-B3293). Artifact output_audit/b3299_williams_r_oversold_long_step2_holdout.json. **What waits:** the campaign's closure is the owner's word, as bollinger_lower's and naked_poc_retest_long's were (output_audit/owner_campaign_closures.json); S6-B3247.
- **BASIS (B3139q-r115):** GROSS - this read graded the cube's raw P&L (offline_level_sweep.load, a named raw scorer, L879), as did the T4 sweep that chose its candidate. The roster's net basis clips at +/-300 pct and subtracts 0.2 a trade, so the FAIL holds net unless a holdout trade in the cell moved more than 300 pct (not checked - the check re-reads the spent holdout). The depth instruments' basis is the owner's decision S6-B3314. RULED 2026-10-27, option (a) (B3139q-r125): the depth sweep now requires and records --basis and the read takes the sweep's recorded basis (absent = gross); this campaign's depth artifacts stay gross, and a unified Table D names each artifact's basis beside a depth surface.
- **T5 BREADTH SCREENS (B3139q-r118; runbook 3.6 items 1-2, per leg):** long ts10 922 IS entries, 402 signals, 10 FDR survivors; long bept 922 IS entries, 402 signals, 25 FDR survivors; short ts10 911 IS entries, 417 signals, 53 FDR survivors; short bept 911 IS entries, 417 signals, 20 FDR survivors. Consistent sets: long 5 keys in 1 cluster, short 9 in 6. Candidates for the second T3 - LONG: cot_dow_commercials_pctile_3y le q (keep LOW) (cot_positioning.py, 5 members, joint 2.776). SHORT: sector_weakest_rs ge q (keep HIGH) (cross_asset.py, 2 members, joint 3.109); vix_value le q (keep LOW) (technical.py, 2 members, joint 2.700); xs_max_anomaly le q (keep LOW) (cross_sectional.py, 1 member, joint 2.190); days_until_fomc ge q (keep HIGH) (macro_events.py, 1 member, joint 1.896); cot_gold_commercials_net_pct le q (keep LOW) (cot_positioning.py, 2 members, joint 1.525); po3_accum_range_pct le q (keep LOW) (ict_producers.py, 1 member, joint 1.367). **What waits:** the owner's words on the candidates, or the campaign's closure (S6-B3247).
- **T5 BREADTH GRID (B3139q-r127; owner word 2026-10-27, verbatim "Approve all recs fable mode", on 'all 7'):** B1-B7 registered from the per-leg screens, legs on every B-row and per-side param. Per-leg grids, net: LONG 104 trials, null p 0.0099, best cot_dow_commercials_pctile_3y le 0.0513 at reverse_signal IS 1.171 on 188 - 0.516 of its trades in 2024-01, 0.357 without it; SHORT 624 trials over 6 axes, null p 0.0099, best sector_weakest_rs ge -0.037 at breakeven_plus_trail IS 0.566 on 183, no month over 0.18. **Waits on:** the owner's word - a read of either leg, or close (S6-B3247).

### M.3 Campaign closed by the owner (2026-10-28, B3139q-r151; S6-B3247)

- **Owner, verbatim:** sent 2026-10-28T00:35:55Z, "Approve all recs / Fable mode / Proceed / Be
  extremely thorough and get context for each ticket", on the recommendation (d) close; the close
  was held over my misstated legs and released by the message sent 2026-10-28T11:01:42Z, "Approve
  your recommendations fable mode proceed", which waived in words the 11 engine-only producer
  levels (S6-B3349; output_audit/producer_level_waivers.json).
- **Disposition, every leg named (#298/L785, S6-B3353):** DEPTH - the long read FAIL, 3 of 6 live
  gates (holdout Sharpe 0.639 on 125; output_audit/b3299_williams_r_oversold_long_step2_holdout.json);
  the short leg had no candidate (best in-sample Sharpe -0.198 across 6 cells); the engine-only
  levels (seven EMA spans, RSI span 3 and 5, Williams period 10 and 20) waived. BREADTH - B1-B7
  graded per leg (B3139q-r127): long best in-sample 1.171 holding 0.516 of its trades in 2024-01,
  short best 0.566; both reads declined by the close. Nothing admitted.
- **Records:** output_audit/owner_campaign_closures.json gains the williams_r_oversold row with
  both legs (reader: build_strategy_status::load_owner_closures -> DONE-OWNER-CLOSED); the status
  view, the long shortlist and the TIGHTEN Table A lane rebuilt in the same batch; both per-leg
  Table D files re-rendered with the S6-B3372 renderer, which now credits the short depth sweep
  to P2 and P10. The slot passes to the next long candidate (S6-B3249).

## N. SQUEEZE FAMILY (squeeze_breakout - IN CAMPAIGN, PAUSED UNDER S6-B3409)

### N.1 Opened (B3139q-r86; owner word 2026-10-21, verbatim "Approve all recs execute", approving S6-B3232 (a); S6-B3248)

- **Why this strategy:** rank 3 of the r85 shortlist, NONE lane - a breadth candidate (runbook 3.6):
  104.9 projected Step-1 fires, in-sample best exit class_time_stop, in-sample Sharpe 1.031, 5
  in-sample gates cleared. A pure long, 1141 R5 fires.
- **Gate (screener.py strat_squeeze_breakout):** the one producer boolean squeeze_fire_up.
- **Producer, READ (technical.py compute_squeeze):** in_squeeze = BB(20, 2.0) inside KC(20, 2.0 x
  ATR20); the fire is NOT in_squeeze AND the close-minus-20-bar-midpoint momentum crossing above
  zero. **No prior squeeze is required**, so the fire is a momentum zero-cross outside a squeeze,
  not the squeeze RELEASE the strategy's bullets describe - S6-B3254 puts that to the owner.

### N.2 Campaign state (runbook 3.6, the breadth leg)

- **T0:** status row quoted in S6-B3248; unchanged since R5. **T1:** identity - survival 1.0.
- **T2:** a NONE row has no lane-charter file, so its Table A is rendered by build_table_a.py's
  single-strategy mode to output_audit/b3248_squeeze_breakout_table_a.md. Producer bands defined
  at r86 from the source read above: Keltner multiplier [1.5, 2.0, 2.5] - 2.5 is offline, 578 of
  1141 fires stay out of the squeeze; Bollinger std [1.5, 2.0, 2.5] - 1.5 is offline, 519 stay
  out; the momentum window and the Keltner period need the engine, and no knob exists. Factorial
  81 = 1 engine + 3 offline + 77 pending. 603 B-row candidates, every one NEW-GATE.
- **Breadth screen:** institutional_companion_screen.py selects fires by NAME PREFIX, which also
  takes squeeze_breakout_with_smart_money_long - it needs an exact-name filter first.
- **T3:** awaits the owner's band words (depth and breadth rows together, runbook 3.6 item 4).
- **T3 RULED, DEPTH ROWS (B3139q-r105):** owner word 2026-10-22, verbatim "Approve all recs" / "Implement now", on the r104 close's decision 3 ("Band reviews: cmf_flip (S6-B3246), williams_r_oversold (S6-B3247), squeeze_breakout (S6-B3248, including the new prior-squeeze row)") where the recommendation was "Approve as rendered". The approved depth band is the r86 set in output_audit/b3248_squeeze_breakout_table_a.md: P1 Keltner multiplier 1.5 / 2.0 / 2.5 (2.5 offline), P2 Bollinger std 1.5 / 2.0 / 2.5 (1.5 offline), P3 momentum window and P4 Keltner period engine-only with no knob. **P1.5 (the prior-squeeze NEW-GATE row, S6-B3254 option (c)) is UNRULED:** the r104 close recommended the four original rows only, so the owner's "Approve all recs" does not reach it; it needs its own per-strategy word (runbook 0.6, NEW-GATE wiring). The breadth B-rows are not yet rendered from a screen - the companion screen's prefix selection takes squeeze_breakout_with_smart_money_long too, fixed by the exact-name filter (S6-B3291); the screen runs at the two runbook exits, then the B-rows come to the owner at a second T3 (item 4). **What waits:** the offline depth levels need a derived-key filter (in_squeeze is persisted as a boolean at production geometry, not as the BB/KC widths), so the two offline cells are engine-or-derivation work ticketed under S6-B3289; registration at CHAIN DONE.
- **F1 REGISTERED, DEPTH ROWS (B3139q-r106):** SPECS_PHASE0['squeeze_breakout'] - P2 Keltner multiplier band 2.0/2.5 and P3 Bollinger std band 2.0/1.5 (the approved offline levels, graded through a derived-key filter on the persisted kc_mid / kc_upper / bb_20_20 geometry - S6-B3289 step 6), the engine-only looser levels held out with no knob; P1/P4/P5 DEFINED-NO-ACTUATOR; P1.5 NOT registered (unruled); no B-rows yet (the screen comes first). validate_spec clean.
- **T4 DEPTH SWEEP + BREADTH SCREENS (B3139q-r107):** depth through the derived-key filter (S6-B3290b, derive sha 48b2c0799162): squeeze_breakout: production reproduces 1.0000 of its fires (coverage 1.0000, 1141 landed fires, 0 unmatched join rows; the survival filter dropped 0 leaving 1141); 4 of 4 cells graded over 104 trials; best cell kc_room ge 2.5, bb_room le 2.0 at class_time_stop with IS sharpe 1.451 on 492 IS trades; production ranks 4 of 4; the 100-permutation null prices the best cell at p 0.0198 (null 95th percentile 1.312); holdout NOT read; status stamp 4a0836878. Breadth: the companion screen at time_stop_10d (124 FDR survivors of 440 keys) and at breakeven_plus_trail (259 of 440), window is, peeked false; consistent set 121 keys in 13 clusters: backtest/signals/short_interest.py: short_interest_observations (numeric, +, joint 7.115, 1 member(s)); backtest/signals/cross_asset.py: gold_silver_ratio (numeric, +, joint 5.008, 13 member(s)); backtest/signals/cross_sectional.py: xs_max_anomaly (numeric, +, joint 4.292, 3 member(s)); unindexed: cot_dxy_mmoney_pctile_3y (numeric, +, joint 4.188, 45 member(s)); backtest/signals/technical.py: vix_value (numeric, +, joint 3.336, 39 member(s)); backtest/signals/calendar_effects.py: trading_day_of_month (numeric, -, joint 2.915, 5 member(s)); backtest/signals/ict_producers.py: po3_accum_range_pct (numeric, +, joint 2.865, 1 member(s)); backtest/signals/screener.py: three_white_soldiers (bool, -, joint 2.79, 2 member(s)); backtest/signals/news_sentiment.py: news_sentiment_30d (numeric, +, joint 2.418, 2 member(s)); backtest/signals/earnings_surprise_yoy.py: days_since_last_earnings (numeric, +, joint 2.413, 2 member(s)); backtest/signals/institutional_persistence_consumer.py: total_active_holders (numeric, +, joint 2.343, 4 member(s)); backtest/signals/smc_ict.py: smc_inverse_fvg_bullish (bool, -, joint 2.235, 3 member(s)); backtest/signals/pairs_trading.py: pair_zscore_signed (numeric, +, joint 1.281, 1 member(s)). DISCLOSED: 45 of 121 consistent keys sit in the 'unindexed' bucket (no producer module placed by build_table_a._module_index), a mixed bag rather than a cluster; 12 clusters are module-indexed. NEXT: B-rows from the cluster representatives and the second T3 render (S6-B3248); P1.5 UNRULED.
- **SECOND T3 CANDIDATES, NOT REGISTERED (B3139q-r111):** the consistent companion screen's 12
  module-cluster representatives (b3289_squeeze_breakout_companions_consistent.json, 121 companions
  consistent under time_stop_10d and breakeven_plus_trail), ordered by the representative's joint
  effect: B1 short_interest_observations ge q, B2 gold_silver_ratio ge q, B3 xs_max_anomaly ge q, B4 vix_value ge q, B5 trading_day_of_month le q, B6 po3_accum_range_pct ge q, B7 three_white_soldiers require FALSE, B8 news_sentiment_30d ge q, B9 days_since_last_earnings ge q, B10 total_active_holders ge q, B11 smc_inverse_fvg_bullish require FALSE, B12 pair_zscore_signed ge q. Bands q20/q40/q60/q80 on the strategy's own fires at grid time; the
  unindexed bucket (45 keys) yields no row (runbook 3.6). They enter SPECS_PHASE0 on the owner's
  word - the bollinger B3118 and naked_poc S6-B3171 precedent this campaign's first row cites. A
  registered B-row is part of the question band_coverage_gate asks before any holdout read, so
  registering them early holds the approved depth read behind unapproved rows: a draft of r111 did,
  the pre-gate caught it on test_b3294's real-artifact arm, and it was reverted before commit.
- **T5 DEPTH STEP-2 READ (B3139q-r114; approved 2026-10-24, run after S6-B3295 (a)):** verdict **FAIL** - the pre-registered cell kc_room ge 2.5, bb_room le 2.0 at class_time_stop: holdout Sharpe -0.154 on 86 trades (full 578), PF 0.87, sortino -0.185, PSR 0.3346; 2 of 6 live gates pass (failed: pooled_sharpe, profit_factor, sortino, psr). Reproduction 1.0, depth band coverage complete; peek bound 0 of 104. Diagnostic only, a peek that promotes nothing: production's own best holdout line is breakeven_plus_trail at 0.3 (4 of 6 gates). Artifact output_audit/b3299_squeeze_breakout_depth_step2_holdout.json. **What follows (owner word 2026-10-26 'Approve all recs', on the r113 close's recommendation 'all 12, after the depth read'):** B1-B12 enter SPECS_PHASE0 as the breadth leg, their Step-1 grid runs, and their own Step-3 read is labelled DISCLOSED-RE-READ; S6-B3248.
- **BASIS (B3139q-r115):** GROSS - this read graded the cube's raw P&L (offline_level_sweep.load, a named raw scorer, L879), as did the T4 sweep that chose its candidate. The roster's net basis clips at +/-300 pct and subtracts 0.2 a trade, so the FAIL holds net unless a holdout trade in the cell moved more than 300 pct (not checked - the check re-reads the spent holdout). The depth instruments' basis is the owner's decision S6-B3314. RULED 2026-10-27, option (a) (B3139q-r125): the depth sweep now requires and records --basis and the read takes the sweep's recorded basis (absent = gross); this campaign's depth artifacts stay gross, and a unified Table D names each artifact's basis beside a depth surface.
- **T5 BREADTH STEP 1 (B3139q-r116; owner word 2026-10-26, verbatim "Approve all recs fable mode", on the r113 close's 'all 12, after the depth read'):** B1-B12 registered in SPECS_PHASE0 (the consistent screen's cluster representatives; P1.5 stays unruled). The breadth grid (NET basis, long leg, IS only) graded 10 of 12 axes over 884 trials; total_active_holders 0.912 and pair_zscore_signed 0.928 fell under the 0.98 coverage floor, so B10 and B12 are UNTESTED. Best cell gold_silver_ratio ge 10.1703 at class_time_stop, IS sharpe 4.55 (n 198), against its own null's p95 1.578 (p 0.0099). But the top cells are ONE EPISODE: 83.2 to 97.5 pct of each one's in-sample trades sit in April 2025 (output_audit/b3248_squeeze_breakout_breadth_episode_check.json). Holdout untouched. **What waits:** the owner's words on re-sweeping B10/B12 and on the Step-3 read (S6-B3248); the unified Table D waits on S6-B3316.
- **TABLE D (B3139q-r117):** output_audit/b3248_squeeze_breakout_table_d.md - ONE unified table over the depth surface and the breadth grid (S6-B3316 fixed the renderer: P2 / P3 TESTED at both levels, B10 / B12 NOT TESTED, depth null p 0.0198, breadth null p 0.0099).
- **RE-CLUSTER (B3139q-r118, S6-B3317):** the consistent set behind B1-B12 could not place f-string-written keys (45 of 121 sat 'unindexed'); re-clustered with the one attribution rule it keeps all twelve approved representatives and adds two - cot_dxy_mmoney_pctile_3y (cot_positioning.py, 9 members, numeric, sign +, joint 4.188); rsi_9_bullish (polars_panel.py, 1 member, bool, sign -, joint 1.209). **What waits:** the owner's word on B13/B14 (S6-B3248).
- **(1)(a), (3) AND (2) (B3139q-r128; owner word 2026-10-27, verbatim "Approve all recs fable mode"):** B13/B14 registered; the 14-axis grid (1014 trials, null p 0.0099) and B10/B12 graded on their covered fires (0.9119 and 0.9276) through the new --widen-coverage; every Table A axis now graded. (2)'s condition held - an edge survives outside 2025-04 (vix_value ge 26.47 at time_stop_20d: 1.937 on 167 trades outside the month; pair_zscore_signed ge 1.7606: 1.206 on 129) - so the campaign is not closed. **Waits on:** the owner's word on a DISCLOSED-RE-READ (S6-B3248).
- **RULINGS AND ENGINE PREP (B3139q-r137..r164):** RETRACTED from the r128 bullet above: "every Table A axis now graded" - 0 of the 6 engine-only producer levels had run (S6-B3248's r137 row). The owner's (b), sent 2026-10-28T11:01:41Z, verbatim "Approve your recommendations fable mode proceed", SCHEDULED them one at a time - Keltner multiplier 1.5, Bollinger std 2.5, momentum window 10 and 30, Keltner period 14 and 30 - plus the prior-squeeze row at N = 1 only, and HELD the approved read so they share it; "approved", sent 16:47:50Z, launches each once prepared, within the 5 h Step-1 cap. Prepared: r161 the five SQUEEZE_* actuators (production byte-identical, test_b3248d); r162 the registry-driven knob grader and producer spot check; r163 the registry-driven free-level leg and the landed-vector rooms (on R5 it keeps r107's 492 and 440 in-sample trades); r164 the SPECS registration (P2-P5 with their engine levels, P6 the prior-squeeze row at 0 / 1) and the re-rendered Table A - no pending level; the 7 engine levels read untested until their runs land. The Table A footer's 72 engine runs are the band's full cross-product; the ruled schedule is one level at a time, 7 runs. **Waits on:** the specs, the fire projection (N = 1 kept 3 of 65 long fires on a 5-ticker sample at r161 - L685) and the launches.
- **LAUNCH PREP (B3139q-r165):** scripts/grade_knob_config.py writes resim_configs, so a landed engine level counts at the coverage gate (test_b3248i). THE FIRE PROJECTION (scripts/project_knob_fires.py, test_b3248j; output_audit/b3248_squeeze_breakout_fire_projection.json): the producer counted on every Step-1 window bar of 196 of 200 tickers at production and under each arm, the ratio scaling the current-gate projection 104.9: SQUEEZE_KC_MULT=1.5 169.2; SQUEEZE_BB_STD=2.5 150.4; SQUEEZE_MOM_WINDOW=10 179.4; SQUEEZE_MOM_WINDOW=30 88.0; SQUEEZE_KC_PERIOD=14 96.2; SQUEEZE_KC_PERIOD=30 137.1; SQUEEZE_PRIOR_N=1 1.6. Prior squeeze N = 1 projects 1.6 - under the Step-1 admission floor of 10 (L685); it runs as ruled but alone, in a trailing chain b3248sq6 that waits for the 7th config, so a waiver in words before it starts drops it (recommended: waive). LEVERAGE: 4 free combinations per engine run (below the 50:1 advisory floor; the launch word of 2026-10-28 is the explicit word). SPECS: 8 Step-1 specs b3248sq_p2_2p0 (the production centre) to _p6_1, each citing the owner's ruling on S6-B3248, the depth null p 0.0198. PRICE: $0 (LOCAL), run_wave's projection 3.64 h per config, 29.1 h for 8. DEVIATION, STATED: the knob's other consumers (bb_squeeze_volume, morning_star) do not ride the runs - no rider path yet (S6-B3389).
- **LAUNCH, TWO LANDINGS AND THE OWNER'S PAUSE (B3139q-r166..r168):** launched 2026-10-31 (r166) as chain b3248sq - the 7 Step-1 specs, production centre first - with the trailing chain b3248sq6 (p6_1, N = 1) waiting on the 7th. LANDED: config 1, the production centre (output_b3248sq_p2_2p0_p2_2p0, 16:08:19Z, commit 4831646fa) - 23 ranked exits on 580 trades, best breakeven_plus_trail at is_ci_lo 0.297 (is_sharpe 0.561); config 2, Keltner multiplier 1.5 (output_b3248sq_p2_1p5_p2_1p5, 19:32:53Z, commit d1b3f8e3f) - 23 ranked exits on 726 trades, best breakeven_plus_trail at is_ci_lo 0.279 (is_sharpe 0.522); both batteries exit 0 with 0 findings, spot checks 50 of 50, lenses 11 of 11 INFO (in-sample Step-1 rankings: Step 1 admits nothing). Two defects of the r163 free-level leg surfaced at these landings: the consolidated report does not regenerate (S6-B3406), and the free levels cover only the demand-pruning warmup's fires - 83 of 580 and 114 of 726 (S6-B3407) - so they are not evidence for the held read until fixed. Coverage after the two landings: 6 engine levels untested (Bollinger std 2.5, momentum window 10 and 30, Keltner period 14 and 30, N = 1). PAUSED on the owner's word, sent 2026-10-31T20:02:18Z, verbatim 'No more config or strategy runs till my explicit command. The execution has been all over the place and workflows and execution infrastructure has not been followed. Pause current': config 3 (Bollinger std 2.5) stopped at sim day 9 of 250 (its checkpoint at day 5), the chain HALTED by design at 20:05:22Z with p4_10, p4_30, p5_14 and p5_30 not launched, p6_1's waiting chain stopped, every chain task disabled, the hourly monitor deleted. **Waits on:** the owner's explicit command (S6-B3248).

## O. PIVOT FAMILY (camarilla_r4_breakout - IN CAMPAIGN, PAUSED UNDER S6-B3409)

### O.1 Opened (B3139q-r111; owner word 2026-10-21, verbatim "Approve all recs execute", approving
S6-B3232 (a) - the remaining nine follow in the shortlist's order as slots free (S6-B3249) - and
2026-10-24, verbatim "address other open tickets too / approve all recommendations / implement now";
S6-B3304)

- **Why this strategy:** the slot cmf_flip held freed when its campaign closed (S6-B3246, L.3), and
  camarilla_r4_breakout is the first open member of S6-B3249's list in that list's own order. The
  order is a SELECTION on in-sample evidence, never a holdout prediction: long side 148.9 projected
  Step-1 fires, in-sample best exit breakeven_plus_trail, in-sample Sharpe 0.643, 4 in-sample gates
  cleared. The holdout is read only on the owner's own word (runbook 0.6).
- **Gate (screener.py strat_camarilla_r4_breakout, READ):** long above_cam_r4 AND vol_above_avg AND
  xs_ivol >= 0.2598 (the B1422 selectivity floor); short below_cam_s4 AND vol_above_avg AND the same
  floor AND the borrow gate. Dual: 2721 long and 3053 short R5 fires. The docstring's owner re-scope
  (B787 option b, 2026-06-15) reads Camarilla pivots on daily bars as DAILY momentum context, with
  pivot-precision language dropped - the campaign tests that framing and no other.
- **Producer, READ (technical.py compute_pivots and the volume block):** R4 / S4 sit at C +/- Range x
  1.1 / 2 from the prior bar; above_cam_r4 / below_cam_s4 compare today's close with them.
  vol_above_avg is vol_ratio_20d >= 1.0 (today's volume over its 20-day mean).

### O.2 Campaign state (runbook 3.2, W-T)

- **T0:** status row quoted in S6-B3304 - lane TIGHTEN at the r111 build. It read NONE until
  S6-B3305 fixed the status reader, which could not see an s.get default with its own parentheses
  and so missed the xs_ivol floor; Table A had always listed it.
- **T1:** survival 0.5322 (long 0.5954 of 2721, short 0.4759 of 3053). R5 ran under the widened
  volume gate (minimum vol_ratio_20d 1.000 over its 5774 fires), so the B1200 widening left no
  loosened fires outside R5; the xs_ivol floor is the tightening survival removes.
- **T2:** the TIGHTEN lane charter strategy_optimisation/tighten/camarilla_r4_breakout.md. Depth rows
  on keys persisted at 100 pct coverage: the xs_ivol floor 0.2598 with tighter levels 0.2918 / 0.3301
  / 0.3814 / 0.4621, and the volume-ratio floor 1.0 with tighter levels 1.2 / 1.5 / 2.0. The R4 / S4
  distance (1.1 / 2 = 0.55 of the prior range) has no knob, but its TIGHTER side is derivable offline
  (MEASURED B3139q-r111): the levels reproduce from prev_close / prev_high / prev_low on 5774 of 5774
  fires, and a close recovered as vwap x (1 + pct_from_vwap / 100) reproduces the breakout leg on
  5774 of 5774 (2 fires sit inside the rounding bound, relative 5e-6) - a derive module, the
  S6-B3290b pattern, not yet built. Its R1 band is defined in Table A (P1.1 on above_cam_r4, the short
  leg mirrored; S6-B3308): production 0.55, tighter 0.75 / 1.0 / 1.25 near the fires' distance
  quantiles (q20 0.72, q40 0.94, q60 1.24 prior ranges; 4447, 3153 and 2261 of 5773 fires reach
  them), and one looser level, 0.45, that needs the engine; the T3 band words decide. The B-row
  census feeds the breadth leg.
- **T3:** awaits the owner's band words, depth and breadth rows together (runbook 3.6 item 4).
- **T3 (B3139q-r120):** the owner's band words 2026-10-26, verbatim "Approve all recs fable mode", on 'the offline tighter levels (distance 0.75/1.0/1.25, volume 1.2/1.5/2.0, four xs_ivol floors)' - the DEPTH rows; the breadth rows follow the screens (T5). F1 written from them (SPECS_PHASE0['camarilla_r4_breakout']; the distance grades offline through scripts/camarilla_derived.py's cam_r4_room / cam_s4_room).
- **T4 DEPTH STEP 1 (B3139q-r120; IS only, survival-filtered, gross basis by omission - S6-B3314):** LONG - survival 1620 of 2721 R5 fires; 80 of 80 cells x 26 exits (2080 trials) graded IS; reproduction 1.0; best cell 1.25/2/0.4621 (distance/volume/xs_ivol) IS sharpe 1.335 on 34 trades (smc_mitigation_zone) against its null's q95 2.333, p 0.4455; production 0.55/1/0.2598 IS sharpe 0.664 on 1194 trades; largest single-month share across all 80 cells 0.383. SHORT - survival 1453 of 3053 R5 fires; 80 of 80 cells x 26 exits (2080 trials) graded IS; reproduction 1.0; best cell 0.55/2/0.4621 (distance/volume/xs_ivol) IS sharpe 0.902 on 34 trades (r_multiple_2r) against its null's q95 2.065, p 0.5842; production 0.55/1/0.2598 IS sharpe 0.333 on 1025 trades; largest single-month share across all 80 cells 0.167. **0 of 2 legs beat their own null; the sweep refused a holdout candidate on both (S6-B3293), so no depth read is asked for.** Table D per leg: output_audit/b3304_camarilla_r4_breakout_<leg>_table_d.md - each lists the OTHER leg's distance knob as not tested, which only its own leg's table tests (S6-B3319).
- **T5 (next, B3139q-r121):** the breadth screens must read the SURVIVING fires; the screen gains --survival first (S6-B3320).
- **T5 BREADTH SCREENS (B3139q-r121, on the surviving fires - S6-B3320):** LONG 16 consistent keys in 6 clusters: pct_from_avwap_20low ge q (keep HIGH) (technical.py, 2 members, joint 15.669); po3_accum_range_pct ge q (keep HIGH) (ict_producers.py, 1 member, joint 14.987); cot_ndx_commercials_net_pct le q (keep LOW) (cot_positioning.py, 7 members, joint 14.970); xs_max_anomaly ge q (keep HIGH) (cross_sectional.py, 1 member, joint 14.603); bond_equity_20d_pct_change ge q (keep HIGH) (cross_asset.py, 4 members, joint 5.868); short_interest_observations ge q (keep HIGH) (short_interest.py, 1 member, joint 3.184). SHORT 65 in 9: vix_term_backwardation require FALSE (cross_asset.py, 10 members, joint 6.084); monthly_momentum_6m ge q (keep HIGH) (multi_timeframe.py, 12 members, joint 4.243); ppo_signal ge q (keep HIGH) (technical.py, 27 members, joint 3.337); short_interest_observations le q (keep LOW) (short_interest.py, 1 member, joint 3.303); vp_below_value_area require FALSE (volume_profile.py, 4 members, joint 2.538); rsi_21 ge q (keep HIGH) (polars_panel.py, 2 members, joint 2.376); cot_copper_commercials_net_pct le q (keep LOW) (cot_positioning.py, 5 members, joint 1.988); smc_in_premium_zone require TRUE (smc_ict.py, 3 members, joint 1.842); po3_accum_range_pct le q (keep LOW) (ict_producers.py, 1 member, joint 1.793). Flags: short_interest_observations is a time proxy (both legs); xs_max_anomaly shares the depth axis xs_ivol's producer. The unfiltered first pass differed materially (output_audit/b3320_camarilla_screen_survival_effect.json). **What waits:** the owner's B-row words (S6-B3304); the breadth grid's loader needs the same survival filter first (S6-B3321).
- **S6-B3321 (B3139q-r122):** the breadth grid's loader now reads the surviving fires (--survival, refused without it for this changed-gate subject); the Step-2 read and the holdout null inherit the grid's setting. **What waits:** the owner's B-row words (S6-B3304), then the per-leg grid with --survival.
- **T4 RE-RUN NET (B3139q-r125, S6-B3314 option (a)):** the depth leg re-graded on the roster's net basis with the r120 axes, levels, derive module, survival filter, seed and 100 permutations (output_audit/b3314_camarilla_r4_breakout_<leg>_net_step1_is_surface.json). LONG best 1.25/2/0.4621 r_multiple_2r IS sharpe 1.556 on 34, null q95 2.193, p 0.2574; production 0.723 on 1194. SHORT best 0.55/2/0.4621 r_multiple_2r 0.856 on 34, q95 1.839, p 0.5248; production 0.273 on 1025. 0 of 2 legs beat their own null, as on the gross basis. The long best reads higher net than gross because a +780.0 pct SBNY post-failure trade clips to 299.8 (the S6-B1901a class). The breadth grid runs net (S6-B3304's B-rows next).
- **T5 BREADTH GRID (B3139q-r126; owner word 2026-10-27, verbatim "Approve all recs fable mode", on 'all 15'):** B1-B13 registered - 15 per-leg candidates on 13 keys, each row's legs field naming its legs (po3_accum_range_pct and short_interest_observations graded on both legs in opposite directions). Per-leg grids, net, on the surviving fires: LONG 520 trials over 5 of 6 axes (B1 coverage-skipped, 0.855), null p 0.0099, but the best cell (short_interest_observations ge 65.0) holds 0.988 of its trades in 2025-04 and 3 without it; SHORT 598 trials over 8 of 9 axes (B8 skipped, 0.907), null p 0.0099, best short_interest_observations le 21.0 (0.529 in 2022-05), and ppo_signal ge 1.1129 at breakeven_plus_trail IS 0.882 on 410 with no month over 0.088. **Waits on:** the owner's word - re-sweep B1/B8 on covered fires, read, or close (S6-B3304).
- **T5 COVERED-FIRES RE-SWEEP (B3139q-r150; owner word sent 2026-10-28T00:35:55Z, verbatim "Approve all recs / Fable mode / Proceed / Be extremely thorough and get context for each ticket", on (a)):** B1 (long, pct_from_avwap_20low, covered 0.855) and B8 (short, monthly_momentum_6m, covered 0.907) graded on their covered fires, net, 104 of 104 cells each. LONG null p 0.0396; best by IS lower bound ge 3.511 at breakeven_plus_trail IS 0.81 (0.604) on 613, 2025-04 holding 0.235. SHORT null p 0.0099; best ge 0.2354 at breakeven_plus_trail IS 1.025 (0.528) on 186, no month over 0.097. Coverage complete but for the scheduled engine-only distance level 0.45 (Table A P1.1). **Waits on:** the 0.45 engine run, and the owner's word on one pre-registered read covering both (S6-B3304).
- **RULINGS AND ENGINE PREP (B3139q-r137..r164):** the owner's (b), sent 2026-10-28T11:01:41Z, verbatim "Approve your recommendations fable mode proceed", SCHEDULED the distance multiplier's engine-only level 0.45 - recorded 'held' on my recommendation at r120 and never put to the owner as schedule-or-waive (S6-B3349); RETRACTED from the r120 bullet: its 'found nothing' covered the offline levels only. "approved", sent 16:47:50Z, launches the run once prepared, within the 5 h Step-1 cap. Prepared: r161 CAM_R4_S4_DIST, one actuator for R4 and S4 read by compute_pivots at call time (production byte-identical, test_b3304d); r162 and r163 the shared knob grader, producer spot check and free-level leg (S6-B3248's rows); r164 the SPECS registration with 0.45 on P2 and P4, and the charter's P1.1 re-rendered with its actuator and its derive module (scripts/camarilla_derived.py, built r120, which the r111 text still called unbuilt). The 0.45 level reads untested on both legs until the run lands. **Waits on:** the spec, the fire projection and the launch; then the read decision S6-B3304's r150 row puts to the owner (recommendation (a): one pre-registered read after the 0.45 run lands).
- **THE 0.45 LAUNCH REFUSED AT THE DEPTH-NULL DOOR (B3139q-r165):** make_spec --dry: the offline depth search is priced as noise - p_value_best 0.2574 long and 0.5248 short against 0.20 (S6-B3206) - and the owner's (b) of 2026-10-28 was given without that fact. THE FIRE PROJECTION at 0.45 (output_audit/b3304_camarilla_r4_breakout_fire_projection.json): ratio 1.1889, projected 335.8 Step-1 fires against the current-gate base 282.4. LEVERAGE: 80 free combinations per engine run. THE OWNER'S DECISION (S6-B3304): (a) override in words, (b) waive 0.45 in words, (c) hold - recommended (b); the read decision (r150) stays the owner's.
- **UNDER THE OWNER'S PAUSE (B3139q-r168; S6-B3409, sent 2026-10-31T20:02:18Z):** the 0.45 engine run launches on nothing short of the owner's explicit command - the conditional launch word of 2026-10-28T16:47:50Z no longer suffices - and it still needs the depth-null word (a/b/c) of the r165 bullet. Nothing was running for this campaign at the pause. The two engine runs the owner released on 2026-11-05 are LEVER4 Step-2 arms (R.7), not this one. **Waits on:** the owner's explicit command, the depth-null word and the read decision (S6-B3304).

## P. VWAP FAMILY (avwap_252_breakout - IN CAMPAIGN)

### P.1 Opened (B3139q-r152; owner word 2026-10-21, verbatim "Approve all recs execute", approving S6-B3232 (a); S6-B3373)

- **Why this strategy, why now:** S6-B3249's list in its own order; williams_r_oversold's campaign
  closed (S6-B3247, B3139q-r151) on the owner's approval of the r127 recommendation (d), sent
  2026-10-28T00:35:55Z, which gave its slot to the next open long candidate - the rebuilt shortlist's
  rank 1. Recorded in output_audit/owner_campaign_opens.json (S6-B3194).
- **Gate (screener.py strat_avwap_252_breakout, READ):** long avwap_252low_reclaim_recent_3d AND
  vol_above_avg; short avwap_252low_loss_recent_3d AND vol_above_avg AND NOT the borrow trap. The gate
  also reads rsi_14 and never uses it (B1139 dropped rsi_14 < 70) - Table A no longer offers it a band
  (S6-B3374).

### P.2 Campaign state (W-T, runbook 3.2)

- **T0:** family vwap, dual, lane NONE; R5 fires 2294 (1523 long / 771 short), unchanged since R5,
  exit cube complete 2294 of 2294; shortlist rank 1 at in-sample Sharpe 0.581 with 4 in-sample gates.
- **T1:** identity - survival 1.0 on both sides.
- **T2:** output_audit/b3373_avwap_252_breakout_table_a.md (rendered alone, S6-B3232). P1 / P2 the
  AVWAP-252-low loss / reclaim events - BANDS-TO-DEFINE (the anchor lookback 252 and the 3-day recency
  window, no env knob); P3.1 the volume-ratio floor 1.0 with tighter offline levels 1.2 / 1.5 / 2.0;
  P4 the borrow-trap helper. **Waits on:** P1 / P2's bands defined from the producer, then the
  owner's T3 band words (S6-B3373).
- **P1 / P2 BANDS DEFINED, BREADTH STEPS 1-2 (B3139q-r157):** from compute_vwap, read: the anchor
  lookback [189, 252, 378] and the event window [1, 3, 5] - shared by the four anchors, so an actuator
  is scoped to the 252-low anchor - are engine-only with no env knob, DEFINED-NO-ACTUATOR; the margin
  by which today's close clears the AVWAP, [0, 0.25, 0.5] pct, is OFFLINE on its tighter levels through
  the persisted pct_from_avwap_252low, and the loss mirror the same. Table A regenerated, P1 / P2
  BANDS-DEFINED; its factorial 2,916 = 1 engine run + 35 offline level-combinations + 2,880 pending an
  actuator. Breadth in-sample, both legs, at time_stop_10d and breakeven_plus_trail, on BOTH bases
  (S6-B3382): GROSS long 39 + 53 survivors, 30 consistent in 10 clusters - set by SBNY's post-failure
  prints; NET long 177 + 175, 108 consistent in 15 clusters; short 137 + 155, 128 consistent in 16
  clusters on both bases; 15 long and 16 short NET representatives. FLAGGED: pct_from_avwap_252low is
  a consistent long-leg cluster member and the margin axis's own key, collinear with depth; vix_value
  and vix_today share one producer quantity.
- **R1 REGISTERED (B3139q-r203, r203c):** runbook 2.7 puts the spec before the band words -
  step1_gates.require_band_ruling refuses a grid for an unregistered strategy. SPECS_PHASE0
  ['avwap_252_breakout'], 8 rows, validate_spec clean: P1 / P2 the reclaim and loss events; P3 the
  anchor lookback 252 and P4 the event window 3, held at production (engine-only, planned [189, 252,
  378] and [1, 3, 5]); P5 the margin past the AVWAP as ONE row for both legs on pct_from_avwap_252low
  (one key, one column), offline levels 0 / 0.25 / 0.5 pct, long >= m and short <= -m; P6
  vol_above_avg; P7 the volume-ratio floor 1.0 / 1.2 / 1.5 / 2.0 offline on vol_ratio_20d; P8 the
  short-side borrow cap. T1 keeps 2,294 of 2,294 R5 fires.
- **T3 WORDS, B-ROWS REGISTERED (B3139q-r205):** the owner's word sent 2026-11-05T12:24:51Z, verbatim
  '1-5 approve all recs fable mode', item 3 of the r203d close - grade the offline margin and volume
  levels, park the engine-only anchor and window levels, take the representatives as B-rows. B1-B29
  registered: the 15 long and 16 short NET representatives (output_audit/
  b3373_avwap_252_breakout_companions_{long,short}_net.json) on 29 keys - po3_accum_range_pct and
  xs_max_anomaly chosen on both legs, so each is one row graded per leg; the vix pair kept as two short
  rows; pct_from_avwap_252low not a B-row.
- **STEP-1 GRIDS, RANKED, NO HOLDOUT READ (B3139q-r205b):** BREADTH per leg, NET, 100-permutation null
  (output_audit/b3373_avwap_252_breakout_breadth_net_{long,short}.json). LONG: base in-sample Sharpe
  0.411 n 1,209, 780 trials over 12 of 15 axes (pct_from_avwap_50low 0.978, avg_position_age_quarters
  0.913 and within_pead_window 0.973 under the 0.98 coverage floor), null p 0.0099; rank 1
  short_interest_observations >= 64 @ regime_flip 1.809 n 260 with 82 pct of its trades in 2025-04 and
  -1.869 without that month - one episode; the best row with no month over 30 pct (a display cut
  chosen for the report, not the 0.5 episode flag) is atr <= 1.1205 @ r_multiple_2r 1.034 n 242. SHORT:
  base -1.761 n 617, 1,378 trials over 14 of 16 axes (total_active_holders 0.922 and otc_volume_recent
  0.956 skipped), null p 0.0099; rank 1 vix_value <= 16.27 @ breakeven_plus_trail 0.633 n 125, no month
  over 16 pct. DEPTH (offline_level_sweep per leg over the P5 margin x P7 volume floor, 12 cells,
  reproduction 1.0; output_audit/b3373_avwap_252_breakout_{long,short}_net_step1_is_surface.json):
  long best margin 0.5 pct with volume >= 2.0 @ time_stop_10d 1.102 n 127 against production 0.581,
  null p 0.079; short best margin -0.25 with volume >= 2.0 @ breakeven_plus_trail 0.270 n 78 against
  production -0.711, null p 0.0099 - both preregistration candidates under the 0.2 noise bar. The 5
  coverage-skipped axes are graded only on the owner's per-axis widening word. **Waits on:** the
  owner's word on a holdout read, once per leg (S6-B3373).

## Q. THE OFFLINE ROSTER SPRINT (S6-B3423 - NOT-STARTED rows graded offline, no campaign opened)

The runbook's rule is section 0.5 item 6; this part records the instance. A sprint member has no
record in output_audit/owner_campaign_opens.json, so the status view reads it NOT-STARTED while its
ticket holds a ranked Step-1 list - how the view should show that work is the owner's decision
(S6-B3435).

### Q.1 The ruling and the scope (S6-B3422 'All', sent 2026-11-05T03:34:16Z; S6-B3423, B3139q-r200..r201)

- **The ruling:** the owner approved S6-B3422's options (A) to (E) together - Lane 2 stopped at slice
  11d (A); offline Step-1 grading on cubes that already exist, carved out of the engine pause (B); one
  holdout-read packet (C); the process diet (D, S6-B3424); engine runs only for top offline candidates
  whose axes need re-simulation (E). Unchanged under every option: the six live gates, the one-shot
  holdout read with the owner's word, BH-FDR at the roster, the Jaccard de-dup and the launch refusals.
- **The scope, MEASURED at r201 from the status view (build ff10274b7) and the spec registries:** of
  165 NOT-STARTED strategies, 102 have at least 100 R5 fires (57 LOOSEN, 20 NONE, 18 BOTH, 7 TIGHTEN),
  and 99 of the 102 have no SPECS or SPECS_PHASE0 entry, which every offline Step-1 tool refuses. Ready
  at once, 10: camarilla_r4_breakout and squeeze_breakout in campaign (their next steps engine runs,
  paused); avwap_252_breakout (S6-B3373); smc_equal_lows_sweep_long, smc_inverse_fvg,
  smc_liquidity_sweep_reversal and smc_order_block_bounce stalled (their Step 2 needs S6-B3333's grader
  legs); news_momentum_long, pivot_r1_breakout and smc_bos_continuation not started with a spec (part
  R). The 110 LOOSEN-stream strategies need new fires - engine work under (E).
- **The order (r201):** the ready 10 to their next owner packet; a pilot of 5 spec builds to price the
  99; then the band packet and the holdout-read packet.

### Q.2 S6-B3249's seven - R1, T3 words, breadth and depth grids (B3139q-r203..r205b)

- **Members:** macd_fast_crossover, macd_crossover, force_index_breakout, r1_break_retest,
  rsi_oversold_with_smart_money_long, macd_bullish_with_smart_money_long and mmbm_long - the shortlist's
  remainder, all NOT-STARTED, so S6-B3422 (B) covers grading them offline. T0 (status build ff10274b7):
  stream NONE, survival 1.0, 7 of 7 (rsi_oversold_with_smart_money_long BOTH after its gate fix, Q.3).
  Table A rendered alone, output_audit/b3249_<name>_table_a.md.
- **Breadth steps 1-2 (r203)**, LONG leg, NET, in-sample, at time_stop_10d and breakeven_plus_trail:
  41 representatives over the 7 (macd_fast_crossover 6, macd_crossover 6, force_index_breakout 6,
  r1_break_retest 10, rsi_oversold_with_smart_money_long 7, macd_bullish_with_smart_money_long 2,
  mmbm_long 4); the rsi screen predates its gate fix and is superseded (Q.3).
- **R1 SPECS_PHASE0 entries:** 5 at r203 (macd_fast_crossover, macd_crossover, force_index_breakout,
  macd_bullish_with_smart_money_long, mmbm_long), every engine-only band held at production with its
  planned levels in the derivation; r1_break_retest at r203c, 23 rows - the R1 / S1 break-retest events
  held at production (retest tolerance 1.5 x ATR14 and break window 2-8 bars, neither persisted) and one
  offline depth axis, the volume-ratio ceiling 1.0 / 0.8 / 0.6 on vol_ratio_20d for both legs (Table A
  P13.1); mmbm_long's one offline depth axis the accumulation ceiling 0.05 on po3_accum_range_pct,
  tighter levels 0.046 / 0.0419 / 0.0368 / 0.0308 keeping 1,076 / 808 / 535 / 269 of 1,337 fires
  (output_audit/b3249_mmbm_long_range_levels.json).
- **Overlap with the 16 admitted lines on R5 entries** (output_r5_merged_1_7/_entry_index.parquet): 5
  of 7 at Jaccard 0.103 or less; macd_bullish_with_smart_money_long 0.440 against
  institutional_breakout_confirmation_long; rsi_oversold_with_smart_money_long 0.813 against
  institutional_multi_quarter_persistence_long before its fix (Q.3).
- **T3 WORDS (r205):** the owner's word sent 2026-11-05T12:24:51Z, verbatim '1-5 approve all recs
  fable mode', item 2 of the r203d close - the 6 registered strategies' settings plus 34 B-rows. Each
  SPECS_PHASE0 entry gains its long-leg B-rows from the committed consistent NET screen
  (output_audit/b3249_<name>_companions_long_net.json): macd_fast_crossover 6, macd_crossover 6,
  force_index_breakout 6, r1_break_retest 10, macd_bullish_with_smart_money_long 2, mmbm_long 4, each
  with its legs field, status UNTESTED and the words in its derivation, each formula gaining a BREADTH
  LAYER; the blocks were rewritten by a round-trip whose control re-rendered every old block
  byte-identically first.
- **BREADTH GRIDS (r205b)**, long leg, NET, 100-permutation null (output_audit/
  b3249_<name>_breadth_net_long.json). The "no month over 30 pct" column is a display cut chosen for
  the report, not the 0.5 episode flag:

| strategy | base IS Sharpe | trials | null p | rank 1 (busiest month; IS Sharpe without it) | best row with no month over 30 pct |
|---|---|---|---|---|---|
| macd_fast_crossover | 0.297 | 468 | 0.079 | po3_accum_range_pct >= 0.106 @ hybrid_50pct_target 0.903 n 308 (2025-04 38 pct; 0.563) | dxy_20d_pct_change <= -0.0011 @ breakeven_plus_trail 0.742 n 652 |
| macd_crossover | 0.185 | 624 | 0.0099 | gold_silver_20d_pct_change >= 0.0764 @ time_stop_10d 2.025 n 225 (2025-04 55 pct; 1.511) | the same key >= 0.0337, 1.321 n 453 |
| force_index_breakout | 0.232 | 520 (pct_from_avwap_20high skipped, coverage 0.93) | 0.0099 | gold_silver_20d_pct_change >= 0.0764 @ time_stop_10d 2.902 n 194 (2025-04 60 pct; 2.812) | weekly_momentum_4w >= 0.0455, 0.913 n 191 |
| r1_break_retest | 0.367 | 858 (earnings_announcement_return skipped, 0.926) | 0.0099 | gold_silver_20d_pct_change >= 0.0765 @ time_stop_10d 2.874 n 281 (2025-04 48 pct; 2.531) | days_until_fomc <= 9, 1.585 n 309 |
| macd_bullish_with_smart_money_long | 0.158 | 208 | 0.0099 | sector_weakest_rs <= -0.0887 @ regime_flip 1.616 n 178 (no month over 20 pct) | the rank-1 row |
| mmbm_long | 0.118 | 338 | 0.0099 | sector_weakest_rs <= -0.0945 @ time_stop_10d 3.215 n 200 (2022-07 43 pct; 1.606) | cot_ndx_mmoney_pctile_3y >= 0.8269 @ regime_flip 1.843 n 199 |

- **DEPTH (r205b)**, offline_level_sweep, NET, 100-permutation null, reproduction 1.0: mmbm_long's
  accumulation ceiling - best 0.0308, 0.44 n 187 against production 0.402, null p 0.802, priced as
  noise, no candidate; r1_break_retest's volume ceiling - long best 0.6 @ ma_exit_ema9 1.014 n 190
  against production 0.506, null p 0.069, a candidate under the 0.2 noise bar; short best is
  production itself, 0.172, null p 1.0. The ceiling is read as <= on the 2-dp persisted vol_ratio_20d:
  '< 1.0' reproduced 0.9896 / 0.9897 of the fires and the sweep's gate refused that run, and every miss
  (18 long, 17 short) is stored at exactly 1.00, so '<= 1.0' reproduces 1.0 (the runbook's F3 rule).
- **Waits on:** the owner's word on any holdout read, once; the 2 coverage-skipped axes only on the
  owner's per-axis widening word (S6-B3249).

### Q.3 rsi_oversold_with_smart_money_long - a gate that tested no RSI level (S6-B3428, L1012)

- **MEASURED (r203; output_audit/b3428_rsi_restore_probe.json, the R5 trade log and entry index):**
  the gate read s.get('rsi_14', False), true for any non-zero RSI - B1145's loosening executor replaced
  the flag rsi_14_oversold with the number rsi_14 and dropped the reviewed '< 35'
  (scripts/phase_1_analysis_turn_4.py). 2,753 fires, every one carrying rsi_14, median 52.3, at Jaccard
  0.813 with the admitted institutional_multi_quarter_persistence_long, above the 0.7 de-dup line; the
  reviewed '< 35' keeps 143 fires at Jaccard 0.049. Class sweep (scripts/truthy_numeric_reads.py): of
  269 keys read for their truth in screener.py, 1 is a persisted number - this one. CORRECTED in the
  same turn: an interim message called rsi_14_oversold a key nothing wrote, from a name grep that
  cannot see a template-built key; technical.py's rsi_{p}_oversold produces it.
- **RULED (a) (r205):** the owner's word sent 2026-11-05T12:24:51Z, item 1 - restore 'RSI < 35'. The
  gate reads s.get('rsi_14', 50) < 35 (a missing RSI reads 50 and never fires); its other legs,
  price_above_ema_200 and _has_smart_money_buy, are unchanged; test_b3428's frozen set is empty,
  mutation 1 of 1 killed.
- **R1 AND LANE (r205b):** SPECS_PHASE0 entry, 5 rows, validate_spec clean - the rsi_14 ceiling 35 with
  offline levels 34.246 / 33.514 / 32.428 / 30.574 keeping 114 / 86 / 57 / 29 of its 143 surviving
  fires; the stream is now BOTH, its Table A the lane charter
  strategy_optimisation/tighten/both/rsi_oversold_with_smart_money_long.md. Its companion screen
  REFUSED - 110 in-sample entries against the screen's floor of 500 - so it has no B-row candidates.
  **Waits on:** the owner's T3 words on its depth band (S6-B3249).

### Q.4 Batch 2 - five more NOT-STARTED longs prepped (B3139q-r203d; S6-B3423)

- **Enumerated from the status view (build ff10274b7):** NOT-STARTED, at least 100 R5 fires, stream
  NONE / BOTH / TIGHTEN, no spec - 38, of which 26 have a long side; their R5-entry overlap with the 16
  admitted lines puts 24 of 25 below the 0.7 de-dup line, while rsi_volume_200ema sits at Jaccard 0.540
  with 93.1 pct of its long entries inside institutional_oversold_long (the 26th,
  rsi_oversold_with_smart_money_long, waited on S6-B3428). Batch 2 is the top five by long fires, all
  at Jaccard 0.079 or less: morning_star, stochrsi_oversold, m_and_a_target_long, rsi_oversold,
  tema_dema.
- **DONE:** long-leg NET in-sample companion screens WITH the survival filter at time_stop_10d and
  breakeven_plus_trail (output_audit/b3423_<name>_companions_long_net.json; the first run without
  --survival was refused by S6-B3320's guard on morning_star and wrote nothing) - 18 representatives
  (morning_star 4, stochrsi_oversold 3, m_and_a_target_long 5, rsi_oversold 3, tema_dema 3); R1
  SPECS_PHASE0 entries, validate_spec clean 5 of 5, with offline depth axes on persisted keys -
  stochrsi_oversold's k ceiling 20 / 15 / 10 and rsi_14 ceiling, tema_dema's TEMA buffer (derived) and
  ao ceiling, morning_star's rsi_14 and squeeze_momentum ceilings, m_and_a_target_long's accumulation
  floor. The grid gates pass on 5 of 5; T1 keeps 2,433 / 1,351 / 1,053 / 751 / 1,945 R5 fires, which
  match the status view's fires x survival for stochrsi_oversold / tema_dema / morning_star /
  m_and_a_target_long / rsi_oversold (tema_dema, morning_star and m_and_a_target_long changed since R5,
  so every grid runs --survival). stochrsi_oversold's cross-up guard (k < 80) cannot bind on the long
  leg, where k < 20 already does, so it is held, not an axis.
- **Waits on:** the owner's T3 words on batch 2 - the band packet (S6-B3423). RULED 2026-11-16 - see Q.5.

### Q.5 Batch 2 - graded offline on the owner's 2026-11-16 word (B3139q-r216; S6-B3423)

- **The word:** the owner's 'except for new strategy runs. Address and impletement all open tickets.
  Test extensively. do not invoke fable mode' (sent 2026-11-16T08:22:37Z), read as the Yes to the
  r213 close's batch-2 band packet (7 offline depth settings over 4 of the 5, 18 B-row candidates,
  recommended Yes). It is a general directive, not a per-strategy band word: every artifact quotes it
  verbatim and says so. The status view was rebuilt at HEAD 8dd7d428a before any grid ran
  (step1_gates.require_fresh_status), and every grid ran with the survival filter.
- **Breadth (long leg, NET, 100-permutation joint null; every base reproduces its production cell,
  every best cell beats all 100 permutations):** morning_star - rank 1 sector_weakest_rs <= -0.0878 @
  class_time_stop, IS Sharpe 2.021, ci_lo 1.095, n 165, top month 23.6 pct (1.517 without it);
  stochrsi_oversold - vix_percentile >= 0.9167 @ time_stop_10d, IS 1.774, ci_lo 0.949, n 153, top
  month 20.9 pct (1.332 without); m_and_a_target_long - rank 1 gold_silver_20d_pct_change >= 0.1035 @
  regime_flip, IS 3.477, ci_lo 2.706, n 120, but 85.8 pct of its trades in 2025-04 (2.265 without) -
  the one-episode case the packet stated; first row under a 30 pct month share ppo_signal <= -2.0092 @
  regime_flip, IS 1.495, ci_lo 1.013, n 225; rsi_oversold - rank 1 is_january @ class_time_stop, IS
  1.656, ci_lo 0.623, n 134, 85.1 pct in 2024-01 (0.462 without); first calm row
  cot_ndx_mmoney_pctile_3y >= 0.7518 @ r_multiple_2r, IS 1.617, ci_lo 0.467, n 140; tema_dema - rank 1
  gold_silver_20d_pct_change >= 0.0812 @ time_stop_10d, IS 2.966, ci_lo 2.088, n 147, 59.2 pct in
  2025-04 (1.941 without); first calm row vix_value >= 24.72 @ regime_flip, IS 1.295, ci_lo 0.872,
  n 288. Trials 416 / 208 / 520 / 234 / 312 (stochrsi_oversold's monthly_bias_bull skipped at
  coverage 0.958).
- **Depth (7 sweeps, reproduction 1.0 each, every cell graded):** 3 pre-registration candidates -
  m_and_a_target_long po3_accum_range_pct >= 0.1559 @ regime_flip (IS 1.902, n 128, null p 0.0099;
  46.9 pct of its trades in 2025-04), stochrsi_oversold rsi_14 <= 39.598 @ earnings_blackout (IS 0.625,
  n 159, p 0.0297), tema_dema ao <= -6.71 @ class_time_stop (IS 0.868, n 196, p 0.1386); 4 refused as
  noise by their own null above the 0.2 bar - morning_star rsi_14 (0.4158) and squeeze_momentum
  (0.703), stochrsi_oversold stochrsi_k (0.3564), tema_dema's derived TEMA buffer (0.2871;
  scripts/tema_derived.py recovers the close as vwap x (1 + pct_from_vwap / 100) against the persisted
  tema, the camarilla precedent).
- **Register:** the five opened 2026-11-16 under S6-B3423 in output_audit/owner_campaign_opens.json
  (S6-B3435 (a)), so the view reads them IN-CAMPAIGN; no holdout read, no engine run.
- **Waits on:** step 5, the holdout-read packet - every survivor with its pre-registered line, one
  read per config on the owner's word. The candidates are the 3 depth lines above and, per strategy,
  the breadth row the owner picks (the rank-1 rows of m_and_a_target_long, rsi_oversold and tema_dema
  are one-episode; their first calm rows are listed beside them).

### Q.6 Batch 2 - the holdout reads (B3139q-r217; S6-B3423 step 5)

- **The words:** the owner's 'Approve all your recommendations execute fable mode be extremely thorough' (sent 2026-11-17T16:13:49Z) on the r216 close's 'Read the holdout once for each of the 3 survivors?', and one question's three answers (2026-11-17T17:53:29Z): 'Waive all 22 (Recommended)' - the engine-only Table A levels the depth reader required (output_audit/producer_level_waivers.json) - 'Read all 5 (Recommended)' and 'Lift for these 4 (Recommended)' (S6-B3442's runs).
- **Depth reads:** m_and_a_target_long [0.1559] @ regime_flip: FAIL, holdout Sharpe -0.47 on 23 trades (full 151), PF 0.709, 2 of 6 gates; 0 of 130 other lines clear all six (diagnostic); stochrsi_oversold [39.598] @ earnings_blackout: FAIL, holdout Sharpe 0.024 on 51 trades (full 210), PF 1.032, 2 of 6 gates; 0 of 130 other lines clear all six (diagnostic); tema_dema [-6.71] @ class_time_stop: FAIL, holdout Sharpe 0.311 on 64 trades (full 260), PF 1.397, 3 of 6 gates; 0 of 130 other lines clear all six (diagnostic).
- **Breadth reads:** morning_star (FIRST-READ / GRID-SELECTED): 416 cell-exit lines read, 1 all-six non-npt qualifier(s); its own 300-shuffle null: 1 qualifier line(s) against 0.95 by chance (p 0.3389), 1 cell(s) with one against 0.45 (p 0.3389), best lower bound 0.063 (po3_accum_range_pct ge 0.0626 @ breakeven_plus_trail) against the null's 95th percentile 0.299 (p 0.3787, the selection-adjusted figure); best point-in-time line atr_pct ge 4.3308 @ breakeven_plus_trail: holdout Sharpe 1.004 on 36 trades (full 199), PF 2.632, PSR 0.9908, ci_lo -0.008, IS 0.764, control lift 0.556 (the same cell on pead_long_high_yoy_growth_only's own fires); its 36 holdout entries span 11 month(s), 2025-05-08 to 2026-04-28, 2026-03 holding 31% of them (output_audit/b3423_breadth_holdout_episodes.json); stochrsi_oversold (DISCLOSED-RE-READ / GRID-SELECTED): 208 cell-exit lines read, 12 all-six non-npt qualifier(s); its own 300-shuffle null: 12 qualifier line(s) against 1.60 by chance (p 0.0233), 3 cell(s) with one against 0.61 (p 0.0698), best lower bound 1.05 (vix_percentile ge 0.9167 @ class_time_stop) against the null's 95th percentile 0.455 (p 0.0033, the selection-adjusted figure); 5 of the 12 on cot_rut_commercials_net_pct, named not point-in-time on R5 (S6-B3455); re-priced without it (b3423_stochrsi_oversold_breadth_null_point_in_time.json): 7 qualifier line(s) against 0.96 by chance (p 0.0432), 1 cell(s) with one against 0.33 (p 0.2890), best lower bound 1.05 (vix_percentile ge 0.9167 @ class_time_stop) against the null's 95th percentile 0.405 (p 0.0033, the selection-adjusted figure); best point-in-time line vix_percentile ge 0.9167 @ class_time_stop: holdout Sharpe 2.255 on 33 trades (full 186), PF 7.117, PSR 1.0, ci_lo 1.05, IS 0.504, control lift 1.525 (the same cell on pead_long_high_yoy_growth_only's own fires); its 33 holdout entries span 2 month(s), 2025-11-20 to 2026-03-26, 2026-03 holding 94% of them (output_audit/b3423_breadth_holdout_episodes.json); m_and_a_target_long (DISCLOSED-RE-READ / GRID-SELECTED): 520 cell-exit lines read, 21 all-six non-npt qualifier(s); its own 300-shuffle null: 21 qualifier line(s) against 2.54 by chance (p 0.0033), 7 cell(s) with one against 1.23 (p 0.0033), best lower bound 0.706 (cot_rut_commercials_net_pct le -0.0003 @ fixed_4r_2r) against the null's 95th percentile 0.610 (p 0.0266, the selection-adjusted figure); 10 of the 21 on cot_rut_commercials_net_pct, named not point-in-time on R5 (S6-B3455); re-priced without it (b3423_m_and_a_target_long_breadth_null_point_in_time.json): 11 qualifier line(s) against 2.10 by chance (p 0.0266), 4 cell(s) with one against 0.96 (p 0.0332), best lower bound 0.422 (vp_close_near_poc_pct ge 0.1428 @ hybrid_50pct_target) against the null's 95th percentile 0.603 (p 0.1362, the selection-adjusted figure); best point-in-time line vp_close_near_poc_pct ge 0.1428 @ regime_flip: holdout Sharpe 1.429 on 32 trades (full 146), PF 2.72, PSR 0.9875, ci_lo 0.153, IS 1.737, control lift 0.919 (the same cell on pead_long_high_yoy_growth_only's own fires) (identical at time_stop_20d); its 32 holdout entries span 10 month(s), 2025-05-22 to 2026-04-13, 2026-02 holding 31% of them (output_audit/b3423_breadth_holdout_episodes.json); rsi_oversold (FIRST-READ / GRID-SELECTED): 234 cell-exit lines read, 41 all-six non-npt qualifier(s); its own 300-shuffle null: 41 qualifier line(s) against 8.45 by chance (p 0.0066), 8 cell(s) with one against 4.75 (p 0.1196), best lower bound 1.95 (cot_ndx_mmoney_pctile_3y ge 0.7518 @ reverse_signal) against the null's 95th percentile 1.488 (p 0.0166, the selection-adjusted figure); 21 of the 41 on cot_ndx_mmoney_pctile_3y, named not point-in-time on R5 (S6-B3455); re-priced without it (b3423_rsi_oversold_breadth_null_point_in_time.json): 20 qualifier line(s) against 4.01 by chance (p 0.0033), 4 cell(s) with one against 2.51 (p 0.2857), best lower bound 0.809 (sector_strongest_rs le 0.0287 @ regime_flip) against the null's 95th percentile 1.407 (p 0.1927, the selection-adjusted figure); best point-in-time line sector_strongest_rs le 0.0287 @ reverse_signal: holdout Sharpe 2.143 on 54 trades (full 194), PF 2.19, PSR 0.9843, ci_lo 0.017, IS -0.287, control lift -2.94 (the same cell on pead_long_high_yoy_growth_only's own fires); its in-sample leg is not positive - the best point-in-time line whose in-sample leg is: sector_strongest_rs le 0.0287 @ regime_flip, holdout Sharpe 1.814 on 54 trades, ci_lo 0.809, IS 0.914, control lift -0.224 (identical at time_stop_20d); its 54 holdout entries span 8 month(s), 2025-06-10 to 2026-04-13, 2025-08 holding 26% of them (output_audit/b3423_breadth_holdout_episodes.json); tema_dema (DISCLOSED-RE-READ / GRID-SELECTED): 312 cell-exit lines read, 12 all-six non-npt qualifier(s); its own 300-shuffle null: 12 qualifier line(s) against 0.50 by chance (p 0.0033), 3 cell(s) with one against 0.32 (p 0.0299), best lower bound 0.918 (vix_value ge 24.72 @ time_stop_10d) against the null's 95th percentile 0.402 (p 0.0066, the selection-adjusted figure); best point-in-time line gold_silver_20d_pct_change ge 0.0367 @ time_stop_10d: holdout Sharpe 1.584 on 54 trades (full 341), PF 3.07, PSR 0.9991, ci_lo 0.205, IS 2.081, control lift 0.379 (the same cell on pead_long_high_yoy_growth_only's own fires); its 54 holdout entries span 3 month(s), 2026-02-05 to 2026-04-09, 2026-04 holding 48% of them (output_audit/b3423_breadth_holdout_episodes.json).
- **Not point-in-time (S6-B3455):** an axis whose stored values in R5 pre-date its producer's correction is named in each read and re-priced away; S6-B3139ar's ruling had dropped the COT axis from bollinger_lower's grid, and the rule reached no grid builder (this turn's Phase-5 lesson). Whether a grid may carry such an axis is S6-B3455a.
- **Waits on:** the owner's admission rulings (S6-B3423 step 6) and S6-B3455a.

### Q.7 Batch 2 - the admissions (B3139q-r218b; S6-B3423 step 6)

- **The words:** the owner's 'Both, as recommended (Recommended)' (AskUserQuestion, answered 2026-12-01T22:57:42Z) on 'which breadth lines from the 8 holdout reads do you admit to Phase 1B?', and 'Refuse them (Recommended)' on S6-B3455a in the same answers.
- **Admitted** (identity in output_audit/phase_1b_step2_admissions.json; metrics re-derived by scripts/build_phase_1b_roster.py from each read): tema_dema at gold_silver_20d_pct_change >= 0.0367 @ time_stop_10d - GRID-SELECTED-OWNER-RULED / DISCLOSED-RE-READ / ONE-EPISODE-HOLDOUT; rsi_oversold at sector_strongest_rs <= 0.0287 @ time_stop_20d - GRID-SELECTED-OWNER-RULED / FIRST-READ / D3-DEPARTURE-OWNER-RULED / SELECTION-ADJUSTED-P-0.19. Not admitted: m_and_a_target_long, stochrsi_oversold, morning_star.
- **Checks** (output_audit/b3423_admission_checks.json, generator embedded): each line, rebuilt through its read's own loader, reproduces the read's full-period and holdout trade counts (2 of 2); the de-dup bound sits below 0.70 against 16 of 16 admitted strategies for each, and the two lines share 0 entries; both are DUAL-SELF (their own short branch is the mirror); each admission's note carries its chance, episode, own-lift and control figures, every one read from the artifacts.
- **Regime entry:** tema_dema's {bear} entry is UNRULED (runbook 6.3 step 10) - output_audit/b3423_tema_dema_regime_entry_evidence.json puts the line's own trades by regime beside output_audit/b3237_regime_entry_evidence.md; the ruling is the owner's.
- **Ripples:** tema_dema's Table A charter left tighten/ for archive/2026-12-01-tema-dema-admission-table-a/ (README count 13); both admissions carry the ALREADY-NET block of the S6-B3145 precedent; roster deployable total: 7 graded cells + 6 funnel mirrors + 1 dual self-mirrors + 18 Step-2 admissions + 4 admission mirrors = 35 distinct strategies; after costs: 22 of 25 long lines clear all six live gates on current code; the Phase-1B portfolio artifacts regenerated over the 18 admissions once S6-B3461 let the two breadth lines resolve - the equal-weight holdout blend Sharpe 4.831 on 18 lines (was 4.558 on 16), the selected-exit blend over 25 long members 6.411 (was 6.244 over 23), effective N 13.236 (was 12.165); no new read.
- **Waits on:** S6-B3455a's grid rebuilds before any further read here (S6-B3249, S6-B3373), and the owner's regime-entry ruling for tema_dema.

## R. LEVER4 GATE-BUDGET PROGRAMME (four condition-stacked long sides - S6-B1248-LEVER4-GATE-BUDGET)

The runbook's rule is section 4.10; this part records the instance.

### R.1 Census and the slice (B3139q-r72z..r81; owner words 2026-10-19 and 2026-10-20)

- **Census** (scripts/lever4_condition_census.py -> output_audit/b3139_lever4_condition_census.json):
  163 registered long sides, 123 open; open sides by AND legs 1: 9, 2: 43, 3: 49, 4: 10, 5: 6, 6: 4,
  7: 2 - 22 open long sides AND four or more conditions (the original framing's '25' was 22).
- **The slice, option (a), ruled 2026-10-20 ('Approve all recs fable mode be extremely thorough'):**
  the 4 deep stacks that pass all 5 in-sample-evaluable gates at their best in-sample exit
  (output_audit/b1453_phase_1b_roster.json, never its holdout fields) yet project under 100 Step-1
  fires - pivot_r1_breakout 79.0, news_momentum_long 10.4, smc_bos_continuation 9.2,
  orb_stocks_in_play_long 5.0.

### R.2 The knob and the reading (B3139q-r81, r85)

- **The knob:** config.LEVER4_GATE_BUDGET (env JSON, empty by default) and screener._gate_budget - the
  long side fires when at least k of its m legs hold, every mandatory leg required; with no budget each
  requires all m legs in the same order with the same short-circuit. MEASURED production unchanged:
  each strategy's full outputs, hashed over the 52,725 distinct R5 signal dicts, identical before and
  after (fires 1348 / 122 / 578 / 54, 0 errors). k = m-1 multiplies fires 5.5x / 9.5x / 9.4x / 13.9x
  under reading R1 (any m-1 legs) and 4.5x / 8.8x / 8.2x / 11.9x under R2 (the thesis leg mandatory),
  on those dicts - bars where some strategy entered, not a population rate. Pinned by
  test_b1248_lever4_gate_budget_is_the_and_by_default_and_k_of_m_when_set (336 truth-table cases), 9 of
  9 mutations killed.
- **RULED R2 (2026-10-21, 'Approve all recs execute'):** the thesis leg is mandatory -
  pivot_r1_breakout above_r1, news_momentum_long news_sentiment_5d, smc_bos_continuation smc_bos_bullish,
  orb_stocks_in_play_long gap_up_pct.

### R.3 On-ramp and the four Step-1 runs (B3139q-r89..r105b)

- On-ramp R1-R9 done at r89 (S6-B3240); the launch ruled 2026-10-22 ('Addendum Approve all your
  recommendations', on 'launch all four'); specs generated at r103 by make_spec.py
  (fires_at_production 79 / 10 / 9 / 5; depth null 'none' - the budget only admits fires); the
  worktree isolation proved end to end (S6-B3264): the engine from the worktree, the landing commit in
  the main repo, M11 0 missing, 4 of 4.
- **CHAIN DONE 2026-10-23T12:09:46Z**, four landings (the chain log's battery lines and each leg's
  run_heartbeat.json): pivot_r1_breakout 1,084 of 1,084 closed fires with cube rows, 3.9547 h, rank-1
  regime_flip is_ci_lo 0.516 is_sharpe 0.801; news_momentum_long 493, 3.1425 h, breakeven_plus_trail
  0.151 / 0.442; smc_bos_continuation 367, 3.3427 h, breakeven_plus_trail 0.082 / 0.481;
  orb_stocks_in_play_long 348, 3.0761 h, breakeven_plus_trail -0.075 / 0.275. All four under the
  4.5 h cap.

### R.4 The like-for-like Step-1 read (B3139q-r111)

Each budget arm against the PRODUCTION-GATE SUBSET OF ITS OWN CUBE - same engine, window (2024-05-05
to 2025-05-05) and 200 tickers, graded by the same grader (lever4_step1); the subset is the live
production function replayed on each fire's persisted signals (build_table_a.surviving_fires).
Control: the full-cube grade reproduces each landed grid's best cell, 4 of 4
(output_audit/b3139q_lv4_like_for_like_step1_read.json). Best long cell by the in-sample lower bound:

| arm | budget arm | production subset | fire multiple |
|---|---|---|---|
| pivot_r1_breakout | +0.516 (regime_flip, n 789, Sharpe 0.801) | -0.291 (breakeven_plus_trail, n 81, 0.464) | 9.7x |
| news_momentum_long | +0.151 (breakeven_plus_trail, n 493, 0.442) | -0.244 (breakeven_plus_trail, n 58, 0.578) | 8.5x |
| smc_bos_continuation | +0.082 (breakeven_plus_trail, n 228, 0.481) | -0.354 (earnings_blackout, n 47, 0.293) | 4.9x |
| orb_stocks_in_play_long | -0.075 (breakeven_plus_trail, n 348, 0.275) | -0.182 (earnings_blackout, n 72, 0.303) | 4.8x |

RETRACTED from the r111 draft: its baseline graded production on R5 (544 tickers over three in-sample
years against the arms' 200 over one); it called regime_flip degraded on the budget cubes, the reverse
of the measurement (the M7 degraded map is empty there); and it recommended closing three arms at Step
1, a gate Step 1 does not have (B1608).

### R.5 pivot_r1_breakout's Step 2 - one read, FAIL 5 of 6 (B3139q-r121..r136)

- **PRICE RETRACTED (r121):** the r111 row priced a Step-2 arm 'about a day' from bollinger_lower's
  20.762 h run - another strategy's (L964). The arm's own projection by make_spec.step2_sizing: 4.038 h
  x the measured ratios 9.847 to 26.719 = 39.8 to 107.9 h. Re-ruled at the true price 2026-10-27
  ('Approve all recs fable mode', on 'Step 2 at 40-108 h: launch locally now').
- **LANDED 2026-10-29T00:51:48Z** (launched 2026-10-27T16:58:19Z): 7 legs (6 CAP_STOP, 1 COMPLETE),
  31.89 h against the 107.89 h projection; 7,318 closed trades; cube 175,632 rows = 7,318 x 24 exits;
  M11 7,318 of 7,318; spot check 50 of 50; lenses 11, 0 WARN or FAIL. Battery step 2 failed closed -
  lever4_step1 had no Step-2 leg (L974) - built as S6-B3331's leg, with launch_refusals' Step-2 grader
  check S6-B3332.
- **THE READ** (the owner's words 2026-10-29: 'Build the leg, read once (Recommended)' and
  'breakeven_plus_trail, per 2(i) (Recommended)'): in-sample selection breakeven_plus_trail (IS Sharpe
  0.617, ci_lo 0.538, n 4,288); holdout read ONCE - Sharpe 0.642 (ci_lo 0.44), PF 2.156, Sortino 2.87,
  PSR 1.0, win rate 0.32, payoff 4.59, holdout n 1,073 of full-period 5,361 - FAIL, 5 of 6 live gates
  (pooled_sharpe 0.642 against the 1.0 gate). Nothing admitted; the arm's one read is spent. Legs (r136,
  L975): depth - the budget, read once; breadth - not run then, ruled to run (R.6).

### R.6 pivot_r1_breakout's breadth leg (S6-B3335, B3139q-r137..r205b)

- **Ruled (a)** 2026-10-29T12:36:53Z ('Approve all recommendation / Fable mode'). The screen gained
  --cube-dir (r156; test_b3335): the arm's run directory, long leg, in-sample - 4,288 entries, 314
  signals, FDR survivors 94 (time_stop_10d) and 165 (breakeven_plus_trail), 86 consistent in 14
  clusters; the NET re-screen (r157) the same set key for key. 14 representatives: xs_max_anomaly,
  cot_dxy_mmoney_pctile_3y, vix_term_backwardation, atr_pct, po3_accum_range_pct, smc_ob_bullish_active
  (negative), is_monday (negative), days_to_cover (negative), within_pead_window (negative),
  otc_volume_recent, news_uses_polygon_score, atr, monthly_bias_bull (negative), vp_close_above_poc
  (negative) - none one of the arm's four gate legs.
- **T3 WORDS (r205, item 4):** 14 B-rows registered in a NEW SPECS_PHASE0 entry beside the generated
  LEVER4 SPECS entry, which keeps its engine-facing P1 alone; resolved_spec merges the two.
- **GRID (r205b):** breadth_step1_grid --leg long --basis net --cube-dir, 100-permutation null
  (output_audit/b3335_pivot_r1_breakout_lv4_breadth_net_long.json): base in-sample Sharpe 0.225 n
  4,288, 720 trials over 12 of 14 axes (monthly_bias_bull 0.972 and otc_volume_recent 0.954 under the
  coverage floor), null p 0.0099; rank 1 vix_term_backwardation required TRUE @ regime_flip 3.017 n
  676, with 83 pct of its trades in 2025-04 and 2.066 without that month; the best row with no month
  over 30 pct is xs_max_anomaly >= 0.05 @ time_stop_20d 1.062 n 1,703 (0.416 without its top month).
  **Waits on:** the owner's word; any holdout read here is a DISCLOSED-RE-READ.

### R.7 news_momentum_long's and smc_bos_continuation's Step 2 (B3139q-r205..r205e; S6-B3409, S6-B3432)

- **RELEASED** by the owner's word sent 2026-11-05T12:24:51Z, item 5: 'Lift the pause for two engine
  runs' - the r111 rank order, news_momentum_long then smc_bos_continuation, in series. PRICE by
  make_spec.step2_sizing: each arm's own Step-1 elapsed - 3.1425 h and 3.4594 h (the sizing's own read;
  the r105b landing row recorded 3.3427 h for the second from its heartbeat) - times the 6 measured
  Step-2/Step-1 ratios, 7.897 to 26.719: 24.8 to 84.0 h and 27.3 to 92.4 h, 52.1 to 176.4 h in
  series. The decision row stated no price (L1013, the mechanism S6-B3431). Specs by make_spec.py --step
  2: preregistered_exit breakeven_plus_trail for both; breadth leg not_run under S6-B3430.
- **LAUNCHED (r205c)** as one detached chain, task registered 2026-11-05T17:25:52Z; leg 1's gate
  receipt names the worktree at 37ba09e03a2c, 544 tickers, 4 pool workers and 4.5 h legs; first
  heartbeat 17:43:06Z; five launch-path rules kept by hand (S6-B3398).
- **HELD BEFORE THE SECOND RUN (r205d):** on the owner's S6-B3432 (b), sent 2026-11-05T22:06:47Z, and
  the pause sent 22:17:52Z, the chain's interpreter was stopped at 22:20:29Z and its task unregistered
  - the runbook's hold (section 4.5); news_momentum_long's run continues under run_wave and
  smc_bos_continuation's waits on the owner's word. The pause was lifted 2026-11-06T15:02:12Z
  ('Continue fable mode') and the hourly monitor re-armed on the run's heartbeat (r205e).
- **PROGRESS** (run_heartbeat.json): sim-day 676 of 1,003 at 2026-11-06T22:40:16Z, leg 7 (leg 6 hit its 4.5 h cap at 675). On
  2026-11-06 the machine slept about an hour (Kernel-Power 42 / 107; the run's suspended_hours
  1.0037), and around 00:21Z the run paged under memory pressure from other applications - each pool
  worker at 6.4 to 6.9 CPU seconds per 30 s, 1,115 pages a second, 1.13 GB of physical memory free - a
  slowdown, not a stall. **Waits on:** the landing, then S6-B3432's remainder and the one read on the
  owner's word.
- **LANDED AND READ ONCE (r206):** news_momentum_long's Step-2 run landed 2026-11-07 (COMPLETE, 10
  legs) and its holdout was read once - breakeven_plus_trail, Sharpe 0.604 against the 1.0 gate, 5 of
  6 live gates (S6-B1248-LEVER4-GATE-BUDGET's r206 row); depth ran, breadth not run (S6-B3430).
  smc_bos_continuation's run waits on the owner's word.
- **NEWS PRODUCER CHANGED AFTER THE READ (r214, r215; the owner's rulings on S6-B3441, S6-B3440,
  S6-B3445 and S6-B3443):** the word list drops 42 price-move verbs and 'ahead'; a 5+-ticker
  word-list roundup without the ticker in its title and a pure price report carry no sentiment; the
  volume z-score and news_count_5d count 7 dates. The arm's cube and its one read describe the old
  scorer; the breadth leg runs on the next news run on this producer (S6-B3430, DEFERRED), whose
  launch is the owner's word.
- **WINDOW KNOB BUILT, AND THREE MORE CANDIDATES SIZED (r216e; S6-B3442, S6-B3443):** NEWS_WINDOW_DAYS (production 0; levels 1, 2, 3 dates) moves both news fields the gate reads and is news_momentum_long's engine-only P2; measured on the arm's Step-1 universe and window, both news legs pass on production 10.88 pct; 1 date 9.38 pct; 2 dates 11.00 pct; 3 dates 11.22 pct of 52,000 ticker-days; by screen weekday (pct) - production: Mon 11.12, Tue 11.09, Wed 10.79, Thu 10.35, Fri 11.07; 1 date: Mon 8.99, Tue 10.57, Wed 9.06, Thu 9.88, Fri 8.42; 2 dates: Mon 6.81, Tue 12.20, Wed 12.28, Thu 12.03, Fri 11.66; 3 dates: Mon 6.36, Tue 9.87, Wed 13.29, Thu 13.83, Fri 12.74. Structure: a window of N dates ending on a Monday holds 1 weekday where Tuesday to Friday hold up to N, the recency window weighting age 0 to N-1. Priced, not launched: four Step-1 runs (production too: the old cube ran the pre-r214 scorer) at about 3.35 h each (the arm's recorded 12,075 s) and, for a level that ranks, a Step 2 like the arm's 47.5 h. S6-B3443 sized over the 113 recorded buys (74 kept by the current gate): surprise keeps 19, earnings anchoring 11 / 14 / 15 within 5 / 10 / 20 days, joint same-day 37. Band review, every candidate and every run are the owner's word.
