"""
Tool registry.

Defines all tools available to the AI agent.
"""

from app.tools.tool_schema import ToolSchema


TOOLS = [
    ToolSchema(
        name="open_application",
        description="Open a desktop application like chrome or notepad",
        parameters={
            "app_name": {
                "type": "string",
                "description": "Name of the application to open",
            }
        },
    ),
    ToolSchema(
        name="open_directory",
        description="Open a system directory like Downloads or Documents",
        parameters={
            "directory": {
                "type": "string",
                "description": "Directory name (downloads, documents, desktop)",
            }
        },
    ),
    ToolSchema(
        name="search_files",
        description="Search files in the user's home directory",
        parameters={
            "query": {
                "type": "string",
                "description": "Search keyword",
            },
            "extension": {
                "type": "string",
                "description": "Optional file extension filter like .pdf",
            },
        },
    ),
]

