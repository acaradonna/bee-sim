# Architecture Overview

Bee-Sim is designed as a modular agent-based simulator with a clean separation among:

- Kernel: scheduling, RNG, time-step management, logging, event bus
- Agents: Bees and Colonies implementing Behavior and Physiology interfaces
- Environment: spatial fields (resources, wind, temperature), landscape data loaders
- Communication: messaging among agents (waggle dances, pheromones, trophallaxis)
- IO: parameter sets, scenarios, and results capture

Design goals

- Determinism: seedable RNG, reproducible runs
- Extensibility: plug-ins for behaviors, sensory kernels, movement models
- Performance: vectorizable inner loops and optional JIT
- Testability: pure functions for kernels; stochastic property tests

Key components

- `Simulation`: orchestrates time steps, schedules, metrics collection
- `Agent`: base for `Bee` and `Colony`, with state serialization
- `Behavior`: composable behaviors with update(state, env, dt)
- `Physiology`: energy, temperature, load; age and thresholds
- `Environment`: 2D/3D fields with interpolation; resource bloom dynamics
- `Communication`: dance floor, pheromone fields, encounter rates
- `Parameters`: YAML schemas with validation via Pydantic models

Time and space

- Discrete time-step with sub-stepping for fast processes; configurable dt
- Space as 2D continuous coordinates over a bounded landscape; optional grid acceleration
- Movement primitives: correlated random walk, upwind surge, informed vectoring

Plugin API

- Entry points expose `bee_sim.plugins` (setuptools entry points) for third-party models
- Registries for behaviors, sensors, movement models, resource generators

Data and reproducibility

- Every run stores config, parameters hash, and rng seed
- Output includes trajectories, interactions, colony metrics

## Scheduler and lifecycle

Order of operations per step (t -> t+dt):

1. Environment.step(dt)
2. Communication.process_inbox(dt) and decay transient fields (pheromones, signals)
3. Colony-level controllers (e.g., brood/thermoregulation policies)
4. Agent update pass
   - Per-bee: Behavior.update(state, env, dt) -> actions
   - Physiology.update(state, env, actions, dt)
   - Movement.update(state, env, actions, dt)
5. Interaction resolution (collisions, encounters, trophallaxis match-making)
6. Event emission to bus; metrics sampling
7. Schedulers advance time; optional substeps for fast kernels

Interfaces

- Simulation(step_fn) today; will evolve to Simulation(modules: Modules, schedule: Schedule)
- Step signature stabilized as (state, env, rng, dt, t, step_idx)
- Hooks: pre_step, post_step, on_seed, on_checkpoint

## Determinism and RNG

- Global run seed captured in manifest; derive stream seeds via stable hashing: `seed_child = hash64(parent_seed, scope="bee:ID" or "env:wind")`
- Per-agent RNG streams to ensure deterministic parallel execution
- RNG abstraction wraps numpy Generator; provides jumpable streams for skipping ahead
- All stochastic functions accept rng explicitly; no hidden globals

## Event bus and messaging

- In-process event bus for decoupling producers/consumers
  - Topics: dance.waggle, dance.follow, trophallaxis.offer, alarm.stop, task.change, sim.checkpoint
  - Message: {topic, t, payload, src, dst?, ttl?}
- Delivery semantics: step-synchronous (delivered within same step) with optional latencies
- Observability: subscribers can be metrics, log sinks, or behaviors

## Spatial model

- Coordinates: meters in a right-handed 2D plane; origin at hive by default
- Distance and bearings: utilities in `bee_sim.environment`
- Spatial acceleration: grid buckets for local neighborhood + optional KD-Tree for queries
- Fields: resource density, wind vector, temperature, pheromones
  - Backed by raster grids with bilinear interpolation; pluggable providers (e.g., procedural bloom, file-backed GeoTIFF)

## Subsystem interfaces

- Behavior
  - update(state, env, comm, rng, dt) -> actions (intent: target, recruit, fan, forage)
  - Composable via a behavior stack or rule engine (priority / utility)
- Physiology
  - update(state, env, actions, dt) enforcing bounds (energy ∈ [0, max], temp, load)
  - Expose rates: metabolic, heat exchange, nectar processing
- Movement
  - step(state, env, actions, rng, dt) implementing correlated random walk, upwind surge, vector following
- Communication
  - post(event), subscribe(topic, fn), and ephemeral fields (pheromone grids)

## Plugin and registry design

- Entry points: `bee_sim.plugins`
  - Groups: behaviors, sensors, movement, resources, comm_kernels
- Registry API
  - register(kind: str, name: str, factory: Callable)
  - get(kind: str, name: str) -> factory
- Versioning
  - Plugins declare `compatible_with` Bee-Sim version range; refuse load if incompatible
- Isolation
  - Plugins operate on typed dataclasses/models; no direct mutation of engine internals beyond state objects passed in

## Configuration, parameters, and scenarios

- Parameters in YAML validated by Pydantic models (see `bee_sim.config`)
- Scenario files reference parameter sets and landscape data; allow overrides
- Provenance
  - Each run records: parameters hash, file paths, Git commit, package version, seed, CLI args

## I/O, runs, and reproducibility

Run directory layout (example):

- run_[timestamp]_
  - manifest.json (version, seed, hashes)
  - config.yaml (scenario and overrides)
  - params.yaml (materialized parameters)
  - logs/
  - metrics.parquet (time series of aggregates)
  - trajectories.parquet or .npz (agent states by time)
  - events.parquet (event bus samples)
  - checkpoints/

Checkpointing

- Periodic state snapshots (msgpack+zstd or np.savez) with verify-able hashes
- Restartable runs with deterministic continuation

## Metrics and logging

- Structured logging (JSON) for machine-readable traces
- Metrics sampler with reducers: mean energy, active foragers, intake rates, dance intensity
- Time decimation: sample every N steps; custom probes register via event bus

## Performance strategy

- Data layout: prefer Structure-of-Arrays (SoA) for hot agent state to enable vectorization
- Hot kernels candidates: movement updates, neighbor queries, physiology updates
- Acceleration: optional Numba for kernels; batch updates per behavior
- Memory: preallocate arrays; reuse buffers; avoid Python object churn inside inner loops

## Parallelism

- Single-process baseline with vectorized kernels
- Optional multi-process domain or agent sharding
  - Inter-process comm minimal; reduce at step boundaries
- Deterministic seeding across workers via hierarchical seeds

## Testing and validation hooks

- Determinism tests: repeated runs with same seed produce identical outputs
- Property-based tests for invariants (non-negativity, conservation, bounds)
- Statistical tests: distributions of angles, trip lengths vs. references
- Golden files: small scenarios with pinned outputs for regression

## Safety limits and guards

- Clamp states to biological ranges; fail-fast on NaN/Inf
- Step budget watchdog to prevent runaway loops; progress callbacks for long runs

## Extensibility examples

- New behavior plugin: `my_pkg.waggle_follow` registers under behaviors
- New resource generator: seasonal bloom model using weather inputs
- New movement model: plume tracking with surge-cast from CFD fields

## Open questions and alternatives

- Discrete-event vs. fixed-Δt hybrid scheduling for rare events
- JAX-based differentiable kernels for calibration vs. Numba simplicity
- 2.5D microclimate modeling vs. scalar ambient fields for performance
