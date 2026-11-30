def receive_request(state):
    print("Receiving purchase request....")
    return {
        "request_status": "Received"
    }
    
def validate_request(state):
    print("Validating purchase request...")
    request = state["request_text"]
    if request and len(request.strip()) > 10:
        status = "Valid"
    else:
        status = "Invalid"
    return {
        "validation_status": status
    }

def prepare_summary(state):
    print("Preparing purchase request summary...")
    if state["validation_status"] == "Valid":
        summary = (
            f"Purchase request received successfully: "
            f"{state['request_text']}"
        )
    else:
        summary = "Purchase request requires additional information."
    return {
        "summary": summary
    }