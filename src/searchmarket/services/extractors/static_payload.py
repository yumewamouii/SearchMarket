from __future__ import annotations

import random
from datetime import datetime, timedelta
from typing import Iterable, List

from searchmarket.domain.entities.models import (
    Provider,
    Review,
    ReviewExtra,
    ReviewId,
    ReviewSource,
    ReviewSourceId,
    ServiceOffering,
)
from searchmarket.services.extractors.base import ReviewExtractor


class StaticReviewExtractor(ReviewExtractor):
    """Deterministic extractor that mocks Russian review platforms."""

    def __init__(self, slug: str, provider_name: str) -> None:
        super().__init__(slug)
        self.provider_name = provider_name

    def extract(self, service: ServiceOffering, source: ReviewSource) -> Iterable[Review]:
        mocked: List[Review] = []
        for index in range(2):
            title = f"{service.name} отзыв #{index + 1}"
            body = f"{service.category} / {source.location} опыт: отлично"
            rating = random.randint(3, 5)
            written_at = datetime.utcnow() - timedelta(days=index)
            extra = ReviewExtra(
                service_slug=service.name.lower().replace(" ", "-"),
                source_slug=self.slug,
                payload_hash=f"{self.slug}-{index}",
            )
            mocked.append(
                Review(
                    idx=ReviewId.new(),
                    service_id=service.idx,
                    source_id=source.idx,
                    title=title,
                    body=body,
                    rating=rating,
                    written_at=written_at,
                    extra=extra,
                )
            )
        return mocked


def bootstrap_static_sources() -> dict[str, ReviewSource]:
    """Pre-registers several Russian review sources."""

    provider = Provider(name="Flamp")
    return {
        "flamp-msk": ReviewSource(
            idx=ReviewSourceId.new(),
            name="Flamp Москва",
            base_url="https://flamp.ru/msk",
            provider=provider,
            location="Москва",
            meta={"channel": "online"},
        ),
        "yandex-spb": ReviewSource(
            idx=ReviewSourceId.new(),
            name="Яндекс.Отзывы Санкт-Петербург",
            base_url="https://yandex.ru/reviews/spb",
            provider=Provider(name="Yandex"),
            location="Санкт-Петербург",
            meta={"channel": "online"},
        ),
    }


__all__ = ("StaticReviewExtractor", "bootstrap_static_sources")
