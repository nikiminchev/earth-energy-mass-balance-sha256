# Validation and research roadmap

## What exists in v0.1.0

A dependency-free Python implementation of energy-to-mass conversion, area-averaged flux, a whole-Earth boundary ledger, simple site albedo perturbation, and a one-box difference model. Tests include closed systems, sign reversals, unit scaling, invalid inputs, conservation, and uncertainty-range conversion. The scenario CSV labels evidence type and assumptions; the historical IPCC cases convert an observed *climate inventory* rate, not an actual whole-Earth ledger. No observational time series have been analyzed, and no global model has been calibrated.

## Research stages

1. **Inventory and definitions:** specify E, C and EM, reference frame, epochs, satellite/exosphere convention, material definition, radiative and mechanical flux conventions; reconstruct SI unit ledger, sign and covariance checks.
2. **Radiation:** obtain versioned CERES EBAF-TOA monthly incoming SW, reflected SW, outgoing LW and net. Save data DOI, access date, product version and checksums; use area weights and month duration; propagate instrument calibration and temporal covariance. Compare using independent radiation trends where possible.
3. **Climate energy:** obtain Argo and deep hydrography heat inventory, cryosphere latent energy and atmosphere/land heat series. Compare cumulative ∫A N dt to independently derived inventory and documented internal transfers; EBAF is partly constrained by ocean heat content, so cross-comparison is not fully independent. Treat model/data residual explicitly.
4. **Other channels:** literature and observations for meteoroid/extraterrestrial matter, returning particles, ion/neutral escape, artificial launch/return, imported/exported energy, solar wind, cosmic rays, neutrinos and tidal work. Time-align all rates; avoid equating outflow with escape. Quantify gravitational and momentum corrections or show they are subdominant at target precision.
5. **Attribution:** sample surface/TOA albedo before and after solar deployment, with geographically matched non-treated controls and uncertainty due to clouds and seasonal snow. Distinguish active module and entire site footprint. Run comparable service-based scenarios for each energy family (with capacity factor, storage and life cycle), explicitly modeling avoided fuel use, greenhouse gases, aerosols, land/water and feedbacks.
6. **Statistical uncertainty:** estimate correlated errors and temporal autocorrelation; use paired baselines; vary physical assumptions, intervals, and baseline demand. Predefine target estimand and significance criteria; report median, ranges and sensitivity, not only a selected run. Report whether interval includes zero. A 1 W/m² global bias alone corresponds to ~179 tonnes/year, making precision essential.
7. **Independent checks:** request review by climate scientists, nuclear/energy engineers, geodesists, relativists and independent humans/AIs; publish objections, corrections and evidence versions; re-review upon material model/data updates and at proposed 3, 6, 12 month intervals if approved. Reproduce independently with alternate implementation.
8. **Publication:** preserve data provenance, machine-readable metadata, source code, environment versions, hashes, completed tests and unresolved questions, verify externally on GitHub Actions.

## Adversarial tests and failure modes

| ID | Test | Expected outcome |
|---|---|---|
| V01 | Internal fuel conversion and all released energy retained | No whole-Earth addition. |
| V02 | Equal incoming/outgoing radiation, no matter/work | Zero net mass change. |
| V03 | Double count solar electricity as independent input | Reject inconsistent ledger. |
| V04 | Repeat with reversed site albedo contrast | Direct forcing sign reverses. |
| V05 | Count both incoming extraterrestrial dust and its deposition | Reject duplicate rest-mass flow. |
| V06 | Attribute all oxygen ion outflow to irreversible escape | Reject; require return probability/boundary evidence. |
| V07 | Add surface geothermal heat twice (as an input to E and radiative flux) | Reject; internal transfer. |
| V08 | Apply heat-inventory mass equivalent to all Earth's rest mass | Reject scope mismatch. |
| V09 | Assume constant forcing indefinitely creates unlimited mass when λ>0 | One-box solution approaches finite inventory perturbation at equilibrium. |
| V10 | Try to weigh the inferred Earth trend with GRACE | Reject unsupported detectability claim. GRACE measures gravity redistribution; need sensitivity analysis for monopole and systematic uncertainty. |
| V11 | Treat hydrogen/secondary electricity as new primary energy | Reject source duplication. |
| V12 | Use asynchronous material and energy records as a closed annual balance | Reject time mismatch. |
| V13 | Confuse kg with tonnes or micrograms with nanograms | Unit regression tests. |
| V14 | Modify one byte, add or delete a distributed source file | Integrity check must fail. |
| V15 | Wrong or modified manifest, or attacker modifies manifest with code | Require separately trusted/signature-verified release hash; checksum alone cannot establish trust. |
| V16 | Use globally averaged flux over site area or projected area twice | Reject: A = 4πR² for global mean, physical site area for mean surface irradiance. |
| V17 | Present hypothetical vacuum-energy generation as established | Reject; separate unproven category. |

V01–V02, V04, V09, V13, V14 and input validation are exercised by initial code/verification. Other tests require science-data or manual review; they are not falsely described as completed.

## Limitations

This is a research proposal based on existing physics. It is not peer-reviewed, a calibrated coupled climate model, a complete contemporaneous material budget, an experimental demonstration of relativistic weighing, or a claim of novelty/prior-art clearance. Direct mass measurement may be impractical at these scales (~10⁻²⁰ fractional change per year for the historical climate-inventory example). Radiation and matter exchange are estimated indirectly; orbital dynamics and gravitational measurement require separate modelling. The shortlist of technologies expands as science evolves. Source-specific numerical effects are not asserted without datasets and counterfactuals.

## Local test record — 2026-12-21

During initial development, the balanced-radiation test exposed floating-point cancellation (an exactly balanced toy input returned approximately −14.5 W when multiplied by planetary area). The algorithm was corrected to sum incoming, reflected, and outgoing fluxes with compensated summation before scaling by area. This numerical issue does not eliminate real measurement uncertainty. The corrected suite was rerun. `data/example_results.csv` is the generated result table for the checked-in scenarios; compare using `python3 -m src.balance data/scenarios.csv`. The integrity-and-test workflow is prepared but not run remotely.
