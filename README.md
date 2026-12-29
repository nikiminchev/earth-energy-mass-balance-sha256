# Earth Energy & Mass Balance (EEMB)

> **The answer in one line:** 1 W/m² of sustained net energy input ≈ 179 tonnes/year of energy-equivalent mass, and IPCC AR6 heat uptake (0.79 W/m²) ≈ 141 t/yr of climate heat-inventory mass equivalent — not a claim that Earth's total mass is increasing. Equations, pilots and honest negative results below.


**Research question:** How do natural and human-managed energy sources, conversion, storage and exchanges with space affect Earth's mass–energy balance over time?

**Version:** 0.5.0 — global and spatial models, forecast research and skeptical EAM pilot, 2026-12-21. Not peer-reviewed; not a claim that Earth's total mass is increasing.

## Starting hypothesis

Incoming solar energy contributes mass equivalent while retained within Earth. The relevant quantity is **net** energy exchange, not gross electricity production. Energy transferred from a reservoir already on Earth is not a new supply of mass to the whole planet. Atmospheric escape, accretion, radiation, mechanical exchange with the Moon and Sun and other boundary processes must be accounted for separately.

Using the SI value of c, one globally averaged W/m² of sustained net input corresponds to ~179 tonnes/year of energy-equivalent mass. IPCC AR6's assessment of climate-system heat uptake for 2006–2018 (0.79 [0.52–1.06] W/m²) corresponds to ~141 [93–190] tonnes/year of **climate heat-inventory mass equivalent**, not total planetary mass change. This is a historical estimate, not a 2026 measurement. Incoming ~340 W/m² and absorbed ~240 W/m² correspond to large gross fluxes which largely cancel outgoing fluxes.

| Example | Energy-equivalent mass |
|---|---:|
| 1 kWh stored | 40.1 nanograms |
| 100 kWh stored | 4.01 micrograms |
| 1 TW net retained for one Julian year | 351 kg |
| 1 W/m² globally retained for one Julian year | 179 tonnes |

The mass of a charged, closed battery exceeds the same battery in a comparable discharged state by its retained energy divided by c². This is not a proposal for a practicable weighing experiment. Heat exchange, material losses and chemical system boundaries matter.

## Contents

- [Research protocol and equations](docs/RESEARCH.md)
- [Spatial and temporal mass–energy changes](docs/SPATIAL.md) — gravity, mass redistribution, rotation and
 polar motion
- [Exploratory EAM pilot and skeptical review](docs/EAM_PILOT.md) — negative result; historic byte vintages unverified
- [Historical IERS benchmark pilot](docs/IERS_PILOT.md) — real 2025 operational forecasts vs persistence, not EEMB forecast skill
- [Forecasting Earth dynamics](docs/FORECAST.md) — benchmarks, hindcasts, uncertainty and paired evaluation (no empirical forecast skill established)
- [Bulgarian overview](docs/README.bg.md)
- [Energy-source register (CSV)](data/energy_sources.csv) — primary physical origins, technologies, secondary carriers and speculative cases, including non-commercial pathways
- [Sources and evidence](docs/SOURCES.md)
- [Validation, limitations and roadmap](docs/VALIDATION.md)
- [Principles](PRINCIPLES.md)
- [Contribution and review](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)

## Reproduce

Python 3.10+; no third-party dependencies and no network access required.

```bash
python3 scripts/integrity.py verify
python3 -m unittest discover -s tests -v
python3 -m src.balance data/scenarios.csv
python3 -m src.spatial
python3 -m src.forecast data/forecast_synthetic.csv
```

The example scenarios contain explicit assumptions and are not forecasts. SHA-256 covers all distributed source and data files except the manifest itself; the check fails on additions, deletions, edits or unsafe paths. The GitHub Actions workflow runs the integrity check and automated tests on pushes and pull requests.

## Git object format and provenance

This is the native SHA-256 Git edition of the project. Its predecessor, [the original SHA-1 Git repository](https://github.com/nikiminchev/earth-energy-mass-balance/tree/f0520681aad8d23958bec427b7bb1962ac3e1d16), remains available with its original commit history and checks. Git hashes cannot be converted in place on GitHub; this edition publishes a new history while preserving the original repository and explicitly recording the source commit. The initial migration preserved the v0.1.0 research model, 
evidence and scenario data. Subsequent research changes are recorded in the changelog.

```bash
git rev-parse --show-object-format
# expected: sha256
python3 scripts/integrity.py verify
```

The two checks are independent: native Git object hashing and the SHA-256 file manifest. Use Git 2.30+ (or 2.41+ for cloning an empty SHA-256 repository) and compatible tools. GitHub's SHA-256 repository support is in public preview.

## Publication and discussion

Public research project: [GitHub Discussions](https://github.com/nikiminchev/earth-energy-mass-balance-sha256/discussions) welcomes scientific questions, objections, proposed refinements and reproducible results. Please distinguish observation from hypothesis and preserve dissent.

Original repository material (code, documentation, and scenario tables) is released under the [MIT License](LICENSE). Linked third-party publications and externally sourced datasets retain their respective rights and licenses; this license does not relicense them. This is a preliminary research proposal, not a peer-reviewed result. See [publication checklist](docs/PUBLICATION.md).

## Development environment

This work is developed on Linux: Fedora Linux with the XFCE desktop environment (main work machine, zephyrus), with heavy computations on a home compute server (white-server).

The author also hopes to move his smartphone to a **Jolla** phone: a European, Linux-based device (Sailfish OS) with user-replaceable modules, including a replaceable back cover and battery. A specific wish for such a device: two cameras placed far apart on the body, allowing software-based determination of the distance to objects (wide-baseline stereo depth).

**If not me, who? If not today, when?**
