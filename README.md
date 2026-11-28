# AI-Powered Product Advisor Agent

A conversational product advisor built with Python, LangChain, LangGraph, and Google Gemini. It recommends products using tool calls and supports multi-turn conversations, conversation summaries, and an HTTP API.

The project runs locally or in Docker. It is deployed on AWS EC2, and GitHub Actions builds the Docker image and deploys updates to EC2 when code is pushed to `main`.

## What it does

- Recommends products from a local product catalogue.
- Uses LangGraph to manage the assistant, tools, routing, and summarization.
- Keeps conversations separate using a `thread_id`.
- Saves conversation checkpoints in SQLite.
- Records user messages and assistant answers with SQLAlchemy.
- Exposes the agent through a FastAPI endpoint.
- Runs in Docker Compose with a persistent volume for SQLite files.
- Uses GitHub Actions for image builds and EC2 deployment.

## Architecture

```mermaid
flowchart TD
    Client[Client] --> API[FastAPI POST /chat]
    API --> Graph[LangGraph agent]
    Graph --> Tools[Product tools]
    Graph --> Checkpoints[SQLite checkpoints]
    API --> Records[SQLAlchemy chat records]
    API --> Docker[Docker container]
    Docker --> EC2[AWS EC2]
    GitHub[GitHub Actions] --> EC2