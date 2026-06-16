from backend.tools import (
    document_search,
    summarize_findings,
    generate_action_points,
    calculate_confidence,
)


def create_plan(question: str) -> list[str]:
    return [
        "Understand the user's research question.",
        "Search the local knowledge base for relevant information.",
        "Extract the strongest findings.",
        "Summarize the findings in simple language.",
        "Generate practical action points.",
    ]


def run_research_agent(question: str) -> dict:
    plan = create_plan(question)
    findings = document_search(question)
    summary = summarize_findings(findings)
    action_points = generate_action_points(question, findings)
    confidence = calculate_confidence(findings)

    return {
        "question": question,
        "plan": plan,
        "findings": findings,
        "summary": summary,
        "action_points": action_points,
        "confidence_score": round(confidence, 2),
    }
