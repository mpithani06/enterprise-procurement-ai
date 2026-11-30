from typing import TypedDict

class ProcurementState(TypedDict):
    request_text: str
    request_status: str
    validation_status: str
    summary: str
    