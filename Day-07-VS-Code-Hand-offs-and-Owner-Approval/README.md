# Day 7 — VS Code, Hand-offs and Owner Approval

## Project Overview

This project demonstrates a bakery order-management workflow using Python, LangGraph, Groq, and Pydantic.

A customer sends an order in natural language. The AI extracts the order details into a structured format, and the workflow pauses for owner approval. Only approved orders are saved to the CSV file.

## Technologies Used

- Python
- LangGraph
- LangChain Groq
- Pydantic
- python-dotenv
- CSV

## Workflow Architecture

1. **Sales Node:** Extracts customer details using Groq and validates the order structure with Pydantic.
2. **Owner Approval Node:** Uses LangGraph's `interrupt()` to pause the workflow and request owner approval.
3. **Operations Node:** Saves the approved order to `data/orders.csv`.
4. **Decline Node:** Returns a rejection message without saving the order.

## Menu

| Item | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 |

## Key Concepts Learned

- Creating a local Python project in VS Code.
- Organizing code into separate modules.
- Loading API keys using environment variables.
- Defining structured data with Pydantic.
- Building workflows using LangGraph.
- Implementing human-in-the-loop approval with `interrupt()`.
- Resuming paused workflows using `Command(resume=...)`.
- Using `InMemorySaver` for checkpointing.
- Assigning unique thread IDs to conversations.
- Saving approved orders using CSV.

## Setup Instructions

1. Create and activate a Python virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file and add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key
```

4. Run the application:

```bash
python app.py
```

## Experiments and Observations

### Test 1 — Approved Order

Input: `I'm Ravi, I want 2 eggless plum cakes for 24 Dec.`

- Extracted the order successfully.
- Owner approved the order.
- The order was saved to the CSV file.
- Total: ₹1000.

### Test 2 — Rejected Order

Input: `I'm Alex, I want 3 chocolate cakes for 25 Dec.`

- Extracted the order successfully.
- Owner rejected the order.
- The order was not saved.

### Test 3 — Invalid Menu Item

Input: `I am John, I want 3 donuts for Friday.`

- The model understood that donuts were unavailable.
- However, Groq returned a natural-language response instead of the required structured-output tool call.
- The application caught the resulting error.
- No order was saved.

**Observation:** This was a structured-output/tool-calling failure, not a Pydantic validation failure.

### Test 4 — Duplicate Save Experiment

A temporary experiment placed the CSV save operation before the `interrupt()` call.

After resuming the workflow, the same order was saved twice.

**Observation:** Code before an interrupt can execute again when the interrupted node resumes. Side effects such as saving orders should therefore happen after approval, inside the Operations node.

The original workflow was restored after the experiment.

## Limitations

- The application is a workshop prototype.
- It does not yet ask follow-up questions when order details are missing.
- Structured-output tool calls may occasionally fail.
- `InMemorySaver` does not preserve checkpoint data after the application process stops.
- The menu and prices are demonstration data.

## Security

- API keys are stored in `.env`.
- `.env` and `.venv` are excluded from Git.
- Generated CSV order data is excluded from Git.
- Only approved orders are saved.

## Conclusion

This project demonstrates how an AI-powered workflow can combine structured extraction, human approval, checkpointing, and controlled execution to manage bakery orders safely.
