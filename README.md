# Agentic Blog Generator

A **FastAPI** service that turns a topic into a full blog post using a **LangGraph** workflow, with optional translation into Hindi or French.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?logo=langchain&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Groq](https://img.shields.io/badge/LLM-Groq-F55036)

## Features

- Multi-step generation: SEO-friendly title first, then the article
- Conditional routing to a language-specific translation node
- Structured output with Pydantic for translated posts
- LangGraph Studio support and optional LangSmith tracing

## Workflow

```mermaid
flowchart LR
    S([Start]) --> T[title_creation] --> C[content_generation] --> R{language?}
    R -- none --> E([End])
    R -- hindi --> H[hindi_translation] --> E
    R -- french --> F[french_translation] --> E
```

## Getting started

```bash
git clone https://github.com/Maher-Shamoon/End-to-End-Blog-Generation-Agentic-AI-App.git
cd End-to-End-Blog-Generation-Agentic-AI-App
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp _copy.env .env      # then add your Groq API key
python app.py
```

The API runs at `http://localhost:8000`, with interactive docs at `/docs`.

## Usage

```bash
curl -X POST http://localhost:8000/blogs \
  -H "Content-Type: application/json" \
  -d '{"topic": "Agentic AI", "language": "french"}'
```

| Field | Required | Description |
|---|---|---|
| `topic` | Yes | What the post is about |
| `language` | No | `hindi` or `french`. Leave out for English |

To explore the graph visually in LangGraph Studio, run `langgraph dev`.

## Project structure

```
app.py                      FastAPI app and /blogs endpoint
langgraph.json              LangGraph Studio config
src/
├── graphs/graph_builder.py Topic and language workflows
├── nodes/blog_node.py      Title, content, translation and routing
├── states/blogstate.py     Graph state and Blog schema
└── llms/groqllm.py         Groq LLM setup
```

## Author

**Shamoon Abbas**, AI Engineer · [LinkedIn](https://www.linkedin.com/in/shamoon-abbas) · [GitHub](https://github.com/Maher-Shamoon)
