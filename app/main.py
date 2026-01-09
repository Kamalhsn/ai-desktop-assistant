"""
Application entry point.

Uses voice/text input, agent planning, and tool execution.
"""

from app.utils.logger import setup_logger
from app.nlp.agent_planner import AgentPlanner
from app.execution.tool_router import ToolRouter
from app.speech.speech_to_text import SpeechToText


def main() -> None:
    logger = setup_logger()
    planner = AgentPlanner()
    router = ToolRouter()
    speech_engine = SpeechToText()

    logger.info("Voice input mode enabled.")
    logger.info("Application starting...")
    logger.info("Entering agent command loop.")

    running = True

    while running:
        try:
            # --- Voice input ---
            user_input = speech_engine.listen()

            # --- Fallback to text ---
            if not user_input:
                print("⚠️ Voice unavailable. Type your command.")
                user_input = input(">> ").strip()

            if not user_input:
                continue

            if user_input.lower() in ("exit", "quit"):
                logger.info("Exit requested by user.")
                break

            # --- Agent planning ---
            decision = planner.decide(user_input)
            logger.info(f"Agent decision: {decision}")

            # ---- Defensive handling ----
            if not decision:
                print("I couldn't understand that instruction.")
                continue

            # NOTE: normalize single-step into multi-step plan
            if "plan" in decision:
                plan = decision["plan"]
            elif "tool" in decision:
                plan = [decision]
            else:
                print("No executable actions found.")
                continue

            for step in plan:
                running = router.route(step)
                if not running:
                    break

        except KeyboardInterrupt:
            logger.info("Keyboard interrupt received.")
            break
        except Exception as exc:
            logger.exception(f"Unhandled exception: {exc}")

    logger.info("Application shutting down.")


if __name__ == "__main__":
    main()
