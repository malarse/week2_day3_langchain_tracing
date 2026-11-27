# Week 2 Day 3 – LangChain App with LangSmith Tracing

## Project Overview
This project demonstrates LangChain application tracing using LangSmith.

## Technologies Used
- Python
- LangChain
- LangSmith
- Ollama
- Qwen 2.5 (0.5B)

## Implementation
Three prompts are executed using LangChain ChatOllama.
The application sends prompts and receives responses from the local Ollama model.

LangSmith tracing is enabled through environment variables.

## LangSmith Configuration
- LANGSMITH_TRACING=true
- LANGSMITH_PROJECT=caie-week2

## Why Ollama?
The assignment specifies ChatOpenAI. Due to unavailable OpenAI API credits, I used Ollama as a free local alternative.

Note: This demonstrates LangSmith tracing, but does not fully satisfy the ChatOpenAI-specific requirement.

## How to Run

1. Install Ollama.
2. Download the model:

   ollama pull qwen2.5:0.5b

3. Install dependencies:

   pip install langchain-ollama langchain-core langsmith python-dotenv

4. Configure LangSmith environment variables in `.env`.
5. Run:

   python traced_app.py

## Screenshots
- langsmith_3_runs.png
- langsmith_run_details.png