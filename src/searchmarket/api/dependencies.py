from __future__ import annotations

from functools import lru_cache

from searchmarket.domain.factories.review_factory import ServiceFactory
from searchmarket.domain.repositories.base import (
    InMemoryReviewRepository,
    InMemoryReviewSourceRepository,
    InMemoryServiceRepository,
)
from searchmarket.services.extractors.static_payload import (
    StaticReviewExtractor,
    bootstrap_static_sources,
)
from searchmarket.services.review_aggregator import BootstrapResult, ReviewAggregatorService, bootstrap_aggregator
from searchmarket.services.user_service import UserIdService


class AppContainer:
    def __init__(self) -> None:
        self.bootstrap: BootstrapResult = bootstrap_aggregator()
        self._register_static_sources()
        self.user_service = UserIdService()

    def _register_static_sources(self) -> None:
        sources = bootstrap_static_sources()
        for slug, source in sources.items():
            self.bootstrap.source_repo.add(slug, source)
            self.bootstrap.registry.register(StaticReviewExtractor(slug=slug, provider_name=source.provider.name))

    @property
    def aggregator(self) -> ReviewAggregatorService:
        return self.bootstrap.aggregator

    @property
    def service_repo(self) -> InMemoryServiceRepository:
        return self.bootstrap.service_repo  # type: ignore[return-value]

    @property
    def review_repo(self) -> InMemoryReviewRepository:
        return self.bootstrap.review_repo  # type: ignore[return-value]

    @property
    def source_repo(self) -> InMemoryReviewSourceRepository:
        return self.bootstrap.source_repo  # type: ignore[return-value]

    @property
    def service_factory(self) -> ServiceFactory:
        return self.bootstrap.service_factory


@lru_cache(maxsize=1)
def get_container() -> AppContainer:
    return AppContainer()


def get_aggregator() -> ReviewAggregatorService:
    return get_container().aggregator


def get_service_factory() -> ServiceFactory:
    return get_container().service_factory


def get_user_service() -> UserIdService:
    return get_container().user_service


def get_service_repo() -> InMemoryServiceRepository:
    return get_container().service_repo


def get_review_repo() -> InMemoryReviewRepository:
    return get_container().review_repo


__all__ = (
    "get_aggregator",
    "get_container",
    "get_review_repo",
    "get_service_factory",
    "get_service_repo",
    "get_user_service",
)
