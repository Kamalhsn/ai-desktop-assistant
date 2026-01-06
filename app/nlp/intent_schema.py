"""
Intent schema definition.
Defines how commands are represented internally.
"""

from dataclasses import dataclass
from typing import Dict


@dataclass
class Intent:
    name: str
    parameters: Dict[str, str]
    confidence: float
