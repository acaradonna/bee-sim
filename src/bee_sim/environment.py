from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Environment:
    width: float = 1000.0
    height: float = 1000.0
    temperature_c: float = 25.0

    def step(self, dt: float):
        # Placeholder: simple diurnal temp drift could be added later
        pass
