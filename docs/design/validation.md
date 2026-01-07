# Validation and Calibration Plan

Objectives

- Unit validation of micro-behaviors against lab data (e.g., proboscis response rates)
- Mesoscale validation of foraging and recruitment dynamics vs. literature
- Colony-scale validation of intake, thermoregulation, and task allocation
- Sensitivity analysis and uncertainty quantification

Datasets

- Lab: PER experiments; optic flow corridor data; dance angle distributions
- Field: RFID/GPS tracked foragers; nectar intake vs. bloom; hive temperature logs

Methods

- Property-based tests (Hypothesis) for invariants (energy non-negativity, mass balance)
- Statistical calibration via Approximate Bayesian Computation (ABC) or MCMC
- Cross-validation on time-split field datasets
- Posterior predictive checks on emergent colony metrics

Acceptance criteria

- Reproduce key distributions within published confidence intervals
- Stable behavior under parameter perturbations within biological ranges
- Profiling shows ability to simulate ≥10k agents for ≥12h simulated time in reasonable wall-time
