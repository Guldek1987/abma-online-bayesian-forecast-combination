# Pre-registration amendment: panel-adapted arm B on the M5 sealed panel

Written 2026-11-02 11:25 Almaty (06:25 UTC), before any search of arm B was run and before any read of the sealed M5 outcomes (`Artifacts/Replication_M5_20261102/Manifests/target_access.json`: locked weeks 265–276 and external outcomes not accessed). This file is hashed by the arm-B notebooks; the main pre-registration (`Docs/abma_preregistration.md`, section "Count-law decision layer and the M5 sealed panel") is unchanged and remains binding for arm A. A pointer to this file is added to the main pre-registration after the arm-A development notebook (NB05) has finished, because NB03–NB05 hash that document at their start and verify it at their end.

## 1. Why a second arm

The frozen model (arm A) carries the discounts, tempering and gate thresholds selected on daily Rossmann data in 2026-10/11 and applied unchanged, with the count law, to weekly panels. The exposed UCI second scoring (2026-11-01, count law) showed two structural problems that do not depend on the sealed M5 outcomes: (i) the weight discount 0.999 per observation, chosen for daily data, gives the weekly weights a memory of about a thousand weeks, so they track the long-run log score rather than the current best agent (the best single agent carried a mean weight of 0.001 while the historical profile and the random forest dominated); (ii) the log predictive mass rewards calibrated spread, whereas the target loss is the positive-target relative error. Arm B adapts the online layer to the weekly panel on the M5 development weeks only, by the fixed procedure below, and is frozen before the single sealed read, in which both arms are scored.

## 2. What arm B may change (engine `Tools/rebuild_20261031/engine_b.py`, function `abma_run_b`; with default options it reproduces `abma_run` of `engine.py` bitwise, which the development notebook checks)

1. **Weight discount** `disc_w` on the weekly scale.
2. **Weight scope** `weight_mode`: chain-wide (`global`, arm A) or series-specific with shrinkage to the chain (`context`, shrinkage `store_shrink`).
3. **Weight criterion** `score`: the discounted log predictive mass of the observed count (`logmass`, arm A); a generalised-Bayes (Gibbs) criterion, the discounted relative squared error of each agent's point forecast on positive targets, clipped at 4 (`gibbs`, temperature `eta_g`); or their product (`product`, tempering `eta` on the log mass and `eta_g` on the loss).
4. **Best-agent guard** `guard`: per series, the discounted relative squared loss of the unguarded mixture action is compared with that of the leading active agent (lowest discounted loss, at least `guard_min` = 4 positive labels); when the mixture's loss exceeds the leader's by more than the margin `guard`, the action for that series is the leader's own count-law Bayes action, otherwise the mixture action. `guard = None` is arm A.
5. **Tempering** `eta` of the log mass.

Not changed: the count-law constants (257 quantiles, discount 0.98, smoothing 0.5), the persistent gate (gate_loss relative, gate_p 0.8, disc_beta 0.9, theta0 0.5, min_active 3), reactivation, the variance state (disc_var 0.98), the interval scale (pi_scale 0.90), the agents, the controls (`Configs/m5_frozen_controls.json` of NB05), the two-week label delay, the metrics and the acceptance thresholds.

## 3. Search procedure (M5 NB05, Sections 11–18, `Artifacts/Replication_M5_20261102/Notebooks/05_frozen_model_development_controls_and_ablations.ipynb`)

Coordinate search in the fixed order below on the development stream of NB05 (online state flat at W245, warm-up W245–W248, scored blocks F2 = W249–W251 and D = W253–W263, the same agents and agent forecasts as arm A). Selection criterion at every stage: lowest pooled positive-target RMSPE on the scored blocks; a candidate must improve the incumbent by more than 1 × 10⁻⁴ to replace it, so ties keep the simpler (arm-A) value. Each stage starts from the incumbent of the previous stages.

1. `disc_w` ∈ {0.999 (A), 0.98, 0.95, 0.90}.
2. `weight_mode` ∈ {global (A), context with store_shrink 10, context with store_shrink 30}.
3. `score` ∈ {logmass (A); gibbs with eta_g ∈ {1, 3, 10}; product with eta 0.5 and eta_g ∈ {1, 3}}.
4. `guard` ∈ {None (A), 0.0, 0.05, 0.15}.
5. `eta` ∈ {0.5 (A), 1.0, 2.0}, only if the selected score uses the log mass.

At most 16 candidate runs besides arm A. Every trial is recorded (`all_trials.csv`). The selected configuration is run with the four protected ablations of the main chain (no Bayes action, uniform weights, no persistent gate, no reactivation) and with the arm-B components switched back to arm A one at a time (score → logmass, guard → None, weight_mode → global, disc_w → 0.999, as applicable); paired series-cluster bootstrap (2,000 replicates), Holm within the mechanism family and over all comparators. The development numbers of arm B are optimistic because the same blocks served the selection; they are reported as such. The binding component rule of 2026-10-31 (the full model must beat the ablations without the Bayes action and without the adaptive weights, both significantly) is checked and reported; arm B is frozen as selected whatever the outcome, and the sealed read decides.

Freeze: `Artifacts/Replication_M5_20261102/Configs/m5_frozen_b.json` (configuration, engine hashes, selected stage values, development scores of every comparator, run id), written by NB05 (Sections 11–18) before NB06.

## 4. Scoring in the single sealed read (NB06, rebuilt before the run to score both arms; no sealed outcome is read before the rebuilt NB06 runs)

The same read, the same rows, the same controls. Arm B is scored on the core weeks 265–276 and on the external series with its own paired family (arm B against every comparator, Holm over the family) and enters arm A's family as a comparator. Reported for arm B: the point board, the paired tests, the development replay check, the external board, the protected ablations on the sealed weeks, the arm-B component ablations on the sealed weeks, the count-law mixture interval with the frozen scale, the online-layer time on the full stream.

## 5. Expectations for arm B (reported whatever the outcome)

- **M1-B.** Arm B has the lowest positive-target RMSPE of every baseline, network, control and of arm A on the sealed core weeks, each comparator significantly worse (series-cluster bootstrap, Holm over its family).
- **M2-B.** Each protected mechanism is significantly useful for arm B on the sealed weeks.
- **M3-B.** All-row RMSE and MAE within 5% of the best-primary competitor, zero-target MAE within 0.1, 90% coverage within 0.03.
- **M4-B.** The external series rank arm B first.
- **M6-B (adaptation).** Arm B is significantly better than arm A on the sealed core weeks; otherwise the panel-specific adaptation has no demonstrated value and the paper reports arm A as the model.

The two arms double the number of model variants in the read; this is disclosed, both results are reported, and no third configuration is scored on the sealed weeks.

## 6. Deviation recorded before any sealed read (2026-11-02 13:55 Almaty)

By the author's decision, the network baselines of the M5 chain are restricted to the MLP and the ResNet; the attention-based tabular network of the original design (item 4 of the main pre-registration) is not trained on this panel for reasons of compute budget (its estimated training time on the available hardware exceeded 15 hours) and may be added if requested in review. The decision was taken while NB04 was running, before NB05 or any sealed outcome existed; NB04 is re-run from a clean kernel with the two families, and arms A and B use the resulting twelve agents. The main-chain freeze was re-derived with the same restriction (fourteen agents) before the M5 NB05 run.
