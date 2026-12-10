
from app.state import HelpdeskState


def classify_issue(state: HelpdeskState) -> dict:
    query = state["user_query"].lower()

    if "wifi" in query or "wi-fi" in query or "internet" in query or "network" in query:
        category = "Network"
    elif "password" in query or "login" in query:
        category = "Authentication"
    elif "laptop" in query or "computer" in query:
        category = "Hardware"
    else:
        category = "General"

    return {
        "category": category
    }


def prioritize_issue(state: HelpdeskState) -> dict:
    query = state["user_query"].lower()

    if "urgent" in query or "server down" in query or "not working" in query:
        priority = "High"
    elif "slow" in query or "sometimes" in query:
        priority = "Medium"
    else:
        priority = "Low"

    return {
        "priority": priority
    }
