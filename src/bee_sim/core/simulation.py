from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Optional


@dataclass
class SimulationConfig:
    dt: float = 1.0  # seconds per step
    duration: float = 3600.0  # total simulated seconds
    seed: Optional[int] = None


class Simulation:
    """Minimal orchestrator for stepping a model.

    This is a minimal placeholder to enable scaffolding and tests.
    """

    def __init__(self, config: SimulationConfig, step_fn: Callable[[float, int], None], on_frame: Optional[Callable[[int, float], None]] = None):
        self.config = config
        self.step_fn = step_fn
        self.on_frame = on_frame
        self.time = 0.0
        self.step = 0

    def step_once(self):
        i = self.step
        # set time corresponding to this step index
        self.time = i * self.config.dt
        self.step_fn(self.config.dt, i)
        if self.on_frame:
            self.on_frame(i, self.time)
        self.step += 1
        self.time += self.config.dt

    def run(self):
        steps = int(self.config.duration / self.config.dt)
        for i in range(steps):
            self.step = i
            self.time = i * self.config.dt
            self.step_fn(self.config.dt, i)
            if self.on_frame:
                self.on_frame(i, self.time)

        return {
            "steps": steps,
            "duration": self.config.duration,
            "dt": self.config.dt,
        }
