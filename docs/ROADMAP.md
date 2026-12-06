# Completion plan — December 12 review

**Review: Saturday, December 12, 2026, at 10 a.m. Eastern.** Completion remains conditional on the evidence gates. The [current weekly checklist](BEFORE_DECEMBER_12.md) supersedes earlier calendar deadlines; the prior checklists retain the experiment definitions.

## Repository audit — December 6

No new shared submissions were found since December 1. PR #1 is still open at `477ac2a`, with its description and peer review incomplete. Its existing CI passes; on December 1 the original-window results were reproduced and 20 tests passed. No fresh test run is claimed in this submission audit.

Earlier forecast windows, static/online covariance code and results, dashboard, and method-freeze evidence are not visible in shared branches. Unpublished local work may exist. This is a readiness audit, not a claim that no work has been done locally or an approval to merge the open PR.

## This week's sequence

| Deadline | Andrew | Manish | Gate |
|---|---|---|---|
| **Dec 7** | Complete PR description; push static work and result evidence | Push earlier-window/online work; reproduce and review PR #1 | Branch links, actual status and named blockers visible |
| **Dec 8** | Complete static benchmark and combined forecast note; propose freeze | Finish earlier windows/online benchmark; align outputs and cross-check | 15 forecast rows, 103 aligned covariance dates, comparison table, tests and peer reproduction; maintainer decides readiness |
| **Dec 9, conditional** | Run approved frozen final evaluation | Independently reproduce the frozen result | Only after reviewed implementation, tested evaluator and method freeze |
| **Dec 10–11, conditional** | Final report, uncertainty and limitations | Minimal dashboard, reconciled outputs and clean setup | Reviewed release candidate and rehearsed demo |
| **Dec 12** | Explain forecast evidence | Explain covariance/pipeline evidence | Complete release if all gates passed; otherwise an explicitly incomplete prototype with revised dates |

The [December 5 freeze protocol](BEFORE_DECEMBER_5.md#freeze-requirements) is unchanged. If development evidence is incomplete on December 8, keep the test locked and follow the prototype route in the current checklist. Do not silently drop `precise`, independent reproduction or final-evaluation safeguards to meet the calendar.

Use separate branches and reciprocal PR reviews. The maintainer approves merges and the freeze. Keep chat transcripts out of the repo; record methods, results, contribution and verification evidence in concise PRs and reports.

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
