
from typing import Literal
from typing_extensions import TypedDict

from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, MENU, save_order


# 1. Define the order structure
class Order(BaseModel):
    """A cake order taken from a customer's message."""

    name: str = Field(description="Customer's first name")

    item: Literal[
        "plum cake",
        "chocolate cake",
        "cupcake"
    ] = Field(description="Menu item")

    qty: int = Field(description="How many", ge=1)

    date: str = Field(description="Pickup date as the customer said it")

    eggless: bool = Field(description="True if the customer asked for eggless")


# 2. Define the workflow state
class BakeryState(TypedDict, total=False):
    message: str
    order: dict
    approved: bool
    reply: str


# 3. Create structured output extractor
extractor = llm.with_structured_output(Order)


# 4. Sales node
def sales(state: BakeryState) -> dict:

    order = extractor.invoke(state["message"])

    return {
        "order": {
            **order.model_dump(),
            "total": MENU[order.item] * order.qty
        }
    }


# 5. Owner approval node
def owner_approval(state: BakeryState) -> dict:

    decision = interrupt({
        "question": "Approve this order?",
        "order": state["order"]
    })

    return {
        "approved": str(decision).strip().lower() in ("yes", "y")
    }


# 6. Operations node
def operations(state: BakeryState) -> dict:

    o = state["order"]

    save_order(o)

    return {
        "reply": (
            f"Confirmed, {o['name']}! "
            f"{o['qty']} x {o['item']} for {o['date']}, "
            f"Rs {o['total']}."
        )
    }


# 7. Decline node
def decline(state: BakeryState) -> dict:

    return {
        "reply": (
            "Sorry, we can't confirm this order right now. "
            "The owner will contact you shortly."
        )
    }


# 8. Decide the next node
def after_approval(state: BakeryState) -> str:

    return "operations" if state["approved"] else "decline"


# 9. Build the graph
builder = StateGraph(BakeryState)

builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("operations", END)
builder.add_edge("decline", END)


# 10. Compile with memory checkpointing
graph = builder.compile(checkpointer=InMemorySaver())
