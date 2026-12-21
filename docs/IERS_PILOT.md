# IERS historical benchmark pilot — 2025 issues

Executed 2026-12-21, v0.4.0. First empirical **benchmark of existing forecasts**, not an empirical EEMB forecast. The aim is to establish a reproducible reference and data pipeline before fitting a source-resolved mass–energy model.

## Input and selection

- IERS Bulletin A Volume XXXVIII issues 001, 005, ... 049, every fourth issue starting 2 January and ending 4 December 2025 (13 origins, selected by calendar schedule, not by error).
- IERS/USNO finals2000A.all as retrieved 2026-12-21. Use *only* its final Bulletin B x, y and UT1−UTC columns 135–165, not the rapid or predicted A columns. The file is a later reference vintage used only for scoring, never for initial conditions.
- Source paths, retrieval date, sizes, and SHA-256 digests are recorded in [source register](../data/iers_2025_sources.csv). Original files are provider material, not relicensed under the project MIT license. Bulletin A states public-release unlimited distribution. Selected numerical pairs and aggregate metrics are reproduced with attribution. Raw bulk snapshots are not mirrored; mutable reference files may change, in which case hashes identify the difference. Saved numerical pairs permit independent score reproduction.
- The [IERS archive](https://datacenter.iers.org/availableVersions.php?id=6), [USNO Bulletin A description](https://maia.usno.navy.mil/products/bulletin-a), and [fixed-width format specification](https://maia.usno.navy.mil/ser7/readme.finals2000A) specify source and format.

## Method

The issue-date origin is the UTC calendar date printed in the archived issue; exact issuance timestamps are not retrieved. For each issue compare the published predictions of x, y, UT1−UTC at issue date + 1, 3, 7, 14 and 30 calendar days with an unskilled persistence prediction (hold the last quick-look value actually printed in the same issue). The last rapid estimate can refer to the issue date itself: its availability is evidenced by the issue, not inferred from a later file. Targets are strictly after the issue date. This is a separate archive-aware adapter, not a bypass of the generic strict-as-of-date evaluator; no candidate training input is used. Calendar/MJD alignment, final reference presence, finite values, duplicates and complete matched cases are checked. The pilot has 195 matched scalar pairs (13 origins × 5 horizons × 3 outputs) and zero requested missing pairs. These scalar pairs are correlated, not 195 independent forecasts.

Report MAE, RMSE, signed bias, and skill = 1 − MAE_IERS_A/MAE_persistence. Units: UT1−UTC seconds and terrestrial pole coordinates arcseconds. The UT1 comparison here is across a period without leap-second changes. Future cohorts crossing a leap second need a continuous-timescale adaptation. LOD is not included because this Bulletin A table does not supply direct LOD predictions; neither interpolation nor the separate rapid LOD column serves as an independent LOD forecast.

## Observed pilot results

Every one of 15 quantity/horizon groups shows positive IERS-A MAE skill relative to persistence. On seven-day forecasts:

| Quantity | Persistence MAE | IERS-A MAE | Relative reduction |
|---|---:|---:|---:|
| UT1−UTC | 3.248 ms | 0.238 ms | 92.7% |
| Pole x | 7.334 mas | 2.327 mas | 68.3% |
| Pole y | 5.539 mas | 1.293 mas | 76.7% |

Here mas = milliarcseconds. These are sample estimates over 13 issue dates per horizon, not operational performance guarantees, significance claims or validation of EEMB. Full data: [pairs](../data/iers_2025_pairs.csv), [scores](../data/iers_2025_scores.csv). There are no independent confidence intervals yet and overlapping horizons may correlate errors; the sample cannot establish universal performance. This cohort is now exploratory and cannot be reused as a blind test after candidate design.

## Reproduce

Download each source from the recorded URL into an external raw-data directory and verify SHA-256 against the source register; if a digest differs, preserve the new snapshot separately and do not silently substitute it. Then:

    python3 -m src.iers_benchmark /path/to/verified/raw /path/to/output
    python3 -m unittest discover -s tests -v

The tests use synthetic parser fixtures and recompute published metrics directly from the saved numerical pairs. They do not download data or verify external provider authenticity. The locally executed pipeline parsed all downloaded issues, and final B matches were present for all targets.

## Next milestone

Acquire and align archived atmosphere/ocean/hydrology EAM forecasts with real-time availability, and reconstruct a physics-aware comparator. Fit only on pre-issue data, lock a separate cohort before fitting or model choices, then evaluate incremental EEMB indirect and direct terms with matched archived operational baselines, block-aware uncertainty and independent review. This pilot establishes what the candidate must beat; no EEMB prediction or improvement is claimed.
