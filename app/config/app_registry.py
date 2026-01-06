"""
Central application registry.

Defines which applications are allowed to be launched
and how they are executed on the OS.
"""

APPLICATION_REGISTRY = {
    "notepad": {
        "command": "notepad",
        "description": "Windows Notepad",
    },
    "calculator": {
        "command": "calc",
        "description": "Windows Calculator",
    },
}
