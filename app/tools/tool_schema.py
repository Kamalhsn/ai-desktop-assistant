"""
Tool schema definitions for the AI agent.

Each tool defines:
- name
- description
- parameters (JSON-schema-like)
"""

from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class ToolSchema:
    name: str
    description: str
    parameters: Dict[str, Any]
