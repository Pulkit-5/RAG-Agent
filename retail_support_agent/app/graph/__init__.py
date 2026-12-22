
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
