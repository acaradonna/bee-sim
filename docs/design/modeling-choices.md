# Modeling Choices and Alternatives

Primary approach: Agent-based model (ABM) with discrete time steps.

Rationale

- ABM captures heterogeneity (age, thresholds, experience) essential to colony dynamics.
- Communication and local interactions (dance, trophallaxis) are naturally represented.

Alternatives considered

- Mean-field ODE models for colony intake and thermoregulation: faster, less granular; useful for calibration priors.
- Hybrid: ABM for foragers + ODE for in-hive processes to scale to large landscapes.

Second-guessing key decisions

- Time step granularity: Start with dt=0.5–1.0 s; consider substepping for flight dynamics and plume following.
- Space representation: Continuous 2D with spatial indexing; grid fields for resources and wind. Could switch to pure grid for performance.
- JIT backend: Begin with Numba for hot loops; evaluate JAX for differentiable calibration later.
- Recruitment model: Start with response-threshold and dance-follow probability; consider Bayesian decision models once data supports.
