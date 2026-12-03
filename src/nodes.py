from src.state import ProcurementState

# Reusable business logic
def calculate_budget(quantity: int, unit_price: int) -> int:
    return quantity * unit_price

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
    print("Calculating total procurement budget...")
    return {
        "total_budget": calculate_budget(state["quantity"], state["budget_per_unit"])
    }

def check_budget_limit(state: ProcurementState):
    print("Checking procurement budget limit...")
    if state["total_budget"]<= state["maximum_budget"]:
        return {
            "budget_status": "Within Limit"
        }
    return { "budget_status":"Exceeds Limit" }

def request_budget_approval(state: ProcurementState):
    print("Budget exceeds the limit. Requesting budget approval...")

    return {
        "budget_approval_status": "Pending"
    }
    
def route_budget(state: ProcurementState):
    if state["budget_status"] == "Within Limit":
        return "prepare_summary"

    elif state["budget_status"] == "Exceeds Limit":
        return "request_budget_approval"
    
    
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

def route_after_validation(state: ProcurementState):
    if state["validation_status"] == "Valid":
        return "valid"

    return "invalid"

def request_clarification(state: ProcurementState):
    print("Requesting clarification...")
    return {
        "clarification_message": (
            "The purchase request is incomplete or invalid. "
            "Please provide the missing or correct requirements."
        )
    }

def prepare_summary(state:ProcurementState):
    print("Preparing purchase request summary...")
    if state["validation_status"] == "Valid":
        summary = summary = (
            f"Product: {state['product']}\n"
            f"Quantity: {state['quantity']}\n"
            f"Minimum RAM: {state['min_ram_gb']} GB\n"
            f"Minimum Storage: {state['min_storage_gb']} GB\n"
            f"Budget per Unit: Rs. {state['budget_per_unit']}\n"
            f"Total Budget: Rs. {state['total_budget']}\n"
            f"Budget Status: {state['budget_status']}\n"
            f"Validation: {state['validation_status']}"
        )
    else:
        summary = (
            f"Validation: {state['validation_status']}\n"
            f"Clarification Required: "
            f"{state['clarification_message']}"
        )
    return {
        "summary": summary
    }