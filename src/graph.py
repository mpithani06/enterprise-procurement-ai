from langgraph.graph import StateGraph, START, END
from src.state import ProcurementState
from src.nodes import ( receive_request, extract_requirements, calculate_total_budget, validate_request, prepare_summary)

# Create StateGraph
builder = StateGraph(ProcurementState)

# Register nodes
builder.add_node("receive_request", receive_request)
builder.add_node("extract_requirements", extract_requirements)
builder.add_node("calculate_total_budget", calculate_total_budget)
builder.add_node("validate_request", validate_request)
builder.add_node("prepare_summary", prepare_summary)

# Connect nodes using edges
builder.add_edge(START, "receive_request")
builder.add_edge("receive_request", "extract_requirements")
builder.add_edge("extract_requirements", "calculate_total_budget")
builder.add_edge("calculate_total_budget", "validate_request")
builder.add_edge("validate_request", "prepare_summary")
builder.add_edge("prepare_summary", END)

# Compile graph
graph = builder.compile()
