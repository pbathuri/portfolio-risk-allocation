# Before Saturday, December 19 — finish the paired comparison

**Due: December 19, 2026, 10 a.m. Eastern.** This is the next development review. The project is not yet ready for final-test evaluation. Use [lessons 2–4](LEARNING_GUIDE.md#2-compare-models-fairly) alongside the tasks below.

## Completed work to build on

Andrew has updated [PR #1](https://github.com/pbathuri/portfolio-risk-allocation/pull/1) with the original-window findings and opened [PR #2](https://github.com/pbathuri/portfolio-risk-allocation/pull/2) for static covariance. Both branches pass their full 20-test suites with `PYTHONPATH=src`. The static runner was independently reproduced on December 12: 103 validation dates, variance 0.000139487546251 and MAE 0.000179972265052. Both PRs are still awaiting peer review and merge; do not redo this work.

Earlier-window and online covariance results have not been found in the shared repository. If completed locally, publish them first.

## Andrew — make the benchmark ready for reuse

- [ ] Fix `tests/test_portfolio_risk.py`: put `src` path setup before importing `portfolio_risk`. Verify that the covariance test file runs independently without relying on another test's imports. Rerun both the isolated tests and full suite; update PR #2 with the commands.
- [ ] Add a runner-level test that changes validation/future returns and confirms the fixed covariance prediction and initialization boundary do not change. The observed squared-return proxy may change; the prediction must not. Keep the final test unscored.
- [ ] Give Manish the static CSV schema and manifest: initialization dates/count, source hash, series order, weights and scoring dates. Your runner currently exports `basket_return_squared`; earlier instructions use `squared_basket_return`. Agree one name or an explicit rename, not two separate calculations of the proxy.
- [ ] Address Manish's review comments. After maintainer-approved integration, run the combined suite and verify the original forecast scores and static benchmark are preserved. Passing 20 tests on each separate branch does not prove integration.
- [ ] Own `docs/results/week2.md`: consolidate Manish's earlier-window results into the 15-row forecast table and add the paired risk comparison once available. Recommend a forecast specification using all development windows, or mark the recommendation provisional if evidence is missing.

## Manish — review, publish, and complete the online side

- [ ] Reproduce PR #1's original-window results and PR #2's static benchmark, then leave reviews stating what you ran and whether the values matched. Work from the relevant branch; these features are not yet merged into main.
- [ ] Push Earlier 1 and Earlier 2 using the [November 14 dates](BEFORE_NOVEMBER_14.md): two ridge feature sets and zero/mean/persistence baselines, alpha=1, preprocessing refitted per training window. Share results even if negative.
- [ ] Implement the actual `precise` exponentially weighted covariance estimator at rate 0.05. Record its version, estimator and parameter meaning. First test a small synthetic stream; then use the [November 21 timing contract](BEFORE_NOVEMBER_21.md) and Andrew's manifest.
- [ ] Verify score-before-update, exactly-once ingestion, finite/symmetric covariance and nonnegative basket variance within tolerance. Changing row t−1 or t must not change the prediction saved for t.
- [ ] Produce 103 online estimates for April 27–September 22, 2010. Keep equal weights of 1/9 in the source column order and do not annualize or tune the update rate.

## Shared evidence due Saturday

- [ ] **Forecast table:** 15 rows across Original, Earlier 1 and Earlier 2, with dates/counts, RMSE and zero-mean R² for all five configurations.
- [ ] **Daily risk table:** 103 unique dates with static variance, online variance and the same squared basket-return proxy. Join one-to-one and explain exclusions rather than silently discarding mismatches.
- [ ] **Risk summary:** two rows, static and online MAE against that proxy, with date range and sample count. Add one chart and discuss a period where the estimates diverge. The proxy is noisy and does not measure trading profit.
- [ ] **Reproduction:** each person reruns one result from the other; PRs contain commands, environment, tests and discrepancies. Local daily outputs stay under `outputs/week2/`; commit the attributed result note.

By **Wednesday, December 16**, share branch links and blockers. If holiday availability is limited, agree a smaller handoff early, with explicit unfinished items. Do not replace a missing library integration with an unlabeled approximation or invent result rows.

## Decision at the review

When the development results and reviews are complete, move to the dashboard/report and [method freeze](BEFORE_DECEMBER_5.md#freeze-requirements). Choose a final release date then. Until the freeze is approved, keep September 23, 2010–February 22, 2011 unscored. December 19 is a checkpoint, not permission to bypass this requirement.
