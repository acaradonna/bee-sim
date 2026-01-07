from bee_sim.agents.bee import Bee


def test_energy_decreases_with_time():
    b = Bee(id=1, energy=1.0)
    b.step(10.0)
    assert b.energy < 1.0
