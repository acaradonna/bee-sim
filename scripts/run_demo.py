from __future__ import annotations

from bee_sim.core.simulation import Simulation, SimulationConfig


if __name__ == "__main__":
    counter = {"ticks": 0}

    def step(dt: float, i: int):
        counter["ticks"] += 1

    sim = Simulation(SimulationConfig(dt=0.5, duration=10.0), step)
    result = sim.run()
    print({"ticks": counter["ticks"], **result})
