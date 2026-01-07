from bee_sim.core.simulation import Simulation, SimulationConfig


def test_simulation_runs_steps():
    ticks = {"n": 0}

    def step(dt: float, i: int):
        ticks["n"] += 1

    sim = Simulation(SimulationConfig(dt=0.5, duration=2.0), step)
    out = sim.run()

    assert ticks["n"] == int(2.0 / 0.5)
    assert out["steps"] == int(2.0 / 0.5)
    assert out["dt"] == 0.5
