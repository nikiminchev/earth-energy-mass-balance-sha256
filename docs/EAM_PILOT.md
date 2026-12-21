# EEMB v0.5.0 — exploratory GFZ axial EAM pilot and skeptical review

Prepared 2026-12-21. **Computationally verified retrospective sensitivity exercise; not a verified historical-vintage operational hindcast or a successful test of the source-resolved mass–energy model.** Negative results are preserved.

## Inputs and selection

We used the 13 scheduled IERS origins from the v0.4.0 pilot. For each, the nominal GFZ forecast start was fixed at three calendar days before the IERS issue date. Four GFZ EAM families were downloaded: atmosphere (AAM), ocean (OAM), terrestrial hydrology (HAM) and global sea-level mass balance (SLAM), 52 files in all. Their source URLs, bytes, SHA-256 digests, nominal starts, header dates and eligibility are in [source register](../data/eam_pilot_sources.csv). IERS reference data are the verified v0.4.0 source snapshots. Raw provider data are not relicensed or mirrored in this repository; the derived forecast comparisons are saved with source attribution.

A strict header rule excludes an entire origin if any GFZ file's declared issuance date is on or after the IERS issue date. It excludes 2025-01-02 and 2025-06-19 (AAM), leaving 11 origins and 33 matched scalar cases (1-, 3-, 5-day horizons). The IERS baseline is the prediction actually printed in the relevant archived Bulletin A; initial values are the rapid UT1−UTC estimates printed in the same issue; final Bulletin B UT1−UTC is used only for scoring. There is no leap-second step over the sampled intervals. No coefficient was fitted.

**Critical vintage limitation:** the archive listing retrieved 2026-12-21 shows all 13 AAM files with server modification timestamps of 9 November 2026, substantially after their nominal 2024/2025 starts. The 39 other product entries have 2025 listing dates. A server modification timestamp may reflect migration, formatting or revision; it does not establish which. Headers sometimes also indicate later issue dates than nominal starts, and the heading mentions six days while the contents and actual grids span ten. We checked the actual epochs, content and header dates rather than trusting filenames/headings. We cannot establish that the AAM bytes were available at the historic origin. The [archive metadata](../data/eam_archive_metadata.csv) preserves these observations. No claim of leakage-free operational skill is therefore permitted, even for the 11 header-eligible cases. This is a retrospective experiment with current archive snapshots and declared header cutoffs. Original issuance checksums or provider confirmation are required for an operational-vintage test.

## Physical proxy

GFZ dimensionless axial effective angular momentum excitation chi3 = DeltaLOD/86400 = -d(UT1-TAI)/dt. We sum the matter and motion axial terms of AAM, OAM and HAM and the matter term of SLAM. The 3-hour fields are simply averaged over each UTC day; noon HAM and SLAM values represent their day. Differences from the previous day remove a fixed offset. These are approximate temporal quadrature choices, not a fully validated dynamical model.

Let U0 be the last rapid UT1−UTC value and Up the value one day earlier, both available in the archived Bulletin A, and let d count days from the last rapid epoch to the target. For a day-indexed forecast total X(k):

- persistence = U0
- linear = U0 + d (U0 − Up)
- EAM proxy = linear − 86400 sum over the next d days of [X(k) − X(previous day)].

The sign and units follow the published EAM–LOD relationship. Positive incremental axial excitation lengthens the day and reduces UT1 relative to atomic time. The anchor holds the previous-day observed slope, rather than estimating a tide-adjusted residual trend. No new energy-source-specific EEMB increment is in this prototype; it is an integration of existing GFZ fluid excitation forecasts, not a new physics claim. No polar motion, full Liouville equations, core/mantle coupling, zonal tides, frequency-dependent effects or independent uncertainty model are implemented. IERS already uses geophysical and statistical information, so adding the same EAM term atop IERS without an incremental attribution would double count. The comparison here uses IERS only as a separate benchmark.

## Observed retrospective values

Mean absolute error in milliseconds (UT1−UTC, 11 origins per horizon). Full matched cases and metrics: [cases](../data/eam_pilot_cases.csv), [scores](../data/eam_pilot_scores.csv), [exclusions](../data/eam_pilot_exclusions.csv).

| Days | Persistence | Linear | EAM proxy | IERS A |
|---:|---:|---:|---:|---:|
| 1 | 0.342 | 0.212 | 0.230 | 0.067 |
| 3 | 1.419 | 1.205 | 1.265 | 0.134 |
| 5 | 2.500 | 2.124 | 2.301 | 0.200 |

The proxy's mean error is smaller than persistence by 32.7%, 10.8% and 7.9% respectively, but larger than linear extrapolation by 8.2%, 5.0% and 8.3%; larger than IERS-A by a factor of roughly 3.43, 9.45 and 11.51. Thus this tested implementation fails the stronger baselines on every horizon. Do not equate any mean difference with statistical significance or forecast improvement for EEMB.

## Nine release checks (2026-12-21)

Reproducible using `python3 scripts/audit_eam.py /path/to/eam_raw /path/to/iers_raw` (normal Python, assertions enabled). The raw EAM directory must also have the archive HTML index, retrieved at the time and recorded by digest.

1. Byte size and SHA-256 of all 52 GFZ and 15 IERS snapshots.
2. Independent comparison of archive listing, header timestamps, stored index digest, and late-date statuses. This verifies what the snapshots say, not vintage immutability.
3. Independent parse of all 52 actual ten-day grids, column counts, finite values and hour/MJD agreement.
4. Cohort completeness, unique matched dates, all four component families, strict header cutoff, and two explicit exclusions.
5. Sign, units and analytical limiting cases (constant excitation, positive and negative changes).
6. Independent Decimal recomputation of all 33 scalar cases from raw inputs, including the rapid anchor, archived IERS predictions and final-B truth.
7. Independent Decimal recomputation of all nine grouped score records and confirmation that the proxy loses to linear and IERS.
8. Fresh output-directory rerun with byte-identical four generated output CSVs, plus full unit/regression test suite.
9. SHA-256 source manifest and native SHA-256 Git format.

These checks establish computational integrity of the limited experiment. They do not independently authenticate the provider or validate the scientific hypothesis.

## Skeptical review and sensitivity

The strongest objections are:

- **Historical provenance veto:** without original issuance hashes or other authenticated contemporaneous copies, the pilot cannot qualify as a strict historical test. Header chronology is necessary, not sufficient; modification dates for all 13 AAM files are a concrete red flag.
- **Weak benchmark fallacy:** persistence is not an adequate scientific comparator. The independent linear trend is consistently better than the proxy, and the operational IERS forecasts substantially better; this is a negative rather than an encouraging forecast-validation outcome.
- **Small dependent sample:** 11 dates at three overlapping horizons are not 33 independent cases; no significance, confidence interval or calibrated probabilities have been established. A pre-specified future blind cohort with unmodified snapshots and block-aware uncertainties is required.
- **Influence of individual origins:** we additionally recomputed paired mean absolute-error differences after leaving out each of the 11 origins in turn. Positive proxy-minus-baseline difference means the proxy is worse. At horizons three and five days even the sign of the improvement over persistence can reverse. The advantage over persistence is therefore fragile. Conversely, leave-one-origin-out means remain positive against both linear and IERS for all horizons. Results and code: [sensitivity CSV](../data/eam_skeptical_sensitivity.csv), [script](../scripts/skeptical_eam.py). This is a descriptive sensitivity check, not a confidence interval.
- **Model incompleteness:** the proxy uses established GFZ EAM and ignores several deterministic dynamics, including tidal terms, and does not include our energy-source-resolved ledger or test the direct E/c² signal. One cannot infer anything about the marginal value of that signal from this pilot.
- **Researcher degrees of freedom:** the 2025 data were already explored, so choosing the next model on them creates a development set, not a blind test. Do not tune and later present the same cohort as independent evidence.
- **External reproducibility:** hashes and numerical derivatives can be checked; original full input bytes remain at providers and may be changed or unavailable. Record any mismatch, don't silently substitute. Byte verification is not a proof of source truth.

**Skeptical verdict:** Publish only as a transparent negative, exploratory computational result and methodological warning. Do not publish a claim that EEMB improves Earth-orientation predictions, has detected a direct relativistic mass contribution, or has passed independent scientific validation. A real forecast claim requires verified as-issued vintages, proper dynamical and statistical baseline, holdout/prospective comparison, an explicit non-overlapping mass–energy candidate, independent review and uncertainty estimates.

## Sources and next work

- [GFZ EAM archive](https://rz-vm480.gfz.de/files/ESMGFZ/EAM/archive_forecast/), [GFZ product documentation](https://rz-vm480.gfz.de/files/ESMGFZ/EAM/ESMGFZ_EAM_Product_Description_Document.pdf) (file-format appendix).
- [Short-term LOD and UT1-UTC forecast based on the Holt-Winters algorithm and angular momenta of global surficial geophysical fluids](https://www.sciencedirect.com/science/article/pii/S1674984726000819), section 3.1 for normalized excitation relationship.
- [Accuracy evaluation of short-term EAM forecast products from GFZ and ETH](https://doi.org/10.1186/s40623-026-02448-1) (2026): existing forecast evaluations; this pilot does not reproduce or claim to supersede them.
- [IERS pilot](IERS_PILOT.md) for IERS source provenance. First priority: request or identify immutable forecast vintages, then implement tide-adjusted reference dynamics, lock a separate cohort, and assess incremental source-specific EEMB terms without overlapping existing EAM contributions. No new paid data or external requests were made.
