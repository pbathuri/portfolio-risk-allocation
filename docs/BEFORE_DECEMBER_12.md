# December 12 review — development prototype

**Updated December 12:** Andrew has completed the PR #1 description and submitted a reproducible static covariance baseline in PR #2. Earlier-window and online covariance results are still not shared. The release gate is not met; use this review to present the verified development prototype. Continue with the [December 15 checklist](BEFORE_DECEMBER_15.md). The schedule below is retained as the prior plan, not a new claim that its deadlines were met.

**Original review: Saturday, December 12, 2026, 10 a.m. Eastern.** December 12 remains the target for completion, but the current shared evidence does not yet satisfy the release requirements. This week's first step is to publish and verify the missing work, not open the final test.

## December 6 audit

No new shared commits, branches, results or reviews were found since December 1. Andrew's [PR #1](https://github.com/pbathuri/portfolio-risk-allocation/pull/1) remains open at `477ac2a`; its description is an empty template and no peer review is recorded. Its existing CI passes. The December 1 audit reproduced the original-window results and passed all 20 tests; these are earlier verification results, not a new test run today.

Earlier-window tables, covariance implementation/results, the dashboard and an approved method freeze are still not visible in the shared repository. If they are complete locally, push them rather than repeating them. The final-test gate remains closed.

## Monday, December 7 — publish the actual state

- [ ] **Andrew:** Complete PR #1's description and environment details. Push static-covariance code and outputs/summary evidence on a separate branch or draft PR. State exactly what runs and what remains unfinished.
- [ ] **Manish:** Push the Earlier 1/Earlier 2 and online-covariance work, including partial work if blocked. Share the command and error for any failing step. Reproduce Andrew's original-window run and leave a substantive review.
- [ ] **Both:** Share branch/PR links, current results, remaining tasks and realistic availability. Agree on who will resolve each blocker. If there is no implementation yet, say so directly; do not fill missing result rows with estimates.

Use [learning-guide lessons 2–4](LEARNING_GUIDE.md#2-compare-models-fairly) for the pending experiments. The earlier checklists remain the technical specifications; this page sets the current order and deadlines.

## Tuesday, December 8 — development results and readiness decision

### Andrew

- [ ] Complete the static covariance benchmark and its hand-calculation/numerical tests, following the [shared covariance contract](BEFORE_NOVEMBER_21.md).
- [ ] Consolidate all three forecast windows into the 15-row table specified in the [November 28 checklist](BEFORE_NOVEMBER_28.md). Include zero, training mean, persistence and both ridge feature sets. Recommend a configuration using all development evidence, not just the best window.
- [ ] Own `docs/results/week2.md`: the forecast table, static/online MAE comparison, one chart, interpretation, attribution and reproduction commands. Clearly list any missing result.

### Manish

- [ ] Complete both earlier-window comparisons using the fixed dates and alpha=1. Refit preprocessing on each training window; reuse the reviewed feature-selection implementation.
- [ ] Complete the actual `precise` integration at rate 0.05 and record the estimator/version. Test score-before-update ordering and exactly-once updates.
- [ ] Join static and online outputs on all 103 original validation dates. Verify identical source hash, series order, weights, initialization history and units; do not silently drop mismatched dates.
- [ ] Review Andrew's result note; Andrew independently reproduces an online result. Record both checks in the PRs.

### Decision with the maintainer

Proceed to final evaluation only when the development comparisons, peer reproduction, reviewed code, tested opt-in final evaluator and method freeze are complete. Use the unchanged [December 5 freeze protocol](BEFORE_DECEMBER_5.md#freeze-requirements). A green CI badge alone does not meet this gate.

If that evidence is not ready by December 8, use **the prototype route below** for December 12 and agree a revised release date. Do not compress review and final scoring into the last evening to claim completion.

## Release route — only after approval

- [ ] **By December 9, Andrew:** Run the frozen final evaluation and predeclared paired block-bootstrap comparisons. Save configuration/source hashes, commit, environment, counts and metrics. Keep every baseline in the report, regardless of rank. No parameter search after seeing results.
- [ ] **By December 9, Manish:** Reproduce the identical frozen run with documented numerical tolerances. Investigate discrepancies without choosing settings to improve the test score.
- [ ] **By December 10, Andrew:** Finish the 2–3 page report and `docs/results/final.md`, including development findings, final results, uncertainty and limitations.
- [ ] **By December 10, Manish:** Finish a minimal local dashboard using saved outputs: forecast comparisons, covariance comparisons and provenance. Reconcile three displayed values and test the setup from a clean checkout. Mark development versus final evidence clearly.
- [ ] **By December 11, both:** Resolve review comments, verify green CI, check attribution and rehearse a five-minute joint demonstration. Record each person's implementation, review and reproduction contributions.

The original [release requirements](ROADMAP.md#finished-work) still apply. A method bug requires a versioned correction and disclosed rerun; it is not permission to retune.

## Prototype route — if the freeze is not ready

- [ ] **Andrew:** Prepare a short report of the verified original-window comparison, plus any additional reviewed results. Explain the negative finding and what it does and does not show.
- [ ] **Manish:** Demonstrate the reproducible data/feature pipeline and any verified earlier-window or covariance work. Use explicitly labeled synthetic data to explain an unfinished method, not to stand in for a real result.
- [ ] **Both:** Present the current working code, evidence links, outstanding tasks, named owners and proposed completion dates. Label absent dashboard, covariance or final results as incomplete.

A prototype presentation is useful progress but is not the completed research release. Keep September 23, 2010–February 22, 2011 unscored until the method freeze is approved. Hosting, extra models and visual polish are the first things to defer.
