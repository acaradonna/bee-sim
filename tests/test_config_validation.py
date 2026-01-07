from pathlib import Path

from bee_sim.config import load_parameters_model, ParametersModel


def test_default_yaml_validates():
    model = load_parameters_model(Path(__file__).parents[1] / "data" / "parameters" / "default.yaml")
    assert isinstance(model, ParametersModel)
    assert model.colony.initial_bees > 0
