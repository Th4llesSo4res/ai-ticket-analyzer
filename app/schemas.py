from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class TicketRequest(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    title: str = Field(min_length=3, max_length=150)
    description: str = Field(min_length=10, max_length=2000)


class TicketAnalysis(BaseModel):
    category: Literal["technical", "billing", "other"]
    priority: Literal["low", "medium", "high", "critical"]
    summary: str
    analysis_mode: Literal["mock", "rules", "llm"]