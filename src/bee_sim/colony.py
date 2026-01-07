from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Tuple

from .agents.bee import Bee


@dataclass
class Colony:
    bees: List[Bee] = field(default_factory=list)

    def populate(self, n: int):
        start_id = len(self.bees)
        for i in range(n):
            self.bees.append(Bee(id=start_id + i))

    def step(self, dt: float):
        for bee in self.bees:
            bee.step(dt)

    def positions(self) -> List[Tuple[float, float]]:
        return [(b.x, b.y) for b in self.bees]
