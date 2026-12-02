
import re
from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt

from tools import (
    llm,
    get_price,
    is_open,
    search_faq,
    save_order
)


# =========================================================
# 1. ORDER DATA MODELS
# =========================================================

class Order(BaseModel):
    name: str
    item: Literal["plum cake", "chocolate cake", "cupcake"]
    qty: int = Field(ge=1)
    date: str
    eggless: bool


class OrderCheck(BaseModel):
    complete: bool
    order: Optional[Order] = None


# =========================================================
# 2. ORDER EXTRACTION
# =========================================================

def extract_order(message: str):
    """
    Extract complete order details from a customer's message.

    An order is returned only when all required details
    are available and valid.
    """

    text = message.lower()

    # Customer name
    name_match = re.search(
        r"(?:my name is|i am|this is)\s+([a-z]+(?:\s+[a-z]+)?)",
        message,
        re.IGNORECASE
    )

    # Cake item
    item = None

    if re.search(r"\bplum\s+cakes?\b", text):
        item = "plum cake"

    elif re.search(r"\bchocolate\s+cakes?\b", text):
        item = "chocolate cake"

    elif re.search(r"\bcupcakes?\b", text):
        item = "cupcake"

    # Quantity
    qty_match = re.search(
        r"\b(\d+)\s+(?:plum\s+cakes?|chocolate\s+cakes?|cupcakes?)\b",
        text
    )

    # Required date
    date_match = re.search(
        r"\b(\d{1,2}\s+[A-Za-z]+\s+\d{4}|\d{4}-\d{2}-\d{2})\b",
        message
    )

    order_date = None

    if date_match:
        date_text = date_match.group(1)

        for date_format in (
            "%d %B %Y",
            "%d %b %Y",
            "%Y-%m-%d"
        ):
            try:
                order_date = datetime.strptime(
                    date_text,
                    date_format
                ).strftime("%Y-%m-%d")

                break

            except ValueError:
                continue

    # Egg preference
    if re.search(r"\b(not eggless|regular)\b", text):
        eggless = False

    elif "eggless" in text:
        eggless = True

    else:
        eggless = None

    # Check whether all required details are available
    if not all([
        name_match,
        item,
        qty_match,
        order_date,
        eggless is not None
    ]):
        return None

    try:
        order = Order(
            name=name_match.group(1).strip().title(),
            item=item,
            qty=int(qty_match.group(1)),
            date=order_date,
            eggless=eggless
        )

        return order.model_dump()

    except Exception:
        return None


# =========================================================
# 3. SALES AGENT
# =========================================================

sales_agent = create_agent(
    model=llm,
    tools=[
        get_price,
        is_open,
        search_faq
    ],
    system_prompt="""
You are the Sales and Customer Support Agent
for Sweet Crumbs Home Bakery.

Your responsibilities:

1. Answer customer questions politely.
2. Use search_faq to answer bakery-related questions.
3. Use get_price when customers ask about prices.
4. Use is_open when customers ask about business hours.
5. Collect order details:
   - Customer name
   - Cake item
   - Quantity
   - Required date
   - Eggless preference

Available products:
- Plum cake
- Chocolate cake
- Cupcake

Rules:
- Never invent prices or business information.
- All cakes have eggless versions.
- Orders require at least 24 hours' notice.
- Never claim that an order is confirmed.
- The owner must approve every order.
- If information is missing, politely ask the customer.
- Keep responses under 60 words.
"""
)


def sales(state):

    message = state["message"]

    # Generate customer-facing response
    response = sales_agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": message
            }
        ]
    })

    reply = response["messages"][-1].content

    # Extract order details using Python validation
    order_data = extract_order(message)

    done = state.get("done", []) + ["sales"]

    # If a complete order is available
    if order_data:

        price_result = get_price.invoke({
            "item": order_data["item"],
            "qty": order_data["qty"]
        })

        return {
            "reply": (
                f"{reply}\n\n"
                f"{price_result}\n\n"
                "Your order details have been collected. "
                "The owner must approve the order before "
                "it is confirmed."
            ),
            "order": order_data,
            "done": done
        }

    return {
        "reply": reply,
        "done": done
    }


# =========================================================
# 4. MARKETING AGENT
# =========================================================

def marketing(state):

    message = state["message"]

    prompt = f"""
You are the Marketing Agent for Sweet Crumbs Home Bakery.

Create a short promotional social media post based on:
{message}

IMPORTANT RULES:
- Only promote these available products:
  Plum cake, chocolate cake, and cupcake.
- Do not mention cookies, bread, loaves, or other products.
- Do not invent prices, discounts, offers, or delivery promises.
- Use attractive and friendly language.
- Keep the post under 40 words.
- Include a suitable call to action.
"""

    response = llm.invoke(prompt)

    post = response.content

    return {
        "post": post,
        "reply": post,
        "done": state.get("done", []) + ["marketing"]
    }


# =========================================================
# 5. OWNER APPROVAL
# =========================================================

def owner_approval(state):

    order = state.get("order", {})

    decision = interrupt({
        "message": "A customer order needs your approval.",
        "order": order,
        "question": "Approve this order? (yes/no)"
    })

    approved = str(decision).strip().lower() in [
        "yes",
        "y",
        "approve",
        "approved"
    ]

    return {
        "approved": approved
    }


# =========================================================
# 6. OPERATIONS AGENT
# =========================================================

def operations(state):

    order = state["order"]

    # Save approved order
    save_order(order)

    # Calculate order total
    price_result = get_price.invoke({
        "item": order["item"],
        "qty": order["qty"]
    })

    invoice = f"""
========== SWEET CRUMBS HOME BAKERY ==========
                 ORDER INVOICE
==============================================

Customer Name : {order['name']}
Item          : {order['item']}
Quantity      : {order['qty']}
Required Date : {order['date']}
Eggless       : {"Yes" if order['eggless'] else "No"}

Total         : {price_result}

Order Status  : Approved
==============================================
Thank you for choosing Sweet Crumbs!
"""

    return {
        "invoice": invoice,
        "reply": "Your order has been approved and saved successfully.",
        "done": state.get("done", []) + ["operations"]
    }


# =========================================================
# 7. DECLINE AGENT
# =========================================================

def decline(state):

    return {
        "reply": (
            "Sorry, your order could not be approved. "
            "Please contact the bakery for further assistance."
        ),
        "done": state.get("done", []) + ["decline"]
    }
