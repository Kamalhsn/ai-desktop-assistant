"""
Application registry.

Defines which desktop applications are allowed
and how they are launched.
"""

from pathlib import Path

APPLICATION_REGISTRY = {
    "notepad": {
        "command": "notepad.exe",
        "description": "Windows Notepad text editor",
    },
    "calculator": {
        "command": "calc.exe",
        "description": "Windows Calculator",
    },
    "character map": {
        "command": "charmap.exe",
        "description": "Windows Character Map",
    },
    "chrome": {
        "command": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "description": "Google Chrome browser",
    },
}
