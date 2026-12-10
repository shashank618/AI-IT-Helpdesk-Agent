
from langgraph.graph import StateGraph, START, END

from app.state import HelpdeskState
from app.nodes import classify_issue


# Create the graph
workflow = StateGraph(HelpdeskState)

# Register our node
workflow.add_node("classify_issue", classify_issue)

# Define the workflow sequence
workflow.add_edge(START, "classify_issue")
workflow.add_edge("classify_issue", END)

# Compile the graph
graph = workflow.compile()
