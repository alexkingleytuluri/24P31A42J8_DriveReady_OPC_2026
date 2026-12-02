
import os
from datetime import datetime

import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_groq import ChatGroq


# Load environment variables from .env
load_dotenv()

# Initialize the Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    max_retries=3
)


# Bakery menu and prices
MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}


# -----------------------------
# ChromaDB FAQ Knowledge Base
# -----------------------------

client = chromadb.PersistentClient(path="data/chroma")

embedding_function = DefaultEmbeddingFunction()

faq_collection = client.get_or_create_collection(
    name="sweet_crumbs_faq",
    embedding_function=embedding_function
)

faq_data = [
    ("faq1", "What are your bakery opening hours?",
     "We are open Monday to Saturday from 9 AM to 8 PM, and Sunday from 10 AM to 6 PM."),

    ("faq2", "Do you make eggless cakes?",
     "Yes, all our cakes have eggless versions."),

    ("faq3", "How early should I place an order?",
     "Please place cake orders at least 24 hours in advance."),

    ("faq4", "What cakes are available?",
     "We offer plum cakes, chocolate cakes, and cupcakes."),

    ("faq5", "What is the price of plum cake?",
     "A plum cake costs Rs. 500."),

    ("faq6", "What is the price of chocolate cake?",
     "A chocolate cake costs Rs. 650."),

    ("faq7", "What is the price of cupcakes?",
     "Each cupcake costs Rs. 80."),

    ("faq8", "Can I order multiple cakes?",
     "Yes, customers can order multiple cakes. The total depends on the quantity and cake type."),

    ("faq9", "Can I customize my cake?",
     "Please contact the bakery owner to discuss customization requests."),

    ("faq10", "Do you accept last-minute orders?",
     "Cake orders require at least 24 hours' notice."),

    ("faq11", "Are your cakes freshly prepared?",
     "We bake our products to order."),

    ("faq12", "How can I confirm my order?",
     "Share your name, cake type, quantity, required date, and eggless preference. The bakery owner must confirm the order.")
]


# Add FAQ documents only when the collection is empty
if faq_collection.count() == 0:
    faq_collection.add(
        ids=[item[0] for item in faq_data],
        documents=[item[2] for item in faq_data],
        metadatas=[
            {"question": item[1]}
            for item in faq_data
        ]
    )


# -----------------------------
# Bakery Tools
# -----------------------------

@tool
def get_price(item: str, qty: int = 1) -> str:
    """Get the price of a bakery item for a given quantity."""

    item = item.lower().strip()

    if item not in MENU:
        return "Sorry, that item is not available on our menu."

    if qty < 1:
        return "Quantity must be at least 1."

    total = MENU[item] * qty

    return f"{qty} {item}(s) cost Rs. {total}."


@tool
def is_open(day: str) -> str:
    """Check the bakery opening hours for a given day of the week."""

    day = day.strip().lower()

    if day == "sunday":
        return "We are open on Sunday from 10 AM to 6 PM."

    if day in [
        "monday", "tuesday", "wednesday",
        "thursday", "friday", "saturday"
    ]:
        return "We are open from 9 AM to 8 PM."

    return "Please provide a valid day of the week."


@tool
def search_faq(question: str) -> str:
    """Search the bakery FAQ knowledge base for relevant information."""

    results = faq_collection.query(
        query_texts=[question],
        n_results=3
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    if not documents:
        return "I could not find relevant information in the bakery FAQ."

    answers = []

    for document, metadata in zip(documents, metadatas):
        faq_question = metadata.get("question", "Related FAQ")
        answers.append(
            f"Question: {faq_question}\nAnswer: {document}"
        )

    return "\n\n".join(answers)


# -----------------------------
# Order Storage
# -----------------------------


def save_order(order):
    """Save an approved order with its calculated total."""

    import csv
    import os

    os.makedirs("data", exist_ok=True)

    file_path = "data/orders.csv"

    prices = {
        "plum cake": 500,
        "chocolate cake": 650,
        "cupcake": 80
    }

    item = order["item"]
    qty = int(order["qty"])

    total = prices[item] * qty

    file_exists = os.path.exists(file_path)

    with open(file_path, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "name",
                "item",
                "qty",
                "date",
                "eggless",
                "total"
            ]
        )

        if not file_exists or os.path.getsize(file_path) == 0:
            writer.writeheader()

        writer.writerow({
            "name": order["name"],
            "item": item,
            "qty": qty,
            "date": order["date"],
            "eggless": order["eggless"],
            "total": total
        })

    return f"Order saved successfully. Total: Rs. {total}"
