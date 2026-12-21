# Research protocol

## 1. Scope and definitions

Mass is not weight (a force in a gravitational field). The project estimates changes in the rest-frame energy-equivalent mass of a specified Earth system. It does not claim that energy has an invariant photon rest mass: a photon has zero rest mass but adds energy and momentum to an absorbing system.

Use three nested, explicitly different accounting boundaries:

1. **Climate system C:** atmosphere, oceans, land heat and cryosphere. The change in climate energy inventory includes sensible and latent heat (and should distinguish additional energy stores if expanded).
2. **Planet E:** solid Earth from core to surface plus oceans and bound atmosphere. For numerical work define a fixed reference outer surface above the radiatively active atmosphere, document treatment of exosphere, bound satellite material, fields and return crossings; do not identify top of atmosphere with the exact escape boundary. Natural and artificial satellites, the Moon and external orbital energy are excluded in the baseline. Spaceborne energy production is outside this boundary except for energy/matter delivered to it.
3. **Extended system EM:** Earth, Moon, and explicitly named near-Earth assets/orbital reservoirs when studying tides or space transport. A transfer across E may be internal in EM.

In a local center-of-momentum frame, invariant mass satisfies M²c⁴ = E² − |p|²c². For small changes in an approximately isolated, weak-field bound system, ΔM ≈ ΔE_rest/c². Account for internal kinetic, thermal, chemical, nuclear, elastic, electrical, magnetic and gravitational binding energies, including spin; exclude center-of-mass translational and external orbital energy from the planet's internal energy. A fully relativistic gravitational mass in an interacting, non-isolated system needs a specified convention beyond this first-order model. Radiation pressure, recoil, changing gravitational binding and ambiguous external-field work must be checked before interpreting a precision result.

## 2. Two distinct ledgers

### 2.1 Climate inventory

Let R = 6,371 km, A = 4πR², S̄ = global mean incident solar irradiance at TOA, α = planetary Bond albedo (not simply panel reflectance), L = outgoing longwave flux (all W/m² except α).

N_rad = S̄(1 − α) − L.

P_rad = A N_rad = P_solar,in − P_reflected − P_thermal,out.

A climate-only energy ledger is

dU_C/dt = P_rad + P_deep→C + P_chemical/nuclear→C + P_mech→C + other non-overlapping transfers − P_C→other reservoirs.

Here deep, fuel, tidal and other terms are NET transfers across C's defined interface, not additive to an observed total heat uptake. Some reservoirs overlap operational definitions of land/atmosphere; choose the inventory first. Use either measured dU_C/dt or a closed flux ledger, not both added together. For example, geothermal heat reaching C is an input to C, but the removal from the interior cancels it in E. Observed radiation already includes emissions from all heat sources; adding gross waste heat to measured TOA balance to estimate total planetary mass would be wrong.

### 2.2 Planetary open-system ledger

Define P_EM,in/out as total radiative energy crossing E (solar, reflected, thermal, artificial, other EM); P_particles,in/out as kinetic, internal or other excess energy transported by matter relative to the adopted rest-mass bookkeeping; include freely escaping neutrinos and other non-EM radiation as a separate signed P_other. Let q_in/out be non-overlapping material rest-mass flows in kg/s, with material mass including its intrinsic binding/internal energy by a consistent convention. P_work is signed external mechanical/gravitational/electromagnetic work net into the planetary rest-frame ledger, with no overlapping terms. Then at first order:

dM_E/dt ≈ q_in − q_out + (P_EM,in − P_EM,out + P_particles,net + P_other,net + P_work,net)/c².

Do not count material rest energy a second time in P_particles. Use proper rest-frame energies; do not include translational kinetic energy of Earth as retained planetary mass. In particular, solar photons may be reflected, absorbed and later reemitted; each crossing is counted once. A neutrino passing through without interacting contributes nearly zero net exchange. Atmospheric ions that return are not permanently lost. For a finite boundary, use consistent crossing fluxes with return passages or evaluate genuinely retained/escaped material at a more distant boundary, with matching energy bookkeeping. Photons in flight inside the chosen boundary are an inventory term.

All internal transfers cancel in E, even if a component is heavier after charging. Nuclear and chemical reaction mass defects are conversions of energy already present: while all products and released energy remain in E, there is no corresponding net change in M_E merely from conversion. If released energy exits E, the mass loss is recorded in that exit term. Extracting rotational energy and storing it as heat similarly is an internal conversion; tidal export of energy to the lunar orbit is external under boundary E. The balance is not determined by the gross rate of conversions.

## 3. Solar installations

At a site A_site, with time-averaged incident surface irradiance I and effective site albedo α_site, a simple direct estimate is

ΔP_SW,TOA ≈ A_site I (α_ref − α_site) t_eff,

where t_eff ∈ [0,1] is an illustrative effective transmission factor for the change in upward shortwave radiation escaping the atmosphere. It is not a universal coefficient. The counterfactual reference uses the same land use, season, clouds and geometry unless changed deliberately. Panel/roof/ground arrays can brighten or darken the actual site. Model angle, spectral reflectance, gaps, rows, snow, vegetation, shading, CSP mirrors, floating solar and emissivity separately. This calculation excludes rapid adjustments and feedbacks and is not equivalent to measured effective radiative forcing.

Electric output P_el = I A_active η (after appropriate geometry and losses). Not added to ΔP_SW,TOA: some energy is redistributed as electricity rather than locally dissipated. Exported electricity is internal unless it crosses the planetary boundary. When panels replace fossil generation, avoided emissions, aerosol changes, manufacturing energy and land-use changes alter the counterfactual forcing; the direct albedo effect alone cannot establish the sign of total mass impact.

**Illustration, not an actual deployment:** 100,000 km² site area, I=200 W/m², α_ref=0.25, α_site=0.15, t_eff=0.6 yields 1.2 TW extra initial absorbed power, or ~421 kg/year energy-equivalent if all the extra energy were retained for that year. The same geometry with reversed albedo change yields −1.2 TW. With climate response, the retained net power is generally different. Measured local albedo changes vary; Wei et al. (2024) report a global median reduction of 0.0128 in their sampled/parameterized PV setting, not a universal constant.

## 4. Climate feedback and counterfactual

For a deliberately simple perturbation about a baseline:
C_eff dΔT/dt = F(t) − λ ΔT,
ΔN(t) = F(t) − λ ΔT,
ΔM_C(t) = A ∫ΔN(t)dt/c².

C_eff is areal effective heat capacity (J/m²/K), λ a positive restoring parameter (W/m²/K), F a net imposed perturbation (W/m²). For constant F, initial ΔT=0, C_eff>0 and λ>0, ΔT=(F/λ)(1−exp(−λt/C_eff)); heat inventory difference = C_eff ΔT A. For λ=0, retained energy = F A t. This pedagogical model does not resolve deep-ocean uptake, tipping points, aerosols, feedback time scales or spatial heterogeneity. F can contain separately specified albedo, atmospheric composition, net transfers into C, artificial energy imports, etc., but use a consistent baseline and avoid mixing TOA forcing with a measured net imbalance. Neither F nor λ alone is today's observed N.

Compare equal delivered services (electricity, heat, mobility, industrial output) with matched time horizon and location, including generation, upstream mining, construction, transport, transmission, storage, operation, decommissioning, recycling, counterfactual vegetation and avoided lifetime emissions. Include greenhouse gases, atmospheric chemistry, aerosols, water, clouds and hydrologic change; propagate time lags. Report paired difference and uncertainty, not rankings by nameplate power. Treat carbon storage as both energy inventory (where applicable) and atmospheric forcing mechanism without double counting. Keep climate trade-offs distinct from economic, health, safety and biodiversity outcomes.

## 5. All energy-source families

The machine-readable register includes known physical origins (solar/stellar, Earth's stored chemical/nuclear/thermal/mechanical reservoirs, external gravitational exchanges, matter and radiation from space), commonly used and niche energy technologies, secondary carriers/storage, experiments and speculative proposals. Sources are not independent if they draw on the same origin. E.g. wind, ordinary hydropower, waves and much biomass originate from contemporary sunlight; fossil chemical energy is already stored. Heat pumps and recovered heat transfer rather than create energy. A naturally occurring hydrogen resource is a chemical reservoir; manufactured hydrogen is a carrier. Fission, fusion, radioisotopes and geothermal are internal today if fuel and materials are terrestrial. A fusion system is not assumed to be a commercial net electricity source; experimental energy gain is not whole-plant net power. Antimatter is a physical energy conversion concept but manufactured antimatter is a storage pathway with production energy; vacuum/zero-point or dark-energy devices have no established usable generation mechanism. The register is extensible; "all" means all identified physical families and representative implementations, not a claim of exhaustive coverage of every future device.

## 6. Testable hypotheses (preliminary, not discoveries)

- H1: A positive, properly closed whole-Earth net energy influx (all else equal) gives positive ΔM_E; a zero net energy input and zero material exchange yield zero ΔM_E despite internal conversion. Test conservation and boundary invariance in numerical cases.
- H2: Climate-system heat uptake implies a positive energy-equivalent contribution for C; it alone cannot determine total ΔM_E. Compare IPCC historical heat inventory and published TOA fluxes with calibration dependence disclosed.
- H3: Solar-induced direct shortwave perturbation changes sign with effective albedo contrast, holding atmosphere fixed. Test matched before/after sites and controls; reject a universal sign if differences or uncertainties show otherwise.
- H4: Storage changes instantaneous inventories but a complete charge–discharge cycle with no net retained energy has no net mass effect for the closed system. Simulate retained and emitted energy.
- H5: Energy technology substitutions can have net positive or negative mass effects in a specified period because of both direct and indirect forcings. Estimate paired trajectories and intervals; an interval spanning zero is inconclusive.
- H6: Material exchange and tides are potentially large relative to the radiative residual, requiring their own measurements. Estimate each channel with distinct units, boundary, uncertainty and epoch; do not infer a 2026 total from asynchronous historic estimates.

## 7. Research methods and acceptance

See VALIDATION.md for staged research, unit tests, observational data, uncertainty propagation, adversarial review and limits. Model inputs are visible and versioned. No proprietary measurements or new observations are claimed.
