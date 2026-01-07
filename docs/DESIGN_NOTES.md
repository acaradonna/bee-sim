# Design Notes (Working)

This document captures ongoing rationale and open questions as the simulator evolves.

Open questions

- Time resolution trade-offs: unify dt or use multi-rate stepping?
- Agent counts target and scaling strategy (vectorization vs. per-agent methods)?
- Choice of JIT: Numba baseline vs. optional JAX backend?
- Navigation: integrate path integration model with dance decoding fidelity.
- Resource landscapes: empirical bloom curves per species vs. generative models.

Decisions (current)

- Discrete-time kernel with optional substep hooks.
- Parameters in YAML with Pydantic validation and version hashes.
- Behavior registry using entry points `bee_sim.plugins` for extensibility.
