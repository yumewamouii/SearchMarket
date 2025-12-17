from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional

from searchmarket.domain.entities.models import Review, ServiceId, ServiceOffering
from searchmarket.domain.factories.review_factory import ReviewFactory, ServiceFactory
from searchmarket.domain.repositories.base import (
    InMemoryReviewRepository,
    InMemoryReviewSourceRepository,
    InMemoryServiceRepository,
    ReviewRepository,
    ReviewSourceRepository,
    ServiceRepository,
)
from searchmarket.services.extractors.base import ReviewExtractor


class ExtractorRegistry:
    def __init__(self, extractors: Iterable[ReviewExtractor]) -> None:
        self._registry: Dict[str, ReviewExtractor] = {extractor.slug: extractor for extractor in extractors}

    def get(self, slug: str) -> Optional[ReviewExtractor]:
        return self._registry.get(slug)

    def register(self, extractor: ReviewExtractor) -> None:
        self._registry[extractor.slug] = extractor


@dataclass
class AggregatorContext:
    review_repo: ReviewRepository
    service_repo: ServiceRepository
    source_repo: ReviewSourceRepository
    review_factory: ReviewFactory


class ReviewAggregatorService:
    """Coordinates repositories, factories and extractors."""

    def __init__(self, context: AggregatorContext, registry: ExtractorRegistry) -> None:
        self._review_repo = context.review_repo
        self._service_repo = context.service_repo
        self._source_repo = context.source_repo
        self._review_factory = context.review_factory
        self._registry = registry

    def add_service(self, service: ServiceOffering) -> None:
        self._service_repo.add(service)

    def aggregate(self, service_id: ServiceId, limit: Optional[int] = None) -> List[Review]:
        service = self._service_repo.get(service_id)
        if not service:
            raise ValueError("Service not found")
        for slug in service.source_slugs:
            source = self._source_repo.get(slug)
            extractor = self._registry.get(slug)
            if not source or not extractor:
                continue
            for raw_review in extractor.extract(service, source):
                normalized = self._review_factory.build(
                    payload={
                        "title": raw_review.title,
                        "body": raw_review.body,
                        "rating": raw_review.rating,
                        "written_at": raw_review.written_at.isoformat(),
                        "service_slug": service.name,
                        "source_slug": slug,
                    },
                    service_id=service.idx,
                    source_id=source.idx,
                )
                self._review_repo.add(normalized)
        return self._review_repo.list_by_service(service_id, limit)


def bootstrap_aggregator() -> "BootstrapResult":
    service_repo = InMemoryServiceRepository()
    review_repo = InMemoryReviewRepository()
    source_repo = InMemoryReviewSourceRepository()
    factory = ReviewFactory()
    context = AggregatorContext(
        review_repo=review_repo,
        service_repo=service_repo,
        source_repo=source_repo,
        review_factory=factory,
    )
    registry = ExtractorRegistry(extractors=[])
    return BootstrapResult(
        aggregator=ReviewAggregatorService(context=context, registry=registry),
        review_repo=review_repo,
        service_repo=service_repo,
        source_repo=source_repo,
        registry=registry,
        service_factory=ServiceFactory(),
    )


@dataclass
class BootstrapResult:
    aggregator: ReviewAggregatorService
    review_repo: ReviewRepository
    service_repo: ServiceRepository
    source_repo: ReviewSourceRepository
    registry: ExtractorRegistry
    service_factory: ServiceFactory


__all__ = (
    "AggregatorContext",
    "BootstrapResult",
    "ExtractorRegistry",
    "ReviewAggregatorService",
    "bootstrap_aggregator",
)
