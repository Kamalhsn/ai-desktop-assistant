"""
Agent planner.

Uses LLM to decide which tool to call and with what arguments.
"""

import json
from openai import OpenAI
from app.tools.tool_registry import TOOLS


class AgentPlanner:
    def __init__(self) -> None:
        self.client = OpenAI()

    def decide(self, user_input: str) -> dict | None:
        tools_description = [
            {
                "name": tool.name,
                "description": tool.description,
                "parameters": tool.parameters,
            }
            for tool in TOOLS
        ]

        system_prompt = (
            "You are an AI desktop assistant.\n\n"
            "You MUST choose ONE of the following tools, "
            "using the EXACT tool name and EXACT argument keys.\n\n"
            "Available tools:\n"
            "1. open_application\n"
            "   arguments: {\"app_name\": string}\n\n"
            "2. open_directory\n"
            "   arguments: {\"directory\": string}\n\n"
            "3. search_files\n"
            "   arguments: {\"query\": string, \"extension\": string}\n\n"
            "4. open_file_by_index\n"
            "   arguments: {\"index\": number}\n\n"
            "Rules:\n"
            "- Respond ONLY in valid JSON.\n"
            "- JSON must have exactly two keys: tool, arguments.\n"
            "- Do NOT invent tool names.\n"
            "- Do NOT invent argument keys.\n"
            "- If no tool applies, respond with: {\"tool\": null, \"arguments\": {}}.\n\n"
            "Follow-up rules:\n"
            "- If the user says \"open the first one\", choose tool \"open_file_by_index\" with index=0.\n"
            "- If the user says \"open the second one\", choose tool \"open_file_by_index\" with index=1.\n"
            "- Indexes are zero-based.\n\n"
            "Examples:\n"
            "User: open chrome\n"
            "Response: {\"tool\": \"open_application\", \"arguments\": {\"app_name\": \"chrome\"}}\n\n"
            "User: open downloads\n"
            "Response: {\"tool\": \"open_directory\", \"arguments\": {\"directory\": \"downloads\"}}\n\n"
            "User: search pdf files\n"
            "Response: {\"tool\": \"search_files\", \"arguments\": {\"query\": \"pdf\", \"extension\": \".pdf\"}}"
        )

        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input},
            ],
        )

        content = response.choices[0].message.content.strip()

        try:
            return json.loads(content)
        except json.JSONDecodeError:
            return None
