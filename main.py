from src.graph import graph

# initial_state = {
    # "request_text": (
    #     "We need 50 laptops with 16 GB RAM "
    #     "and 512 GB SSD within a budget of Rs. 40,000."
    # ),
    
    # "request_text": (
    #     "We need 100 wireless headphones with built-in microphones "
    #     "and 100 adjustable laptop stands for our employees. "
    #     "The total procurement budget is Rs. 2,00,000. "
    #     "Please find suitable vendors and compare their prices, "
    #     "product specifications, and delivery timelines."
    # ),
    
#     "request_status": "",
#     "validation_status": "",
#     "summary": ""
# }

initial_state = {
    "request_text": (
        "We need 50 laptops with 16 GB RAM "
        "and 512 GB SSD within Rs. 40,000 per laptop."
    ),
    "request_status": "",
    "product": "",
    "quantity": 0,
    "min_ram_gb": 0,
    "min_storage_gb": 0,
    "budget_per_unit": 0,
    "total_budget": 0,
    "maximum_budget": 1800000,
    "budget_status": "",
    "validation_status": "",
    "clarification_message": "",
    "summary": ""
}

result = graph.invoke(initial_state)

print("\n Final Procurement Result:")
print(result)

# for key, value in result.items():
#     print(f"{key}: {value}")

# print(f"""{{
#     "total_budget: {result["total_budget"]},
#     "maximum_budget":{result["maximum_budget"]},
#     "budget_status": {result["budget_status"]},
#     }}""")