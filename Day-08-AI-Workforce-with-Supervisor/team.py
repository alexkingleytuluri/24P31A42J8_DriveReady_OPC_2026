
from typing import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from tools import llm
from agents import (
    sales,
    marketing,
    owner_approval,
    operations,
    decline
)


# -----------------------------
# Shared Team State
# -----------------------------

class TeamState(TypedDict, total=False):
    message: str
    reply: str
    order: dict
    approved: bool
    invoice: str
    post: str
    done: list
    next: str


# -----------------------------
# Supervisor
# -----------------------------

def supervisor(state: TeamState) -> dict:
    """Choose the next worker for the customer request."""

    done = state.get("done", [])

    # An order has already received an owner decision.
    if "approved" in state:
        return {"next": "FINISH"}

    # Marketing task is complete.
    if "marketing" in done:
        return {"next": "FINISH"}

    # Sales answered a question without creating an order.
    if "sales" in done and not state.get("order"):
        return {"next": "FINISH"}

    # A complete order needs owner approval.
    if state.get("order") and "sales" in done:
        return {"next": "owner_approval"}

    # Simple Python routing for clear requests.
    message = state.get("message", "").lower()

    marketing_keywords = [
        "promotional post",
        "marketing",
        "advertisement",
        "social media post",
        "promote"
    ]

    if any(word in message for word in marketing_keywords):
        return {"next": "marketing"}

    # Use the LLM only for requests not matched above.
    prompt = f"""
You are the supervisor of Sweet Crumbs Home Bakery.

Choose exactly one worker for this request.

Customer message: {message}

Available workers:
- sales: Customer questions, FAQs, prices and cake orders.
- marketing: Promotional content and advertisements.
- FINISH: Only if the request has already been handled.

Reply with ONLY one word:
sales
marketing
FINISH
"""

    response = llm.invoke(prompt)
    decision = response.content.strip().lower()

    if "marketing" in decision:
        next_worker = "marketing"
    elif "finish" in decision:
        next_worker = "FINISH"
    else:
        next_worker = "sales"

    return {"next": next_worker}


# -----------------------------
# Routing
# -----------------------------

def route_supervisor(state: TeamState) -> str:
    return state.get("next", "FINISH")


def route_approval(state: TeamState) -> str:
    if state.get("approved"):
        return "operations"

    return "decline"


# -----------------------------
# Build Graph
# -----------------------------

builder = StateGraph(TeamState)

builder.add_node("supervisor", supervisor)
builder.add_node("sales", sales)
builder.add_node("marketing", marketing)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "supervisor")

builder.add_conditional_edges(
    "supervisor",
    route_supervisor,
    {
        "sales": "sales",
        "marketing": "marketing",
        "owner_approval": "owner_approval",
        "FINISH": END
    }
)

builder.add_edge("sales", "supervisor")
builder.add_edge("marketing", "supervisor")

builder.add_conditional_edges(
    "owner_approval",
    route_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("operations", "supervisor")
builder.add_edge("decline", "supervisor")


memory = InMemorySaver()

graph = builder.compile(
    checkpointer=memory
)
