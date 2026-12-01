# One Person Company – AI Agents Workshop

**Author:** Alex Kingley Tuluri  
**Roll Number:** 24P31A42J8  
**Institution:** Aditya University – Department of Technology Transfer (DoTT)  
**Workshop Duration:** November 23 – December 5, 2026  
**Project:** Sweet Crumbs Home Bakery

---

## About This Repository

This repository documents my daily learning, practical implementations and project development during the One Person Company – AI Agents Workshop.

Throughout the workshop, I am building an AI-powered business assistant for **Sweet Crumbs Home Bakery**, learning how to use Large Language Models, prompt engineering, Python, LangChain, AI agents, memory systems, Retrieval-Augmented Generation (RAG) and multi-agent workflows.

Each day's folder contains the practical implementation, documentation and learning outcomes.

## Daily Progress

| Day | Topic | Status |
|---|---|---|
| Day 1 | LLMs and First API Call | Completed |
| Day 2 | Prompts, Memory and Python | Completed |
| Day 3 | Your First Agent – LangChain | Completed |
| Day 4 | Tools, Structured Output and Google Sheets | Completed |
| Day 5 | Memory and Retrieval-Augmented Generation (RAG) | Completed |
| Day 6 | Workflows, Planning and LangGraph | Completed |
| Day 7 | VS Code, Hand-offs and Owner Approval | Completed |
| Day 8 | Upcoming Workshop Session | Pending |
| Day 9 | Upcoming Workshop Session | Pending |
| Day 10 | Upcoming Workshop Session | Pending |
| Day 11 | Upcoming Workshop Session | Pending |
| Day 12 | Upcoming Workshop Session | Pending |

## Repository Structure

```text
24P31A42J8_DriveReady_OPC_2026/
│
├── Day-01-LLMs-and-First-API/
│   ├── Day1_LLMs_and_First_API_Call.ipynb
│   └── README.md
│
├── Day-02-Prompts-Memory-and-Python/
│   ├── Day2_Prompts_Memory_and_Python.ipynb
│   └── README.md
│
├── Day-03-First-Agent-and-LangChain/
│   ├── Day3_First_Agent_and_LangChain.ipynb
│   ├── tests.csv
│   └── README.md
│
├── Day-04-Tools-Structured-Output-Google-Sheets/
│   ├── Day4_Tools_Structured_Output_Google_Sheets.ipynb
│   ├── sweet_crumbs_facts.txt
│   └── README.md
│
├── Day-05-Memory-and-RAG/
│   ├── Day5_Memory_and_RAG.ipynb
│   └── README.md
│
├── Day-06-Workflows-Planning-and-LangGraph/
│   ├── Day6_Workflows_Planning_and_LangGraph.ipynb
│   └── README.md
│
├── Day-07-VS-Code-Hand-offs-and-Owner-Approval/
│   ├── app.py
│   ├── graph.py
│   ├── tools.py
│   ├── requirements.txt
│   ├── .gitignore
│   ├── README.md
│   └── data/
│       └── .gitkeep
│
└── README.md
```

## Technologies and Tools

- Python
- Google Colab
- Visual Studio Code
- Groq API
- Large Language Models (LLMs)
- Prompt Engineering
- LangChain
- LangGraph
- Pydantic
- ChromaDB
- Embeddings and Semantic Search
- Retrieval-Augmented Generation (RAG)
- Google Sheets
- gspread
- Python CSV module
- Environment Variables and python-dotenv
- Git and GitHub

## Learning Goals

- Understand LLMs and Generative AI.
- Develop effective prompts.
- Work with conversation history and memory.
- Build applications using Python and LangChain.
- Create AI agents with tools.
- Implement structured output using Pydantic.
- Integrate AI applications with external services.
- Understand embeddings, vector databases and semantic search.
- Implement Retrieval-Augmented Generation (RAG).
- Understand the difference between workflows and autonomous agents.
- Build structured workflows using LangGraph.
- Work with graph state, nodes, edges and conditional routing.
- Integrate specialised AI agents into a common workflow.
- Develop local AI applications using VS Code.
- Implement human-in-the-loop approval using LangGraph interrupts.
- Resume paused workflows using `Command(resume=...)`.
- Use checkpointing and unique thread IDs.
- Perform controlled execution of business operations after human approval.
- Save approved customer orders using CSV files.

## Business Use Case

### Sweet Crumbs Home Bakery

The project explores how AI can support a small home bakery through customer interactions, product information, order-related workflows and business assistance.

The practical implementations developed so far include:

- AI-powered bakery chatbot.
- Prompt engineering and conversation memory.
- LangChain-based AI agent.
- Custom tools for product pricing and opening hours.
- Customer order validation and logging.
- Structured order extraction using Pydantic.
- Google Sheets integration for storing customer orders.
- Conversation memory using LangGraph checkpointers and thread IDs.
- FAQ knowledge base creation and storage using ChromaDB.
- Semantic search and document retrieval.
- RAG-powered FAQ search tool integrated into the bakery AI agent.
- Understanding workflows, planning techniques and agent-based task execution.
- Building a LangGraph workflow with state management, nodes and conditional edges.
- Creating specialised FAQ and Order Agents.
- Integrating specialised agents into a common bakery assistant workflow.
- Exploring graph visualisation and streaming execution.
- Developing a local Python bakery order-management application in VS Code.
- Extracting customer orders into structured Pydantic models.
- Implementing owner approval using LangGraph `interrupt()`.
- Resuming paused workflows using `Command(resume=...)`.
- Separating Sales, Owner Approval, Operations and Decline responsibilities into workflow nodes.
- Saving orders only after owner approval.
- Testing approved orders, rejected orders, invalid menu items and duplicate-save behaviour.

**Note:** Some FAQ policies used for the Day 5 RAG implementation are practice data from the workshop tutorial and are not all verified real-world policies of Sweet Crumbs Home Bakery.

The Day 6 workflow currently receives the customer intent as an input; automatic intent classification is a potential future improvement.

The Day 7 implementation is a workshop prototype. It uses in-memory checkpointing and local CSV storage. Structured-output tool calls may occasionally fail, and persistent checkpoint storage is a potential future improvement.

## Progress

This repository is being updated regularly with daily workshop implementations, source code, documentation and learning outcomes.

**Current Progress: 7 out of 12 days completed.**

---

**Developed and maintained by Alex Kingley Tuluri**  
**Roll Number: 24P31A42J8**  
**Aditya University – DoTT**
