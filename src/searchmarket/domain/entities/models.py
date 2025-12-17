from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Optional
from uuid import UUID, uuid4


@dataclass(frozen=True)
class ServiceId:
    """Identifier for a service offering."""

    value: UUID = field(default_factory=uuid4)

    @staticmethod
    def new() -> "ServiceId":
        return ServiceId()

    def __str__(self) -> str:  # pragma: no cover - trivial wrapper
        return str(self.value)


@dataclass(frozen=True)
class ReviewSourceId:
    """Identifier for a review source."""

    value: UUID = field(default_factory=uuid4)

    @staticmethod
    def new() -> "ReviewSourceId":
        return ReviewSourceId()

    def __str__(self) -> str:  # pragma: no cover - trivial wrapper
        return str(self.value)


@dataclass(frozen=True)
class ReviewId:
    """Identifier for a review."""

    value: UUID = field(default_factory=uuid4)

    @staticmethod
    def new() -> "ReviewId":
        return ReviewId()

    def __str__(self) -> str:  # pragma: no cover - trivial wrapper
        return str(self.value)


@dataclass(frozen=True)
class Provider:
    """Represents a Russian review provider (e.g. Яндекс, Фламп)."""

    name: str
    country: str = "RU"


@dataclass
class ReviewSource:
    """Concrete source inside a provider (city, category, etc.)."""

    idx: ReviewSourceId
    name: str
    base_url: str
    provider: Provider
    location: str
    meta: dict[str, Any] = field(default_factory=dict)


@dataclass
class ServiceOffering:
    """Represents a service that we want to monitor reviews for."""

    idx: ServiceId
    name: str
    description: str
    category: str
    source_slugs: tuple[str, ...]
    tags: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class ReviewExtra:
    """Optional metadata needed for ML ingestion."""

    service_slug: str
    source_slug: str
    payload_hash: str


@dataclass
class Review:
    """Domain model that describes a normalized review."""

    idx: ReviewId
    service_id: ServiceId
    source_id: ReviewSourceId
    title: str
    body: str
    rating: int
    written_at: datetime
    extra: Optional[ReviewExtra] = None


__all__ = (
    "ServiceId",
    "ReviewSourceId",
    "ReviewId",
    "Provider",
    "ReviewSource",
    "ServiceOffering",
    "ReviewExtra",
    "Review",
)
