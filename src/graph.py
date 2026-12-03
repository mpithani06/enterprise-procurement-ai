from langgraph.graph import StateGraph, START, END
from src.state import ProcurementState
from src.nodes import ( receive_request, extract_requirements,route_budget,request_budget_approval, route_after_validation,calculate_total_budget,check_budget_limit,request_clarification, validate_request, prepare_summary)

# Create StateGraph
builder = StateGraph(ProcurementState)

# Register nodes
builder.add_node("receive_request", receive_request)
builder.add_node("extract_requirements", extract_requirements)
builder.add_node("validate_request", validate_request)
builder.add_node("calculate_total_budget", calculate_total_budget)
builder.add_node("request_clarification", request_clarification)
builder.add_node("check_budget_limit",check_budget_limit)
builder.add_node("request_budget_approval", request_budget_approval)
builder.add_node("prepare_summary", prepare_summary)

# Connect nodes using edges
builder.add_edge(START, "receive_request")
builder.add_edge("receive_request", "extract_requirements")
builder.add_edge("extract_requirements", "validate_request")
builder.add_conditional_edges("validate_request",route_after_validation, { "valid":"calculate_total_budget", "invalid":"request_clarification"})
builder.add_edge("calculate_total_budget","check_budget_limit", route_budget,
    {
        "prepare_summary": "prepare_summary",
        "request_budget_approval": "request_budget_approval"
    })
builder.add_edge("request_clarification", "prepare_summary")
builder.add_edge("check_budget_limit", "prepare_summary")
builder.add_edge("prepare_summary", END)

# Compile graph
graph = builder.compile()
