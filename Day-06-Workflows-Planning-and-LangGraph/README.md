# Day 6 – Workflows, Planning and LangGraph

## Project: Sweet Crumbs Home Bakery AI Assistant

### Objective
Build a structured AI workflow using LangGraph to route customer messages to specialised AI agents based on their intent.

### Topics Covered
- Workflows vs AI Agents
- Planning Techniques: Chain-of-Thought, ReAct and Plan-and-Execute
- Python-based Intent Routing
- LangGraph State Management
- Nodes and Edges
- START and END
- Conditional Edges
- Graph Visualisation
- Streaming Graph Execution
- Specialised FAQ and Order Agents

### Technologies Used
- Python
- Google Colab
- Groq LLM
- LangChain
- LangGraph
- Pydantic
- Google Sheets
- ChromaDB

### Implemented Components

**1. FAQ Agent**
- Handles customer questions about bakery information.
- Uses the `search_faq` tool to retrieve relevant information from the FAQ knowledge base.

**2. Order Agent**
- Handles customer order-related requests.
- Uses the following tools:
  - `get_price` – checks bakery item prices.
  - `is_open` – checks bakery opening hours.
  - `log_order` – records confirmed orders in Google Sheets.

**3. LangGraph Workflow**
- Maintains workflow state using `TypedDict`.
- Uses nodes for FAQ, order and other messages.
- Uses conditional edges to route messages.
- Executes the appropriate specialised agent.

### Workflow Design

Customer Message → Intent Routing → FAQ Agent / Order Agent / Other Response → Final Reply

### Important Note
The current implementation receives the intent as an input to the workflow. Automatic intent classification has not yet been implemented.

The FAQ knowledge base includes practice data prepared for the workshop. These entries should not be treated as independently verified bakery policies.

### Learning Outcomes
- Understood the difference between workflows and agents.
- Learned how LangGraph manages state, nodes and edges.
- Implemented conditional routing.
- Integrated specialised AI agents into a single workflow.
- Explored graph visualisation and streaming execution.

### Case Study
Sweet Crumbs Home Bakery
