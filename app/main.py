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
    speech = SpeechToText()

    logger.info("Voice input mode enabled.")
    logger.info("Application starting...")
    logger.info("Entering agent command loop.")

    while True:
        try:
            # ---------- INPUT ----------
            user_input = speech.listen()

            if not user_input:
                print("⚠️ Voice unavailable. Type your command.")
                user_input = input(">> ").strip()

            if not user_input:
                continue

            if user_input.lower() in ("exit", "quit"):
                logger.info("Exit requested by user.")
                break

            # ---------- AGENT ----------
            decision = planner.decide(user_input)
            logger.info(f"Agent decision: {decision}")

            if not decision:
                print("I couldn't understand that.")
                continue

            # ---------- EXECUTION ----------
            router.route(decision)

        except KeyboardInterrupt:
            logger.info("Keyboard interrupt received.")
            break

        except Exception as exc:
            logger.exception(f"Unhandled exception: {exc}")

    logger.info("Application shutting down.")


if __name__ == "__main__":
    main()
