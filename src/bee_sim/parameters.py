from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict

import yaml


@dataclass
class Parameters:
    data: Dict[str, Any]
    source: str

    @classmethod
    def load(cls, path: str | Path) -> "Parameters":
        p = Path(path)
        with p.open("r") as f:
            data = yaml.safe_load(f)
        return cls(data=data, source=str(p))
