from src.state import ProcurementState

def receive_request(state: ProcurementState):
    print("Receiving purchase request....")
    return {
        "request_status": "Received"
    }
    
def extract_requirements(state: ProcurementState):

    print("Extracting purchase requirements...")
    return {
        "product": "Laptop",
        "quantity": 50,
        "min_ram_gb": 16,
        "min_storage_gb": 512,
        "budget_per_unit": 40000,
    }
    
def calculate_total_budget(state: ProcurementState):
    return{
        "total_budget": state["quantity"] * state["budget_per_unit"]
    }

    
def validate_request(state:ProcurementState):
    print("Validating purchase requirements...")
    #Readng the state
    # request = state["request_text"]
    # if request and len(request.strip()) > 10:
    if (
        state["product"]
        and state["quantity"] > 0
        and state["budget_per_unit"] > 0
        and state["min_ram_gb"] >= 16
        and state["min_storage_gb"] >= 512
    ):
        status = "Valid"
    else:
        status = "Invalid"
    #The node returns a partial update.The node doesn't need to return the complete dictionary.
    # This is called a partial state update.
    return {
        "validation_status": status
    }

def prepare_summary(state:ProcurementState):
    print("Preparing purchase request summary...")
    if state["validation_status"] == "Valid":
        summary = (
            f"Product: {state['product']}\n"
            f"Quantity: {state['quantity']}\n"
            f"Minimum RAM: {state['min_ram_gb']} GB\n"
            f"Minimum Storage: {state['min_storage_gb']} GB\n"
            f"Budget per Unit: Rs. {state['budget_per_unit']}\n"
            f"Validation: {state['validation_status']}"
        )
    else:
        summary = "Purchase request requires additional information."
    return {
        "summary": summary
    }