# Spatial and temporal nonuniformity of Earth's mass–energy changes

Research direction approved on 2026-12-21; version 0.2.0. Preliminary sensitivity calculations, not a discovery, prediction or direct observation of relativistic mass changes.

## Questions

Even when the global sum is zero, can transfer of energy or matter change Earth's mass distribution, gravity field, centre of mass relative to its crust, inertia tensor, rotation and polar motion? How much is due directly to retained energy, versus indirectly to redistribution of ordinary matter? What does the spatial pattern of all energy-source families contribute?

## First-order model

Use the planetary boundary E and the reference epoch and frame defined in RESEARCH.md. In a slowly moving, weak-field approximation, grid-cell perturbations are represented by signed effective mass increments:

- delta_m[i] = delta_m_material[i] + delta_U[i]/c²; use mutually exclusive accounting definitions, not an already energy-inclusive material mass plus the same energy again.
- delta_U is a *change of stored energy* after all transfers and losses, not cumulative generation or incident irradiance.
- Internal transfer is a negative increment at the source and a positive increment at the destination, allowing for other stores or boundary fluxes. Mass and energy fluxes may have different spatial patterns.
- At position r[i] relative to the original centre of mass, delta_M = sum(delta_m[i]); delta_R_CM ≈ sum(delta_m[i] r[i])/M. This is a relative change in the barycentre in the original reference frame, not spontaneous acceleration of the planet's centre of mass in an inertial frame. External momentum exchange must be included for translational dynamics.
- delta_I_ab = sum(delta_m[i] (|r[i]|² delta_ab − r_a[i] r_b[i])). Recentring contributes only at second order in this linear perturbation about the original centre of mass.
- delta_Izz = sum(delta_m[i] r[i]² cos²(latitude[i])). With constant axial angular momentum and an ideal rigid, uncoupled Earth, delta_T/T ≈ delta_Izz/Izz. If angular momentum changes, delta_T/T ≈ delta_Izz/Izz − delta_Lz/Lz. This is an approximate sensitivity of day length; precise UT1/sidereal/solar-day conversion and external torques require a rotation model.
- Off-diagonal inertia changes may excite polar motion; do not identify a barycentre shift or a principal-axis tilt with observed pole motion. Solve the Liouville equations with time-dependent inertia, relative angular momentum, external torques, elastic and fluid response before making a geodetic prediction.
- A simple exterior gravity potential perturbation is delta_phi(x) = −G sum(delta_m[i]/|x−r[i]|), outside the mass cells; acceleration is −grad(delta_phi). This is only a Newtonian effective-density proxy, not an exact relativistic gravitational-source calculation. In a centre-of-mass frame the mass dipole is zero by definition; gravity products need consistent degree-one/geocentre corrections, while degree two constrains inertia. Pressure, stresses, binding energy and momentum contributions require a consistent relativistic treatment for direct energy effects.

## Numerical thought experiments

R = 6.371e6 m, M = 5.97e24 kg, Izz ≈ 0.3307 M R² (representative normalized moment), T ≈ 86400 s. Point cells at the mean radius; no deformation, tides, atmosphere-ocean momentum or feedback. Energy 1 PJ = 1e15 J gives 0.0111265 kg, about 11.1 g.

| Scenario | Net mass (kg) | Relative barycentre shift (m) | Axial day-length sensitivity (s) |
|---|---:|---:|---:|
| 1 PJ extra retained at equator | 0.0111 | 1.19e−20 | 4.87e−22 |
| 1 PJ extra retained at pole | 0.0111 | 1.19e−20 | 0 (ideal model) |
| 1 PJ split equally at opposite equatorial sites | 0.0111 | 0 by symmetry | 4.87e−22 |
| 1 PJ transferred from pole to equator | 0 | 1.68e−20 | 4.87e−22 |
| 1 Gt (1e12 kg) ordinary matter moved pole to equator | 0 | 1.51e−6 | 4.38e−8 |

The last row is not a forecast of the actual ice/water distribution. One gigatonne of matter is about 9e13 times the mass equivalent of one petajoule. This illustrates why indirect redistribution can dwarf the direct effect; no causal link between these two hypothetical scenarios is asserted. Exact opposite-site cancellation is represented to floating-point precision.

Run `python3 -m src.spatial` and `python3 -m unittest discover -s tests -v`.

## Source-family coverage

Apply the following ledger rules to every row of data/energy_sources.csv, retaining its original status.

| Families | Direct inventory / exchanges | Potential indirect redistribution to investigate |
|---|---|---|
| External sunlight, space beaming, other radiation and particles, accretion | Map absorbed-minus-emitted energy and net material deposition/escape; recoil and angular momentum separately | Seasonal and latitudinal heating, circulation, ice and water storage |
| Wind, hydro, ocean currents, waves, salinity/temperature gradients, ambient harvesting | Track redistribution between existing reservoirs, with tidal work separately | Reservoir impoundment, water extraction, atmosphere/ocean circulation and altered dissipation |
| Biomass, food, waste, fossil fuels, geological hydrogen and chemical gradients | Track depletion, products, heat, export and emissions; substrate mass already included | Land use, mining, fluid extraction, greenhouse forcing, aerosols and hydrology |
| Geothermal, fission, radioisotopes, fusion | Map reduction in internal thermal/nuclear stores against heat retained/exported; no automatic planetary mass gain | Fluid circulation, cooling water, subsidence, atmospheric and climate responses |
| External gravity, tides, rotation, tectonics and strain | Track external work, angular momentum and mechanical/binding energy | Tidal and tectonic mass redistribution, deformation, fluid motion |
| Secondary carriers, storage, heat recovery and speculative routes | Source-to-destination signed changes; no separate primary energy; unproven mechanisms not assigned output | Infrastructure, water/chemical transport, heating/cooling; explicit scenario status |

Spatially resolve daily, seasonal, annual and longer variation; do not aggregate distinct intervals as simultaneous. Compare land/ocean, latitude, longitude and depth, including spatially uniform controls, hemispheric imbalance, equatorial versus polar accumulation, and nonuniform loss. Net zero does not imply zero dipole in the original frame or unchanged inertia.

## Data and validation roadmap

1. Build area-weighted time series of CERES top-of-atmosphere radiative fluxes and Argo ocean heat content, accounting for calibration dependence. Reconcile atmospheric, land and cryosphere energy inventories (sources S04, S06, S07).
2. Estimate ordinary mass redistribution with GRACE/GRACE-FO gravity observations, sea-level and ice data, terrestrial water storage and atmospheric/ocean models. Separate glacial isostatic adjustment, geocentre, elastic loading and processing choices. GRACE-FO is not evidence that the tiny direct energy mass effect has been measured.
3. Compare predicted axial and equatorial excitation with independently versioned IERS Earth orientation data (LOD and polar motion). Model tidal torques, atmosphere/ocean relative angular momentum, core-mantle coupling, earthquakes and other background contributions before attribution.
4. Calculate direct and indirect contributions separately with correlated uncertainty, a matched counterfactual and common spatial/temporal resolution. Use holdout periods; distinguish sensitivity from prediction and correlation from causation. If a signal is below measurement/model uncertainty, report an upper bound or non-detection; never treat it as zero or as a detection.
5. Seek independent human and AI review; publish assumptions, negative results, code, dataset versions and vulnerability reports. Observations have not yet been downloaded or fitted.

### Falsification and regression checks

- Symmetric positive increments can leave original-frame barycentre unchanged while changing inertia.
- Closed transfer must give zero net mass but can change moments; reversal negates linear perturbations.
- Equal retained energy at pole/equator gives equal mass but distinct axial responses.
- Off-diagonal tensor elements must be symmetric and sign-consistent.
- Do not infer LOD from inertia alone when relative or external angular momentum changes.
- Reject global double counting (gross generation; heat inventory plus its flux integral; material plus embedded energy), misaligned epochs, degree-one/frame errors and claims of direct detectability without uncertainty.

The first four items have mathematical unit tests; observational and full dynamical tests remain open. No new empirical result is claimed.

## Additional evidence and references

- NASA/JPL, [GRACE-FO](https://www.jpl.nasa.gov/missions/gravity-recovery-and-climate-experiment-follow-on-grace-fo/): gravity variations and surface mass redistribution.
- IERS, [Rapid Service/Prediction Centre](https://www.iers.org/iers/en/organization/productcentres/rapidservicepredictioncentre/rapid): Earth orientation parameters, UT1−UTC, LOD, polar motion. Distinguish observed estimates from predictions.
- Shahvandi et al. (2024), [The increasingly dominant role of climate change on length of day variations](https://doi.org/10.1073/pnas.2406930121), PNAS; [NASA research listing](https://espo.nasa.gov/polaris/content/The_increasingly_dominant_role_of_climate_change_on_length_of_day_variations). Observations and reconstructions support the indirect pole-to-equator material-transport mechanism; this is not evidence of direct E/c² detection.
- See SOURCES.md for prior energy and mass sources; the existing source register is unchanged.
