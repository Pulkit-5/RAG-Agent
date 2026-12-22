from pydantic import BaseModel, Field
from typing import Literal


class IntentResult(BaseModel):
    intent: Literal[
        "policy",
        "order",
        "return",
        "refund",
        "warranty",
        "general"
    ] = Field(description="The user's request category")