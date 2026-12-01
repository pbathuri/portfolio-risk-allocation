# Before Saturday, December 5 — finish and verify the development results

**Due: December 5, 2026, 10 a.m. Eastern. Updated after the December 1 repository audit.** The first priority is the unfinished forecast and covariance comparison. Dashboard and final-evaluation preparation follow only when those results are reviewable. Keep the final 103 observations unscored.

## What is verified, and what is still missing

Andrew's [PR #1](https://github.com/pbathuri/portfolio-risk-allocation/pull/1), head `477ac2a`, remains open. On December 1, all 20 tests passed in an isolated checkout and both original-window ridge scores reproduced: RMSE 0.015498 for lag-only and 0.015595 with rolling features. The PR body is still an empty template and no peer review is recorded.

No new shared commits were found since the previous audit. Earlier-window results, covariance code/results, the dashboard and a freeze document are not visible on the shared branches. This does not tell us what is finished locally: push existing work first instead of redoing it. See [VALIDATION.md](VALIDATION.md) for the verification limits.

## By Wednesday, December 2 — make the work reviewable

- [ ] **Andrew:** Fill in PR #1 with commands, results, test evidence and limitations. Correct the Python-version and commit placeholders in the checkpoint note. Push any local static-covariance work on a separate branch and link it.
- [ ] **Manish:** Push your current earlier-window and online-covariance work, even if it needs a draft PR. If nothing runs yet, share the smallest failing example, error and next step. Review Andrew's PR by reproducing the original-window results and recording what matched.
- [ ] **Both:** Agree on file ownership and a common base commit. Andrew owns the static estimate and combined result note; Manish owns the earlier windows and online estimate. Ask the maintainer to merge reviewed changes; do not assume PR #1 is already on main.

## Andrew — static benchmark and forecast summary

Start with [lessons 2–3](LEARNING_GUIDE.md#2-compare-models-fairly). Hand-check the metric and two-series covariance before implementing the real calculation.

- [ ] Complete the fixed sample-covariance benchmark (`ddof=1`) using the [November 21 timing contract](BEFORE_NOVEMBER_21.md). Export one variance estimate for each of the 103 original validation dates; do not fit on the validation outcomes.
- [ ] Test the hand calculation, matrix dimensions/symmetry, finite values and nonnegative basket variance within a stated tolerance. Record series order, weights, source hash and initialization dates.
- [ ] Combine your original-window results with Manish's Earlier 1 and Earlier 2 tables. The result should have 15 rows: five model/feature configurations per window. Recommend a forecast specification using all three windows; mark it provisional if any window is missing.
- [ ] Own `docs/results/week2.md`: the forecast table, static/online error table, one chart, interpretation, commands and attribution. Include unfavorable results and explicitly list anything unfinished.

## Manish — earlier windows and online covariance

Start with [lessons 2 and 4](LEARNING_GUIDE.md#2-compare-models-fairly). Trace the training/validation boundaries and online update timeline before running the comparisons.

- [ ] Finish Earlier 1 and Earlier 2 using the [November 14 dates](BEFORE_NOVEMBER_14.md), both ridge variants and the three baselines. Keep alpha=1, identical scoring rows and training-only preprocessing. Reuse Andrew's feature switch, rather than creating a competing implementation.
- [ ] Complete one actual `precise` exponentially weighted covariance integration with fixed update rate 0.05. Record the installed version, estimator and parameter meaning. Verify a synthetic example first.
- [ ] Produce online estimates on the same 103 dates as Andrew. Test that rows t−1 and t cannot affect the variance saved for t and that every eligible row updates the state exactly once. Use the shared initialization history and weights without retuning.
- [ ] Review Andrew's combined note and independently reproduce one of his static estimates. Andrew should similarly reproduce one of your online estimates.

## By Friday, December 4 — join the evidence

- [ ] One-to-one join the daily outputs on date: `date`, `static_variance`, `online_variance`, `squared_basket_return`. Expect 103 unique validation dates. Explain any missing row; do not silently drop it.
- [ ] Submit a two-row error table with static/online MAE against the same squared basket-return proxy, counts and dates. This noisy variance proxy is not a measure of trading profit.
- [ ] Push PRs with passing tests, commands and peer reproduction notes. Keep generated daily files under `outputs/week2/`; commit the attributed summary. A branch link with evidence is the handoff, not a verbal completion claim.

## Only after the comparisons are complete

Use [lessons 5–6](LEARNING_GUIDE.md#5-make-a-chart-someone-else-can-check).

**Andrew:** draft the 2–3 page report and `docs/results/freeze.md`. List selected features, baselines, settings, covariance/version/rate, preprocessing, timing, metrics and all development experiments. Implement and test any final-evaluation entry point on synthetic/development data only; default runs must still withhold the final test.

**Manish:** build a minimal local dashboard from saved development outputs: forecast comparison, covariance comparison and run provenance. Reconcile three displayed values against the tables. Controls must not refit models or read final targets. Review Andrew's evaluator and freeze proposal.

A draft report can describe the question and methods while experiments are pending, but its findings and the dashboard must not invent missing results.

## Freeze requirements

The maintainer must approve the freeze PR before either person runs the final test. Both must agree on this final protocol in advance:

- Test period stays September 23, 2010–February 22, 2011, 103 observations. No additional model families or parameter searches.
- After selecting the configuration on development data, refit forecasting preprocessing/model and training-mean baseline on the 412 post-warm-up development observations. Predictor values for each test row still use only t−2 or earlier.
- Reinitialize both covariance estimators on the same history beginning February 3, 2009 and ending two observed rows before the first test row. Static covariance stays fixed; the online estimator follows the score-before-update contract. Freeze this initialization policy rather than choosing it from test results.
- Forecast metrics: RMSE and zero-mean R² with equal weights. Risk metric: MAE against the squared equal-weight basket-return proxy. Do not combine these different objectives into one score.
- Uncertainty: paired moving-block bootstrap of per-observation loss differences, block length 5, 200 resamples, seed 42, with a percentile 95% interval. For forecasting compare squared error with zero; for covariance compare online versus static absolute errors. Sample the same blocks for both methods, truncate each replicate to the original length, and state that the short correlated sample limits precision. Any extra sensitivity analysis must be specified before scoring.
- Independent reproduction may rerun identical frozen code; it must not select different settings. Bug fixes require a new commit, an explanation and a disclosed rerun.

## Saturday decision

Bring the result links and a two-minute explanation each: what you ran, what you learned and what is blocked. If the comparisons, peer checks, tested evaluator and freeze document are complete, the maintainer can approve the freeze and the [December 12 release plan](BEFORE_DECEMBER_12.md) can proceed.

If those prerequisites are incomplete, keep final scoring locked and agree a narrower prototype presentation or a revised release date. December 12 remains the target, not a reason to skip validation. Dashboard polish, hosting and extra models are the first things to defer.
