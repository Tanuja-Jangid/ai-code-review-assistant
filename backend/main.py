from fastapi import FastAPI
from backend.agent import run_research_agent
from backend.schemas import ResearchRequest, ResearchResponse

app = FastAPI(
    title="Agentic AI Research Assistant",
    description="A lightweight agentic AI research assistant with planning, search, summarization, and action generation.",
    version="1.0.0",
)


@app.get("/")
def health_check():
    return {"status": "running", "message": "Agentic AI Research Assistant API"}


@app.post("/research", response_model=ResearchResponse)
def research(request: ResearchRequest):
    return run_research_agent(request.question)
