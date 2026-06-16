from pathlib import Path
from typing import List

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "sample_knowledge.txt"


def load_knowledge() -> str:
    if DATA_PATH.exists():
        return DATA_PATH.read_text(encoding="utf-8")
    return ""


def document_search(question: str) -> List[str]:
    """Simple keyword-based document search.

    This is intentionally lightweight so the project can run without API keys.
    It can later be replaced with vector search using ChromaDB, FAISS, or Azure AI Search.
    """
    knowledge = load_knowledge()
    sentences = [s.strip() for s in knowledge.replace("\n", " ").split(".") if s.strip()]
    keywords = {word.lower().strip("?,.!:") for word in question.split() if len(word) > 3}

    scored = []
    for sentence in sentences:
        score = sum(1 for word in keywords if word in sentence.lower())
        if score > 0:
            scored.append((score, sentence))

    scored.sort(reverse=True, key=lambda item: item[0])
    return [sentence for _, sentence in scored[:5]] or sentences[:3]


def summarize_findings(findings: List[str]) -> str:
    if not findings:
        return "No relevant information was found in the available knowledge base."
    return " ".join(findings[:3]) + "."


def generate_action_points(question: str, findings: List[str]) -> List[str]:
    base_actions = [
        "Identify the business problem clearly before selecting AI tools.",
        "Prepare a trusted knowledge base or dataset for the assistant.",
        "Start with a small proof of concept and measure response quality.",
        "Add human review for important business decisions.",
        "Track accuracy, usefulness, and user feedback continuously.",
    ]
    if "agent" in question.lower():
        base_actions.insert(1, "Define the tools the AI agent is allowed to use.")
    return base_actions[:5]


def calculate_confidence(findings: List[str]) -> float:
    if not findings:
        return 0.25
    return min(0.95, 0.45 + len(findings) * 0.1)
