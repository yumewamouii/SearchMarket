from __future__ import annotations

from datetime import datetime
from typing import List
from uuid import UUID

from pydantic import BaseModel, Field


class ServiceCreateDTO(BaseModel):
    name: str = Field(..., min_length=1)
    description: str = Field(..., min_length=1)
    category: str = Field(..., min_length=1)
    sources: List[str] = Field(..., min_length=1)
    tags: List[str] = Field(default_factory=list)


class ServiceDTO(ServiceCreateDTO):
    id: UUID


class ReviewSourceDTO(BaseModel):
    id: UUID
    name: str
    base_url: str
    location: str
    provider: str


class ReviewDTO(BaseModel):
    id: UUID
    service_id: UUID
    source_id: UUID
    title: str
    body: str
    rating: int
    written_at: datetime
    service_slug: str
    source_slug: str


class AggregateRequestDTO(BaseModel):
    service_id: UUID
    limit: int | None = Field(default=None, ge=1)


class AggregateResponseDTO(BaseModel):
    reviews: List[ReviewDTO]


class IssueUserIdRequest(BaseModel):
    client_label: str = Field(default="client", min_length=1)


class IssueUserIdResponse(BaseModel):
    client_id: str


__all__ = (
    "AggregateRequestDTO",
    "AggregateResponseDTO",
    "IssueUserIdRequest",
    "IssueUserIdResponse",
    "ReviewDTO",
    "ReviewSourceDTO",
    "ServiceCreateDTO",
    "ServiceDTO",
)
