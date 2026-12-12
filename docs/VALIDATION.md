# Verification record

## December 12 — new submitted work verified

PR #1 (`9866715`) now contains its findings, reproduction commands and environment details. PR #2 (`623435d`) adds the static covariance baseline. Both remain open with successful CI and no recorded peer reviews.

In isolated checkouts, each branch's full suite passed 20 tests with `PYTHONPATH=src`. These are separate branch runs, not evidence that both PRs have been integrated. PR #2's real-data runner reproduced 103 validation observations, static variance `0.000139487546251`, and MAE against squared basket return `0.000179972265052`. Initialization used 308 observations from 2009-02-03 through 2010-04-22. The final test remained unscored.

One test-portability issue remains: running only `test_portfolio_risk.py` without `PYTHONPATH` fails with `ModuleNotFoundError` because it imports `portfolio_risk` before adding `src` to `sys.path`. The full suite can mask this through test import order. Move path setup before that import and rerun isolated/full tests before approval.

PR #2 exports `basket_return_squared`; earlier checklists call the same proxy `squared_basket_return`. Agree one name or explicitly map it before joining the online output. No earlier-window results, online covariance, combined risk comparison, dashboard or approved freeze were found on shared branches. This is targeted reproduction and readiness verification, not a full code-review approval.

## December 6 — submission status

Rechecked remote branches and PR #1. The submitted head remains `477ac2a`; main contains documentation updates, not additional student implementations. No new shared results, reviews or covariance/dashboard/freeze artifacts were found. Existing CI remains successful. December 1 test and real-data reproduction results below still refer to that same PR head; tests were not rerun for this documentation-only update. Unpublished local progress is unknown.

## December 1 — submitted feature-comparison branch

Audited PR #1 at commit `477ac2a16b7e60ff5174c0e09d4ce2b47bb44ea8` in an isolated temporary checkout, without modifying the student's branch. All 20 tests passed. Both real-data commands reproduced the reported original-window ridge metrics on 103 validation observations:

| Features | RMSE (rounded) | Zero-mean R² (rounded) |
|---|---:|---:|
| Lag-only | 0.015498 | -0.065935 |
| Lags + rolling | 0.015595 | -0.079350 |

The final period was not scored. PR #1 remains unmerged, with an empty description template and no recorded peer review. Passing these checks supports the submitted original-window result; it is not a full approval of all code or methods. Earlier-window, covariance, dashboard and freeze deliverables were not found on the shared branches. Local unpublished work may exist.

## November 3 — starter verification


The primary workflow uses the openly licensed UCI Istanbul Stock Exchange dataset. Jane Street competition data is not used.

## Passed

- Official real-data download using `scripts/fetch_data.py`: 64,063 bytes and 536 rows.
- Exact student command sequence: download, inspect, prepare, baseline run; provenance and input hashes recorded.
- Real baseline run repeated with identical metric outputs. Details, dates, versions, attribution and limitations: [REAL_DATA_VERIFICATION.md](REAL_DATA_VERIFICATION.md).
- 17 forecasting tests passed on Python 3.11 with no skips, covering metrics, source dates, download validation, lag/window causality, split boundaries, training isolation, withheld-test isolation, missing data and changed-input rejection.
- Four revised notebooks executed in actual Jupyter kernels; synthetic outputs clearly labeled.
- Python compilation, active Markdown links, backlog structure and diff-whitespace checks passed.
- The active test suite covers this forecasting project. Previous portfolio exercises and their separate CI step have been removed.

No new required dependency was added. No lint/type-check tooling is configured; compilation is not claimed as a type-checker run. Hosted CI verifies code and notebooks without requiring a live data endpoint.

## Not yet completed

`precise` monitor integration, feature ablations, uncertainty analysis, final test scoring, interactive dashboard and a student-independent reproduction are still project work. This is a real-data forecast checkpoint, not a completed trading backtest. The final 103 observations remain unscored; see the source-inspection disclosure in the real-data report.

The historical dataset is short and lacks fully documented point-in-time availability and cross-market calendar alignment. No trading-profit, current-market or broad generalization claim is supported.
