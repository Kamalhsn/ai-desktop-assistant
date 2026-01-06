"""
Centralized application configuration.

All configurable parameters must be defined here.
No hardcoded values should exist in business logic.
"""

from pathlib import Path

# ----------------------------
# Application Paths
# ----------------------------

BASE_DIR = Path(__file__).resolve().parents[2]
LOG_DIR = BASE_DIR / "logs"

# ----------------------------
# Application Settings
# ----------------------------

APP_NAME = "AI Desktop Assistant"
ENVIRONMENT = "development"

# ----------------------------
# Logging Configuration
# ----------------------------

LOG_LEVEL = "INFO"
LOG_FILE_NAME = "app.log"
