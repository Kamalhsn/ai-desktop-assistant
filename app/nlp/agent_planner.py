"""
Agent planner.

Uses LLM to decide which tool(s) to call and with what arguments.
Supports multi-step planning with strict JSON enforcement.
"""

import json
import logging
from openai import OpenAI
from app.tools.tool_registry import TOOLS


class AgentPlanner:
    def __init__(self) -> None:
        self.client = OpenAI()
        self.logger = logging.getLogger(__name__)

    def decide(self, user_input: str) -> dict:
        system_prompt = (
            "You are an AI desktop assistant responsible for planning actions.\n\n"

            "You have access to the following tools:\n"
            "1. open_application\n"
            "   arguments: {\"app_name\": string}\n\n"
            "2. open_directory\n"
            "   arguments: {\"directory\": string}\n\n"
            "3. search_files\n"
            "   arguments: {\"query\": string, \"extension\": string}\n\n"
            "4. open_file_by_index\n"
            "   arguments: {\"index\": number}\n\n"
            "5. system_media_control\n"
            "   arguments: {\"action\": string}\n\n"

            "CRITICAL RULES FOR PLANNING:\n"
            "1. If the user instruction contains the word \"and\",\n"
            "   you MUST decompose it into multiple steps.\n\n"
            "2. NEVER return only a partial plan.\n"
            "   If multiple actions are mentioned, ALL must be included.\n\n"
            "3. If one action is unclear, still return the other valid actions.\n\n"
            "4. ALWAYS return a JSON object with a \"plan\" key.\n"
            "   Never return null, empty, or plain text.\n\n"
            "5. If you are unsure, return the closest reasonable interpretation.\n\n"

            "STRICT OUTPUT FORMAT:\n"
            "- Respond ONLY with valid JSON.\n"
            "- The JSON MUST contain a single key: \"plan\".\n"
            "- \"plan\" MUST be a list of steps.\n"
            "- Each step MUST have exactly two keys: \"tool\" and \"arguments\".\n"
            "- Do NOT invent tool names.\n"
            "- Do NOT invent argument keys.\n"
            "- Preserve the order of execution.\n\n"

            "FOLLOW-UP RULES:\n"
            "- \"open the first/second/third file\" →\n"
            "  tool: open_file_by_index\n"
            "  arguments: {\"index\": 0/1/2}\n\n"
            "- \"open the last file\" →\n"
            "  tool: open_last_file\n\n"
            "- \"open it again\" →\n"
            "  repeat last applicable action using session memory\n\n"
            "- Ordinals must be converted to zero-based indices\n\n"

            "Media rules:\n"
            "- \"volume up\" → system_media_control → {\"action\": \"volume_up\"}\n"
            "- \"volume down\" → system_media_control → {\"action\": \"volume_down\"}\n"
            "- \"mute system\" → system_media_control → {\"action\": \"mute\"}\n"
            "- \"unmute\" → system_media_control → {\"action\": \"unmute\"}\n\n"

            "Examples:\n"
            "User: open chrome\n"
            "Response:\n"
            "{\n"
            "  \"plan\": [\n"
            "    {\"tool\": \"open_application\", \"arguments\": {\"app_name\": \"chrome\"}}\n"
            "  ]\n"
            "}\n\n"

            "User: open downloads\n"
            "Response:\n"
            "{\n"
            "  \"plan\": [\n"
            "    {\"tool\": \"open_directory\", \"arguments\": {\"directory\": \"downloads\"}}\n"
            "  ]\n"
            "}\n\n"

            "User: search pdf files\n"
            "Response:\n"
            "{\n"
            "  \"plan\": [\n"
            "    {\"tool\": \"search_files\", \"arguments\": {\"query\": \"pdf\", \"extension\": \".pdf\"}}\n"
            "  ]\n"
            "}\n\n"

            "User: mute system and open documents\n"
            "Response:\n"
            "{\n"
            "  \"plan\": [\n"
            "    {\"tool\": \"system_media_control\", \"arguments\": {\"action\": \"mute\"}},\n"
            "    {\"tool\": \"open_directory\", \"arguments\": {\"directory\": \"documents\"}}\n"
            "  ]\n"
            "}\n\n"

            "User: lower volume and open chrome\n"
            "Response:\n"
            "{\n"
            "  \"plan\": [\n"
            "    {\"tool\": \"system_media_control\", \"arguments\": {\"action\": \"volume_down\"}},\n"
            "    {\"tool\": \"open_application\", \"arguments\": {\"app_name\": \"chrome\"}}\n"
            "  ]\n"
            "}\n\n"

            "User: open the third one\n"
            "Response:\n"
            "{\n"
            "  \"plan\": [\n"
            "    {\"tool\": \"open_file_by_index\", \"arguments\": {\"index\": 2}}\n"
            "  ]\n"
            "}\n"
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
            result = json.loads(content)

            # ---- Basic validation ----
            if "plan" in result and len(result["plan"]) == 1:
                # Retry once for compound commands
                if " and " in user_input.lower():
                    self.logger.warning(
                        "Single-step plan detected for compound command. Retrying."
                    )
                    return self.decide(user_input)

            return result

        except json.JSONDecodeError:
            self.logger.error("Planner returned invalid JSON.")
            return {"plan": []}
