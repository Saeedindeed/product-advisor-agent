
# AI-Powered Product Advisor Agent

A conversational AI agent built with Python, LangChain, LangGraph, and Google Gemini that delivers personalized product recommendations through intelligent tool calling, stateful conversation management, and automated context summarization.

## Key Features

- Personalized product recommendations based on customer needs.
- LLM-driven tool calling and product catalogue retrieval.
- Graph-based agent orchestration and conditional routing.
- Stateful multi-turn conversations.
- Independent customer sessions using thread IDs.
- Automated and progressive conversation summarization.
- Context optimization through selective message retention.
- Customer contact information collection through conversation.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| LangChain | LLM integration and tool calling |
| LangGraph | Agent orchestration and state management |
| Google Gemini | Large language model |
| MemorySaver | In-memory checkpointing |
| Jupyter Notebook | Experimentation and validation |
| UV | Dependency and environment management |
| JSON | Product catalogue storage |

## Agent Architecture

```mermaid
flowchart TD
    A([Start]) --> B[Assistant]
    B --> C{Routing Decision}
    C -->|Tool call required| D[Product Tools]
    D --> B
    C -->|12 or more messages| E[Summarization]
    C -->|Response complete| F([End])
    E --> F
```

The assistant analyzes customer requirements, retrieves relevant product information through tools, and generates context-aware recommendations.

Conditional routing determines whether the agent needs to execute a tool, summarize the conversation, or complete the current interaction.

## Memory Management

The agent implements three complementary mechanisms:

### Short-Term Memory

LangGraph checkpointing maintains conversation state across multiple interactions.

### Session Isolation

Unique thread IDs allow multiple customers to interact with the agent while maintaining independent conversation histories.

### Conversation Summarization

When the conversation reaches 12 messages:

1. Older messages are selected for summarization.
2. The previous summary is incorporated into the new summary.
3. Approximately six recent messages are retained.
4. Older messages are removed using RemoveMessage.
5. The assistant receives both the summary and recent conversation history.

The summarization prompt targets a maximum of 120 words while preserving important customer information, product recommendations, preferences, and decisions.

## Project Structure

```text
product-advisor-agent/
├── data/
│   └── products.json
├── graph.py
├── nodes.py
├── prompts.py
├── state.py
├── tools.py
├── utils.py
├── main.py
├── test.py
├── product_advisor_agent.ipynb
├── langgraph.json
├── pyproject.toml
├── uv.lock
├── .python-version
├── .env.example
├── .gitignore
└── README.md
```

## Installation

### Prerequisites

- Python 3.14
- UV package manager
- Google Gemini API key

### Install Dependencies

```bash
uv sync --locked
```

### Configure Environment Variables

Create a `.env` file in the project root:

```env
MODEL_NAME=gemini-3.1-flash-lite
GOOGLE_API_KEY=your_api_key_here
GOOGLE_GENAI_USE_VERTEXAI=false
```

Never commit API keys or environment secrets.

### Run the Baseline Test

```bash
uv run python test.py
```

### Explore the Stateful Agent

Open `product_advisor_agent.ipynb` in Jupyter or VS Code and select the project's virtual environment as the notebook kernel.

The notebook demonstrates agent execution, checkpointing, session isolation, and progressive conversation summarization.

## Testing and Validation

| Test | Result |
|---|---|
| Product catalogue retrieval | Passed |
| Product recommendation | Passed |
| Multi-turn conversation | Passed |
| Conversation recall | Passed |
| Independent customer sessions | Passed |
| Conversation summarization | Passed |
| Progressive summarization | Passed |
| Safe message retention in tested conversations | Passed |

During the tested summarization cycles, the retained conversation history was reduced from 12 to 6 messages, representing a 50% reduction in message count while preserving relevant conversational context.

Both generated summaries remained within the requested 120-word limit.

## Current Limitations

- Checkpoints are stored in memory and do not survive application restarts.
- Summary length is controlled through prompting rather than strict programmatic enforcement.
- Structured customer information extraction is not yet implemented.
- The agent does not process actual payments or orders.
- The product catalogue is stored locally in JSON format.

## Future Enhancements

- Persistent checkpoint storage.
- Structured customer information extraction.
- Customer data validation.
- Database-backed product catalogue.
- Human-in-the-loop workflows.
- Production API deployment.

## Acknowledgements

Developed and extended as part of practical Agentic AI training, building upon a course starter implementation.
