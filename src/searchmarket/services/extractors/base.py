from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Iterable

from searchmarket.domain.entities.models import Review, ReviewSource, ServiceOffering


class ReviewExtractor(ABC):
    """Base extractor interface for scraping Russian platforms."""

    slug: str

    def __init__(self, slug: str) -> None:
        self.slug = slug

    @abstractmethod
    def extract(self, service: ServiceOffering, source: ReviewSource) -> Iterable[Review]: ...  # pragma: no cover


__all__ = ("ReviewExtractor",)
