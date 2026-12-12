# Completion plan — development review December 15

Current work: [December 15 checklist](BEFORE_DECEMBER_15.md). The December 12 release gate was not met in the shared repository. December 15 is the submission and completion-assessment date. Use the [submission brief](SUBMISSION.md) for write-up, poster proposal and recognition requirements. Final evaluation remains locked pending the missing comparisons and method review.

## Repository audit — December 12

| Item | Verified status | Next action |
|---|---|---|
| Original-window feature comparison | PR #1 at `9866715`; description completed; full branch suite passes 20 tests | Manish reproduces/reviews; maintainer handles merge |
| Static covariance | PR #2 at `623435d`; 20 tests pass with PYTHONPATH; 103-date real result reproduced | Andrew fixes isolated test import order; Manish reproduces; maintainer reviews |
| Earlier-window comparison | No published results found | Manish pushes both fixed-window tables |
| Online covariance | No shared implementation/results found | Manish builds/verifies precise estimate against Andrew's benchmark |
| Combined report/dashboard/freeze | Not present | Build only from completed, reviewed outputs; do not score final targets |

Static variance: 0.000139487546251; validation MAE against the squared basket-return proxy: 0.000179972265052. See [verification details](VALIDATION.md). Tests were run on separate branches; an integrated result is still required. Unpublished local work may exist.

## Next handoff

- **By December 14:** Andrew updates the covariance test and shares the output contract; Manish pushes earlier-window work and an online smoke test or precise blocker, and reviews both PRs.
- **By December 15, 10 a.m. Eastern:** deliver the 15-row forecast table, 103 aligned covariance dates, two-method error table, chart and cross-reproduction evidence. Prioritize the missing methods over dashboard polish.
- **At that review:** decide whether the methods are ready for the report/dashboard and freeze stage. Assess whether the submitted work is a completed research project or a reproducible methods prototype; do not open the test set merely to meet the deadline.

The [method-freeze requirements](BEFORE_DECEMBER_5.md#freeze-requirements) are unchanged. Separate branches and reciprocal review remain required; the maintainer approves merges and final scoring. This audit does not approve or merge either PR.

## Research choices

| Perspective | Consequence for this project |
|---|---|
| Statistical | Keep zero and persistence baselines. Report failed hypotheses. Use several earlier time windows to check stability; never recycle the reserved test set. |
| Financial | The source calendar and market-close alignment are imperfect. Delay predictors, discuss uncertainty, and avoid converting forecast scores into P&L. |
| Engineering | Keep the download small and the pipeline reproducible. Tests, hashes, consistent outputs and an independent rerun matter more here than cloud infrastructure. |
| Usability | A reviewer should be able to compare models, inspect changing correlations and trace a number to its run. Build those three views before polishing the interface. |
| Career preparation | Demonstrate the reasoning behind a model, not just that a library ran. Keep examples of code review, a failed experiment and a corrected data assumption. See SOURCES.md for the employer evidence behind these choices. |

## Scope limits

Use one feature ablation and one online covariance estimator. Keep a CPU workflow and the existing dependencies until a new requirement is justified. Deep networks, LLM explanations, live trading and deployment are outside the remaining project scope. SQL is useful in broader analytics work, but this small single-table study does not justify adding a database solely for a résumé keyword.

The dataset is adequate for learning and a modest research demonstration. A later extension should use a larger, independently licensed dataset and a new untouched period; a short study on 536 rows cannot establish general market predictability.

## Finished work

Deliver a 2–3 page report, a five-minute demonstration and the code to reproduce both. The dashboard needs three views: baseline/error comparison, static/online covariance, and data/run provenance. Display dates, sample counts and whether a value is training, validation or final-test evidence.

Before release, check that tests pass, another person can reproduce the outputs, every figure agrees with the saved computations, data attribution is present, and each contribution is recorded. A negative result is acceptable if the question and evidence are clear.
