from __future__ import annotations

from pydantic import BaseModel, Field, PositiveFloat, NonNegativeFloat, PositiveInt, field_validator
from pathlib import Path
import yaml


class BeeParams(BaseModel):
    basal_metabolic_rate_per_s: PositiveFloat = Field(description="Energy units per second at rest")
    max_energy: PositiveFloat = 1.0
    flight_speed_mps: PositiveFloat = 5.0
    waggle_angle_noise_deg: NonNegativeFloat = 10.0

    @field_validator("waggle_angle_noise_deg")
    @classmethod
    def angle_bounds(cls, v: float) -> float:
        if v > 90:
            raise ValueError("waggle_angle_noise_deg must be <= 90")
        return v


class ColonyParams(BaseModel):
    initial_bees: PositiveInt = 1000


class EnvironmentParams(BaseModel):
    width_m: PositiveFloat = 2000
    height_m: PositiveFloat = 2000
    mean_temperature_c: float = Field(default=25.0, ge=-20, le=50)


class ParametersModel(BaseModel):
    bee: BeeParams
    colony: ColonyParams
    environment: EnvironmentParams


def load_parameters_model(path: str | Path) -> ParametersModel:
    p = Path(path)
    with p.open("r") as f:
        data = yaml.safe_load(f)
    return ParametersModel(**data)
