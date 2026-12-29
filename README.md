# AI Coding Practice

A small Python project for experimenting with AI chat applications. The current example is a Streamlit chat interface backed by LangGraph and Groq, with optional Tavily web search.

## Features

- Interactive Streamlit chat UI
- LangGraph-based conversational flow
- Groq-hosted chat model
- Optional Tavily web search
- Environment-based API key configuration

## Requirements

- Python 3.15 or newer
- [uv](https://docs.astral.sh/uv/) (recommended)
- A Groq API key
- A Tavily API key (optional, for web search)

## Setup

Clone the repository and enter the project directory:

```powershell
git clone <repository-url>
cd AI-Coding-practice
```

Create a local environment file:

```powershell
Copy-Item .env.example .env
```

If `.env.example` is not present, create `.env` manually and add:

```dotenv
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Install dependencies:

```powershell
uv sync
```

`TAVILY_API_KEY` is optional. Without it, the chatbot runs without web search.

## Run the chatbot

From the repository root:

```powershell
uv run streamlit run AICode/BasicChatbot/app.py
```

The Streamlit app will open in your browser. Enter a message in the chat box to begin.

## Project structure

```text
AI-Coding-practice/
├── AICode/
│   ├── BasicChatbot/
│   │   ├── app.py          # Streamlit interface
│   │   ├── chatbot.py      # LangGraph chatbot implementation
│   │   └── chatbot.ipynb   # Notebook experiment
│   └── requirment.txt      # Legacy dependency list
├── src/
│   └── coding_practice/
├── pyproject.toml
├── uv.lock
└── README.md
```

## Environment variables

| Variable | Required | Description |
| --- | --- | --- |
| `GROQ_API_KEY` | Yes | API key used to call the Groq chat model |
| `TAVILY_API_KEY` | No | API key used for optional Tavily web search |

Never commit `.env` or API keys. The included `.gitignore` excludes local environment files and virtual environments.

## Notes

- API keys and other secrets should remain in your local `.env` file.
- Virtual environments, Python caches, build output, editor settings, and Jupyter checkpoints are ignored.