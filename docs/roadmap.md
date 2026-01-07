# Bee-Sim Roadmap

Goal: a validated, high-fidelity simulator of honey bee behavior spanning individual, colony, and environment scales, with open, literature-traceable parameters.

Milestones

M0 — Foundations (Month 0–1)

- Literature review and data curation
- Define scope (Apis mellifera focus), behaviors and scales
- Simulation kernel and plugin API scaffolding
- Parameter schema and versioning
- CI with tests, lint, type checks; docs site

M1 — Individual Behavior (Month 1–3)

- Physiological model: energy budget, crop load, age polyethism
- Sensory model: vision (UV/green), odor plumes, temperature
- Movement primitives: orientation, casting, upwind surge, path integration
- Decision model: foraging vs. nursing vs. resting
- Validation: lab experiments (proboscis extension, optic flow)

M2 — Communication (Month 3–5)

- Waggle dance encoding/decoding and recruitment
- Trophallaxis and nectar exchange dynamics
- Alarm pheromone and Nasonov plume behaviors
- Validation: literature-derived distributions of dance angles, durations

M3 — Colony Dynamics (Month 5–7)

- Task allocation via response thresholds/foraging force models
- Thermoregulation and fanning/heat-shielding
- Brood care and queen interaction stubs
- Validation: colony intake rates, thermoreg profiles

M4 — Environment and Landscape (Month 7–9)

- Floral resource fields (spatiotemporal nectar/pollen availability)
- Weather: wind fields, temperature, rain risk
- Predation pressures (stubs)
- Validation: GPS-tagged foraging paths, intake vs. bloom curves

M5 — Integration and Calibration (Month 9–12)

- Parameter fitting via ABC/Bayesian methods
- Sensitivity analysis and uncertainty quantification
- Profiling and acceleration (Numba/JAX option)
- Publish v1 with datasets and validation report
