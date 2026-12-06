# Verification record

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
