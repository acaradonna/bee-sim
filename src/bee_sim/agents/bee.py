from __future__ import annotations

from dataclasses import dataclass
import math
import random

from .base import Agent


@dataclass
class Bee(Agent):
    energy: float = 1.0
    age_days: float = 1.0
    crop_load: float = 0.0  # nectar load [0..1]
    # Simple 2D kinematics for visualization
    x: float = 0.0
    y: float = 0.0
    heading_rad: float = 0.0

    def step(self, dt: float):
        # Placeholder energy decay
        self.energy = max(0.0, self.energy - 0.001 * dt)

        # Simple correlated random walk for visualization purposes
        speed_mps = 0.4  # nominal slow movement for demo
        # turn noise scaled by sqrt(dt) to be time-step agnostic
        self.heading_rad += random.gauss(0.0, 0.3) * math.sqrt(max(dt, 1e-6))
        self.x += speed_mps * dt * math.cos(self.heading_rad)
        self.y += speed_mps * dt * math.sin(self.heading_rad)
