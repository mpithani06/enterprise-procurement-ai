from typing import TypedDict, Annotated
import operator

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
    budget_approval_status: str
    specification_status: str
    quantity_status: str
    summary: str
    check_results: Annotated[list[str], operator.add]
    vendor_options: list[dict]
    policy_status: str
    analysis_summary: str
    retry_count: int
    max_retries: int
    