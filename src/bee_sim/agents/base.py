from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Dict


@dataclass
class Agent:
    id: int

    def to_dict(self) -> Dict:
        return asdict(self)
