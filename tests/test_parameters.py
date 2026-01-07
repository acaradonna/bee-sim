from pathlib import Path

from bee_sim.parameters import Parameters


def test_load_default_params(tmp_path: Path):
    p = Parameters.load(Path(__file__).parents[1] / "data" / "parameters" / "default.yaml")
    assert "bee" in p.data and "colony" in p.data and "environment" in p.data
