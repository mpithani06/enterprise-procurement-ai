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
        "quantity": 0,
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
#old one 
# def route_after_validation(state: ProcurementState):
#     if state["validation_status"] == "Valid":
#         return "valid"

#     return "invalid"

def route_after_validation(state: ProcurementState):
    if state["validation_status"] == "Valid":
        return "valid"

    if state["retry_count"] >= state["max_retries"]:
        return "max_retries"

    return "needs_correction"

def request_clarification(state: ProcurementState):
    print("Requesting clarification...")
    return {
        "clarification_message": (
            "The purchase request is incomplete or invalid. "
            "Please provide the missing or correct requirements."
        )
    }

def apply_correction(state: ProcurementState):
    print("Applying corrected purchase information...")

    return {
        # "quantity": 50,
        # for below condition bcz retries are exhausted -> Validation: Invalid, Clarification Required: The purchase request is incomplete or invalid. Please provide the missing or correct requirements
        # "min_ram_gb": 8,
        "retry_count": state["retry_count"] + 1
    }
    
def start_parallel_checks(state: ProcurementState):
    print("Starting independent procurement checks...")
    return {}

def check_specifications(state: ProcurementState):
    print("Checking product specifications...")
    if (state['min_ram_gb'] >= 16 and state['min_storage_gb']>=512):
        return {
            "specification_status":"Specifications Met"
        }
    return {
        "specification_status":"Specifications Not Met"
    }

def check_quantity(state: ProcurementState):
    print("Checking requested quantity...")
    if state['quantity']<=100:
        return {
            "quantity_status":"Quantity Within Limit"
        }
    return {
        "quantity_status":"Quantity Exceeds Limit"
    }

def vendor_search(state: ProcurementState):
    print("Searching for suitable vendors...")

    vendors = [
        {
            "vendor": "ABC Technologies",
            "unit_price": 38000,
            "delivery_days": 5
        },
        {
            "vendor": "XYZ Systems",
            "unit_price": 39500,
            "delivery_days": 3
        },
        {
            "vendor": "Global Computers",
            "unit_price": 42000,
            "delivery_days": 7
        }
    ]

    return {
        "vendor_options": vendors
    }
    
def policy_check(state: ProcurementState):
    print("Checking procurement policies...")

    if state["quantity"] > 0 and state["budget_per_unit"] > 0:
        status = "Compliant"
    else:
        status = "Non-Compliant"

    return {
        "policy_status": status
    }

def combine_results(state: ProcurementState):
    print("Combining procurement analysis results...")

    vendor_count = len(state["vendor_options"])

    summary = (
        f"Vendors Found: {vendor_count}\n"
        f"Policy Status: {state['policy_status']}\n"
        f"Specification Status: {state['specification_status']}\n"
        f"Quantity Status: {state['quantity_status']}"
    )

    return {
        "analysis_summary": summary
    }
    
def prepare_summary(state:ProcurementState):
    print("Preparing purchase request summary...")
    if state["validation_status"] == "Valid":
        summary =(
            f"Product: {state['product']}\n"
            f"Quantity: {state['quantity']}\n"
            f"Minimum RAM: {state['min_ram_gb']} GB\n"
            f"Minimum Storage: {state['min_storage_gb']} GB\n"
            f"Budget per Unit: Rs. {state['budget_per_unit']}\n"
            f"Total Budget: Rs. {state['total_budget']}\n"
            f"Budget Status: {state['budget_status']}\n"
            f"Analysis SUmmary: {state['analysis_summary']}\n"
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