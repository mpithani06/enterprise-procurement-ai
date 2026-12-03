from typing import TypedDict

class ProcurementState(TypedDict):
    request_text: str
    request_status: str

    product: str
    quantity: int
    min_ram_gb: int
    min_storage_gb: int
    budget_per_unit: int
    total_budget: int
    maximum_budget: int
    budget_status: int
    validation_status: str
    clarification_message: str
    summary: str
    