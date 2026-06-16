# Agentic AI Research Assistant

A presentable end-to-end Agentic AI project that can plan a research task, search uploaded notes, summarize findings, and generate an action-oriented report.

## Why this project?

This project demonstrates modern GenAI engineering concepts:

- Agent-style task planning
- Tool-based reasoning flow
- Document search over local knowledge
- Report generation
- FastAPI backend
- Streamlit frontend
- Clean, GitHub-ready structure

## Architecture

```text
User Question
   ↓
Streamlit UI
   ↓
FastAPI Backend
   ↓
Agent Planner
   ↓
Tools: document_search, summarizer, action_generator
   ↓
Final Research Report
```

## Features

- Ask research questions
- Upload or use sample knowledge files
- Agent creates a step-by-step plan
- Searches relevant documents
- Generates summary and action points
- Provides simple confidence score

## Tech Stack

- Python
- FastAPI
- Streamlit
- Pydantic
- Uvicorn

## Project Structure

```text
agentic-ai-research-assistant/
├── backend/
│   ├── main.py
│   ├── agent.py
│   ├── tools.py
│   └── schemas.py
├── frontend/
│   └── app.py
├── data/
│   └── sample_knowledge.txt
├── docs/
│   └── architecture.md
├── requirements.txt
└── README.md
```

## How to Run

### 1. Create virtual environment

```bash
python -m venv .venv
```

### 2. Activate environment

Windows:

```bash
.venv\Scripts\activate
```

Mac/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start backend

```bash
uvicorn backend.main:app --reload
```

Backend runs at:

```text
http://127.0.0.1:8000
```

### 5. Start frontend

Open another terminal:

```bash
streamlit run frontend/app.py
```

## Example Questions

- What are the key benefits of agentic AI?
- How can AI improve business research?
- What action plan should a company follow for AI adoption?

## API Endpoint

```http
POST /research
```

Request:

```json
{
  "question": "How can agentic AI improve business workflows?"
}
```

## Future Enhancements

- Add LangGraph workflow
- Add vector database search
- Add OpenAI/Claude integration
- Add PDF upload
- Add source citations
- Add user authentication

## License

MIT
