
import logging
import uuid

from langgraph.types import Command
from langgraph.errors import GraphRecursionError

from team import graph


# -----------------------------
# Logging Configuration
# -----------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("team.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


# -----------------------------
# Main Application
# -----------------------------

def main():

    print("\n======================================")
    print("  SWEET CRUMBS AI WORKFORCE")
    print("======================================")
    print("Welcome to Sweet Crumbs Home Bakery!")
    print("Type 'exit' to close the application.")

    while True:

        message = input("\nCustomer request: ").strip()

        if message.lower() in ["exit", "quit"]:
            print("Thank you for using Sweet Crumbs AI Workforce!")
            break

        if not message:
            print("Please enter a message.")
            continue

        # Create a unique conversation ID
        thread_id = str(uuid.uuid4())

        config = {
            "configurable": {
                "thread_id": thread_id
            },
            "recursion_limit": 15
        }

        initial_state = {
            "message": message,
            "done": []
        }

        try:

            # Start the supervisor workflow
            result = graph.invoke(
                initial_state,
                config=config
            )

            # Handle owner approval interruptions
            while result.get("__interrupt__"):

                interrupt_data = result["__interrupt__"][0].value

                print("\n========== OWNER APPROVAL ==========")
                print(interrupt_data["message"])
                print("\nOrder details:")
                print(interrupt_data["order"])
                print("\n" + interrupt_data["question"])

                answer = input("Your decision: ").strip().lower()

                # Resume the paused graph
                result = graph.invoke(
                    Command(resume=answer),
                    config=config
                )

            # Display final response
            print("\n========== FINAL RESPONSE ==========")
            print(result.get("reply", "No response was generated."))

            # Display invoice if one was generated
            if result.get("invoice"):
                print(result["invoice"])

            logger.info(
                "Conversation completed | Thread ID: %s",
                thread_id
            )

        except GraphRecursionError:
            print("The workflow reached its maximum execution limit.")
            logger.exception("Graph recursion limit reached.")

        except Exception as error:
            print(f"An error occurred: {error}")
            logger.exception("Application error.")


# -----------------------------
# Application Entry Point
# -----------------------------

if __name__ == "__main__":
    main()
