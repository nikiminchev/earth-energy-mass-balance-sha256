# Forecasting Earth's dynamics from spatial–temporal mass–energy balance

Version 0.3.0, research direction approved 2026-12-21. This is a forecast development and evaluation protocol, not an operational forecast or a demonstrated improvement over existing methods.

## Hypothesis and prior art

Predicting Earth's orientation already uses mass and motion terms from atmosphere, oceans, hydrology and sea-level dynamics. IERS Bulletin A provides operational predictions of polar motion and UT1−UTC; effective angular momentum (EAM) forecasts and EOP prediction comparison campaigns supply established methods and benchmarks. Published research also projects climate-induced length-of-day and polar-motion changes over the century. We do not claim these mechanisms are novel.

Our specific hypothesis is that a consistently closed, source-family-resolved spatial and temporal energy/matter ledger can improve a matched baseline's out-of-sample prediction or make its uncertainty, attribution and counterfactual assumptions more transparent. The explicit direct E/c² component may be too small to improve forecast skill; this is a falsifiable possibility, not a premise that all sources matter measurably.

## Targets and horizons

| Horizon | Primary outputs | Form of result |
|---|---|---|
| 1, 3, 7, 14, 30 days | LOD, UT1−UTC, terrestrial pole coordinates x/y | Operational-style retrospective and prospective paired predictions |
| 90, 180, 365 days | Seasonal EOP, mass/energy inventories, low-degree gravity variations | Probabilistic predictions with time-matched references |
| 10 years | Climate, hydrology, mass redistribution and long-term rotational tendencies | Conditional ensembles; validate over historical decadal intervals |
| 100 years | Climate-driven LOD and polar-motion contributions | Conditional scenario projections, not exact EOP |
| 1000 years | Sensitivities to alternative Earth-system and external-exchange assumptions | Exploratory scenario envelopes; not an operational forecast or presently verifiable precise prediction |

Use LOD anomaly in seconds, UT1−UTC in seconds, polar x/y in arcseconds (coordinate convention documented), gravity harmonics in their defined normalization, and mass in kg. For long UT1 series account for leap-second discontinuities or use a consistent continuous rotation timescale. Do not mix LOD absolute duration and anomaly. Report each output separately, with vector pole error where appropriate, not a single dimensionally mixed score. Barycentre is relative to an explicitly specified terrestrial frame; gravitational degree-one convention, loading and satellite corrections must be consistent. Gravity forecasts are a separate future task.

## Development architecture

1. **Inputs:** versioned observations and forecasts that would have been available at issue time. Use IERS final EOP as retrospective reference with release date; archive contemporaneous Bulletin A predictions; obtain EAM forecast and analysis products from GFZ/ETH or equivalent providers (see references); use GRACE/GRACE-FO, CERES, Argo and climate-model ensembles with documented gaps, uncertainty and release latency. Record retrieval and source versions, time scale, units, grid, license, checksum and distinction between observation, reanalysis, forecast and scenario. No external data are ingested in this release.
2. **Ledger:** use the boundary and accounting in RESEARCH.md and SPATIAL.md. At each time step and spatial/depth cell, record signed net matter change, stored-energy change and angular momentum exchange. Include every family from the existing energy-source register, but map technologies to primary energy and subtract transfers, not gross output. Avoid adding direct energy terms already present in mass/binding energy and avoid adding indirect effects already present in the baseline. Resolve latitude, longitude, depth and time; account for radiative loss, material export, moisture transport, internal depletion and external work.
3. **Physics:** transport energy and mass using conservation equations and physically consistent forcing, including feedbacks. Map incremental inventories to inertia tensor using SPATIAL.md. Add relative atmosphere/ocean angular momentum, external tidal torques, elastic/loading response, core–mantle coupling, glacial isostatic adjustment and stochastic/unresolved sources. Solve a validated Liouville rotation model (not implemented here) for polar excitation and EOP; integrate LOD/rotation rate consistently to UT1. A fixed-angular-momentum sensitivity alone does not determine actual polar motion, and neither mass nor energy moments replace the dynamics.
4. **Prediction:** use ensembles for input/model uncertainty and generate output trajectories with fixed origin, cutoff and horizon. Archive baseline and candidate outputs before observations arrive. Long-range climate scenarios require emissions, energy-source portfolios, ice/hydrology and external orbital assumptions; a model run is conditional, not a probability claim without scenario weights. Keep direct energy-equivalent and indirect material contributions separate.
5. **Attribution:** record counterfactuals, dependencies and double-counting audit. In a simple LOD experiment, delta_T/T ≈ delta_Izz/Izz − delta_Lz/Lz, where delta_Lz is consistently evaluated change of solid-Earth axial spin angular momentum (including exchanges with fluid components/external torques). A correction to an existing baseline must be incremental relative to that baseline. The helper lod_perturbation in src/forecast.py implements only this first-order term, not future forcing or a full predictor.

## Pre-registered comparison plan (proposed)

- B0: last available state (persistence); B1: seasonal/statistical forecast, fit only on pre-issue data; B2: archived IERS operational forecasts on common issue dates/horizons, with identical reference product and convention. Use EAM-based equivalent baseline where available (B3); compare only products with like output and time of availability. Bulletin A predictions are not final EOP.
- C1: B3 plus non-overlapping source-specific indirect terms; C2: C1 plus separately computed direct E/c² term; C3: full coupled candidate when implemented. Include uncertainty and the same model with individual source families removed (ablation). Do not double count climate effects in C1. Report B2 and B3 comparisons separately where their coverage differs.
- Split time chronologically, e.g. 2003–2014 development, 2015–2018 validation, 2019–2025 locked retrospective test *if* source vintages exist. These dates are proposed, not verified archive coverage. Separate GRACE mission gap, changing products, leap seconds, and major regime changes. Maintain a truly prospective lockbox; historical knowledge may already have influenced model choices. Calibration, feature selection and model choice must not use test targets. Use rolling origins, with data available strictly as of each origin and training/release boundaries. Record every exclusion and common matched sample.
- For each quantity and horizon compute paired mean absolute error (MAE), RMSE, signed bias, and skill = 1 − MAE_candidate/MAE_baseline where baseline MAE > 0. Compare identical cases; undefined skill when denominator is zero. Report sample size and missing forecasts; never select only favorable cases. Add vector polar-motion errors and ensemble reliability/coverage (not implemented). Estimate improvement intervals with paired block bootstrap by issue date, retaining temporal/horizon dependence; predefine block-size sensitivity and multiple-comparison handling. A suggested acceptance rule is positive out-of-sample primary MAE skill with a positive lower bound of a pre-specified 95% paired interval, adequate sample support and no material degradation of calibrated uncertainty or other primary outputs. This threshold is provisional and not implemented by the scorer.
- Test direct term by ablation and sensitivity bound separately. If indistinguishable from noise or too small relative to uncertainty, publish the upper bound/non-detection rather than claiming improved skill. Validate material redistribution and gravity patterns independently; good EOP skill alone does not prove a physically correct source attribution.
- Keep a public, append-only evaluation log: dataset/model/benchmark versions and hashes, cutoff, origin, horizons, exclusions, metrics with uncertainties, predictions, negative results, evaluator identity/role, review status and revisions. Invite independent geodesists, climate scientists, humans and diverse constitutional and other AIs to challenge assumptions and reproduce results.

## Reproducible starting tools

The paired CSV evaluator groups by physical quantity and exact forecast horizon, checks units, chronological availability (strictly before issue date), uniqueness and finite values, and computes MAE/RMSE/bias/skill. Each file must represent one fixed baseline/candidate/truth-product configuration; accompany real files with a versioned metadata/provenance record as above. CSV fields:

quantity,unit,issue_date,target_date,inputs_as_of,truth_release_date,baseline,candidate,observed

Dates in this initial adapter are UTC calendar days; use a timestamp-aware adapter for same-day issuance inputs. The input date is the latest actual availability of any prediction input for either model, including its initial/training data. A truth release must be on or after target day; it is only for scoring. Date declarations alone cannot detect fabricated metadata, hidden leakage, or reanalysis substituted for historical predictions. Validate the source archives and units independently. The scorer does not yet construct the baseline, fit a model, calculate confidence intervals, fetch observations or assess real forecast skill.

Run:

    python3 -m src.forecast data/forecast_synthetic.csv
    python3 -m unittest discover -s tests -v

The example has fabricated values and dates solely to exercise the scorer: near-term improvement, poorer seven-day performance and a distinct pole-coordinate target. It is not evidence that the project improves real forecasts. Regression tests exercise chronology, duplicates, units, nonfinite values, zero denominator, poor skill, grouping, and the idealized axial sensitivity.

## References and data entry points

- [IERS/IAG/IAU prediction working group](https://www.iers.org/iers/en/organization/workinggroups/predictioncomparison/predictioncomparison) — existing forecast comparison campaigns and uses.
- [IERS Bulletin A at USNO](https://maia.usno.navy.mil/products/bulletin-a) — quick-look determinations and up-to-one-year prediction; archived issues through IERS, verify vintage availability.
- [ETH Zurich EAM predictions](https://gpc.ethz.ch/EAM/) — atmosphere, ocean, terrestrial hydrology and sea-level angular momentum forecasts.
- [GFZ: Benefits of refined 10-day effective angular momentum forecasts](https://gfzpublic.gfz.de/rest/items/item_5032873_3/component/file_5033298_3/content) — mass and motion excitation and prior benchmarks.
- Shahvandi et al. (2024), [The increasingly dominant role of climate change on length of day variations](https://doi.org/10.1073/pnas.2406930121).
- [Climate-Induced Polar Motion: 1900–2100](https://doi.org/10.1029/2024GL113405), Geophysical Research Letters (2025) — scenario-dependent projections, not observed future outcomes.
- The observational products and references already listed in SPATIAL.md and SOURCES.md.

## Current limitations and completion criteria

No real benchmark forecasts or final EOP have been ingested, no coupled operational forecast has been issued, no empirical forecast improvement or detection of the direct mass-equivalent effect has been established. The next milestone is a versioned, time-aligned IERS/GFZ paired historical dataset and persistence/operational benchmark. Record failed retrievals and exclusions. Subsequent milestones are dynamics implementation, blind verification, uncertainty, public independent review and prospective evaluation. SHA-256 integrity demonstrates byte consistency, not scientific merit.

## Subsequent milestone (v0.4.0)

The [IERS pilot](IERS_PILOT.md) ingested genuine archived predictions and final observations for a paired persistence comparison. The v0.3.0 status above is historical. The pilot has not measured a source-resolved EEMB candidate.

## Subsequent milestone (v0.5.0)

See [exploratory EAM pilot and skeptical review](EAM_PILOT.md). The simple axial proxy underperforms linear and IERS-A; header-cutoff tests do not establish immutable historical vintages. No source-resolved EEMB predictive skill has been measured.
