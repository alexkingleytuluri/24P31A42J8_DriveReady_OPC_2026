'''
import sys
from openai import OpenAI
from dotenv import load_dotenv

print(sys.executable)
print("Package imports worked!")
'''

'''import os
from dotenv import load_dotenv

load_dotenv()

if os.getenv("GROQ_API_KEY"):
    print("Groq key loaded.")
else:
    print("Groq key is missing.")'''


import uuid

from langgraph.types import Command
from graph import graph


while True:

    # Get a customer message
    msg = input("\nCustomer (or 'quit'): ").strip()

    if msg.lower() == "quit":
        print("Goodbye!")
        break

    # Create a unique ID for this conversation
    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        }
    }

    try:

        # Start the workflow
        result = graph.invoke(
            {"message": msg},
            config
        )

        # Check whether the workflow is waiting for approval
        if "__interrupt__" in result:

            order = result["__interrupt__"][0].value["order"]

            print(
                f"\nOWNER, approve? "
                f"{order['name']} · "
                f"{order['qty']} x {order['item']} · "
                f"{order['date']} · "
                f"eggless={order['eggless']} · "
                f"Rs {order['total']}"
            )

            # Get owner's decision
            answer = input("yes / no: ")

            # Resume the paused workflow
            result = graph.invoke(
                Command(resume=answer),
                config
            )

        print("\nBot:", result["reply"])

    except Exception as e:

        print(
            "\nBot: Sorry, I couldn't read that order. "
            "Please send name, item, quantity and date."
        )

        print("   (error:", e, ")")
