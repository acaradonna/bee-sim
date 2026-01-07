# Bee-Sim: A High-Fidelity Honey Bee Behavior Simulator

Bee-Sim aims to be a scientifically grounded, extensible, and performant simulator of honey bee (Apis mellifera) behavior across scales—from individual physiology and decision-making to colony dynamics and environmental interactions.

Core principles:

- Scientific rigor: parameters and mechanisms traceable to peer‑reviewed literature.
- Reproducibility: deterministic RNG, configuration capture, versioned parameters, tests.
- Extensibility: modular subsystems (behavior, physiology, communication, environment) with a plug‑in architecture.
- Performance: vectorized and JIT‑accelerated kernels where beneficial; scalable to large colonies and long horizons.

## Environment setup

Recommended: use a virtual environment to avoid system Python restrictions (PEP 668).

- python3 -m venv .venv
- source .venv/bin/activate

## Install

- Minimal: pip install -e .
- Dev + tests: pip install -e .[dev]
- Acceleration (optional): pip install -e .[accelerate]
- UI viewer (optional): pip install -e .[ui]

## Run the simulator (headless)

Option A: demo script (ticks a simple step function)

- python scripts/run_demo.py

Option B: quick interactive example

- python - <<'PY'
  from bee_sim.colony import Colony
  from bee_sim.core.simulation import Simulation, SimulationConfig
  c = Colony(); c.populate(100)
  def step(dt, i): c.step(dt)
  sim = Simulation(SimulationConfig(dt=0.1, duration=5.0), step)
  print(sim.run())
  print('Sample positions (first 5):', c.positions()[:5])
  PY

## Live UI (preview)

- Run viewer: python scripts/run_ui.py
- Or via Make: make ui (will create .venv locally and install UI deps)
- A simple Pygame window renders bee positions (toy motion for now).

## Tests and quality

- Run tests: pytest -q
- Lint: ruff check .
- Format: black .

## Make targets

- make install  # dev install
- make test
- make lint
- make format
- make demo     # run scripts/run_demo.py
- make ui       # run live viewer (uses local .venv)

## Parameters

- Default parameters in data/parameters/default.yaml
- Validated with Pydantic models in bee_sim.config

Example (validate parameters):

- python - <<'PY'
  from pathlib import Path
  from bee_sim.config import load_parameters_model
  model = load_parameters_model(Path('data/parameters/default.yaml'))
  print(model)
  PY

## Troubleshooting

- PEP 668 “externally-managed-environment”: create a venv (see Environment setup) and install there.
- If imports fail when running scripts directly, ensure you’re in the project root after activating the venv, or run via python -m.

Project structure

- `src/bee_sim/`: simulation engine and model modules
- `data/parameters/`: YAML parameter sets (literature‑based, documented)
- `docs/`: research review, design docs, validation plans, and roadmap
- `tests/`: unit and property tests
- `scripts/`: runnable entry points and utilities

Status: Early scaffolding. See `docs/roadmap.md` and `docs/design/*.md` for the plan and validation approach.
