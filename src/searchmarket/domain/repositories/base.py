from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Dict, Iterable, List, Optional

from searchmarket.domain.entities.models import (
    Review,
    ReviewId,
    ReviewSource,
    ReviewSourceId,
    ServiceId,
    ServiceOffering,
)


class ServiceRepository(ABC):
    @abstractmethod
    def add(self, service: ServiceOffering) -> None: ...  # pragma: no cover

    @abstractmethod
    def get(self, service_id: ServiceId) -> Optional[ServiceOffering]: ...  # pragma: no cover

    @abstractmethod
    def list_all(self) -> Iterable[ServiceOffering]: ...  # pragma: no cover


class ReviewRepository(ABC):
    @abstractmethod
    def add(self, review: Review) -> None: ...  # pragma: no cover

    @abstractmethod
    def list_by_service(self, service_id: ServiceId, limit: Optional[int] = None) -> List[Review]: ...  # pragma: no cover


class ReviewSourceRepository(ABC):
    @abstractmethod
    def add(self, slug: str, source: ReviewSource) -> None: ...  # pragma: no cover

    @abstractmethod
    def get(self, slug: str) -> Optional[ReviewSource]: ...  # pragma: no cover

    @abstractmethod
    def list_all(self) -> Dict[str, ReviewSource]: ...  # pragma: no cover


class InMemoryServiceRepository(ServiceRepository):
    def __init__(self) -> None:
        self._items: Dict[str, ServiceOffering] = {}

    def add(self, service: ServiceOffering) -> None:
        self._items[str(service.idx.value)] = service

    def get(self, service_id: ServiceId) -> Optional[ServiceOffering]:
        return self._items.get(str(service_id.value))

    def list_all(self) -> Iterable[ServiceOffering]:
        return tuple(self._items.values())


class InMemoryReviewRepository(ReviewRepository):
    def __init__(self) -> None:
        self._items: Dict[str, Review] = {}

    def add(self, review: Review) -> None:
        self._items[str(review.idx.value)] = review

    def list_by_service(self, service_id: ServiceId, limit: Optional[int] = None) -> List[Review]:
        results = [review for review in self._items.values() if review.service_id == service_id]
        return results[: limit or len(results)]


class InMemoryReviewSourceRepository(ReviewSourceRepository):
    def __init__(self) -> None:
        self._items: Dict[str, ReviewSource] = {}

    def add(self, slug: str, source: ReviewSource) -> None:
        self._items[slug] = source

    def get(self, slug: str) -> Optional[ReviewSource]:
        return self._items.get(slug)

    def list_all(self) -> Dict[str, ReviewSource]:
        return dict(self._items)


class UserLedger:
    """Keeps track of issued client identifiers."""

    def __init__(self) -> None:
        self._ids: Dict[str, str] = {}

    def register(self, client_label: str, client_id: str) -> None:
        if client_id in self._ids and self._ids[client_id] != client_label:
            raise ValueError("Client ID already in use")
        self._ids[client_id] = client_label

    def is_known(self, client_id: str) -> bool:
        return client_id in self._ids


__all__ = (
    "InMemoryReviewRepository",
    "InMemoryReviewSourceRepository",
    "InMemoryServiceRepository",
    "ReviewRepository",
    "ReviewSourceRepository",
    "ServiceRepository",
    "UserLedger",
)
