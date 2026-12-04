from langgraph.graph import StateGraph, START, END
from src.state import ProcurementState
from src.nodes import ( receive_request,apply_correction, check_quantity, vendor_search,policy_check,combine_results,check_specifications, start_parallel_checks, extract_requirements,route_budget,request_budget_approval, route_after_validation,calculate_total_budget,check_budget_limit,request_clarification, validate_request, prepare_summary)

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
builder.add_node("start_parallel_checks", start_parallel_checks)
builder.add_node("check_specifications", check_specifications)
builder.add_node("check_quantity", check_quantity)
builder.add_node("vendor_search",vendor_search)
builder.add_node("policy_check",policy_check)
builder.add_node("combine_results",combine_results)
builder.add_node("apply_correction", apply_correction)


# Connect nodes using edges
builder.add_edge(START, "receive_request")
builder.add_edge("receive_request", "extract_requirements")
builder.add_edge("extract_requirements", "validate_request")
builder.add_conditional_edges("validate_request",route_after_validation, { "valid":"start_parallel_checks", "needs_correction": "request_clarification", "max_retries": "prepare_summary"})
# his is called a fan-out and fan-in pattern:
# - Fan-out: One node triggers multiple independent branches.(as below)
# - Fan-in: Multiple branches converge at a common node.(as three things to be done then creating summary)
# builder.add_edge("start_parallel_checks", "calculate_total_budget")
builder.add_edge("start_parallel_checks", "check_specifications")
builder.add_edge("start_parallel_checks", "check_quantity")

# The list of source nodes tells LangGraph to wait for both vendor_search and policy_check to complete before executing combine_results.
# This is called a join or fan-in.

builder.add_edge("start_parallel_checks", "vendor_search")
builder.add_edge("start_parallel_checks", "policy_check")
builder.add_edge(
    [
        "vendor_search",
        "policy_check",
        "check_specifications",
        "check_quantity"
    ],
    "combine_results"
)

builder.add_edge("combine_results", "calculate_total_budget")
builder.add_edge("calculate_total_budget", "check_budget_limit")
builder.add_conditional_edges("check_budget_limit", route_budget,
    {
        "prepare_summary": "prepare_summary",
        "request_budget_approval": "request_budget_approval"
    })
# builder.add_edge("request_clarification", "prepare_summary")
builder.add_edge("request_clarification","apply_correction")
builder.add_edge("apply_correction","validate_request")

builder.add_edge(
    "request_budget_approval",
    "prepare_summary"
)

builder.add_edge("prepare_summary", END)

# Compile graph
graph = builder.compile()
