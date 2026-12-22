from typing import TypedDict, Optional


class AgentState(TypedDict):
    question: str
    customer_id: Optional[str]
    as_of_date: Optional[str]
    retrieved_documents: list
    resolved_documents: list
    answer: str
    status: str
    citations: list
    customer_details: Optional[dict]
    customer_orders: list
    intent: Optional[str]
    order_id: Optional[str]
    sku: Optional[str]
    return_result: Optional[dict]
    quantity: Optional[int]
    refund_result: Optional[dict]