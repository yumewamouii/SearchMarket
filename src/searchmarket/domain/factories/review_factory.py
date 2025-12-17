from __future__ import annotations

import hashlib
import re
from datetime import datetime
from typing import Any, Iterable, Tuple

from searchmarket.domain.entities.models import (
    Review,
    ReviewExtra,
    ReviewId,
    ReviewSourceId,
    ServiceId,
    ServiceOffering,
)


def _slugify(value: str) -> str:
    normalized = re.sub(r"[^a-z0-9-]+", "-", value.strip().lower())
    normalized = re.sub(r"-+", "-", normalized)
    return normalized.strip("-")


class ServiceFactory:
    """Creates service offerings from user input."""

    def build(
        self,
        name: str,
        description: str,
        category: str,
        sources: Iterable[str],
        tags: Iterable[str] | None = None,
    ) -> ServiceOffering:
        slugged_sources: Tuple[str, ...] = tuple(_slugify(src) for src in sources)
        if not slugged_sources:
            raise ValueError("At least one source is required")
        return ServiceOffering(
            idx=ServiceId.new(),
            name=name,
            description=description,
            category=category,
            source_slugs=slugged_sources,
            tags=tuple(_slugify(tag) for tag in (tags or [])),
        )


class ReviewFactory:
    """Normalizes raw review payloads coming from extractors."""

    def build(self, payload: dict[str, Any], service_id: ServiceId, source_id: ReviewSourceId) -> Review:
        title = payload.get("title") or payload.get("summary") or ""
        body = payload.get("body") or payload.get("text") or ""
        rating = int(payload.get("rating", 0))
        written_at_raw = payload.get("written_at")
        if isinstance(written_at_raw, datetime):
            written_at = written_at_raw
        elif written_at_raw:
            written_at = datetime.fromisoformat(str(written_at_raw))
        else:
            written_at = datetime.utcnow()
        normalized_items = tuple(sorted((key, repr(value)) for key, value in payload.items()))
        payload_hash = hashlib.md5(str(normalized_items).encode()).hexdigest()
        extra = ReviewExtra(
            service_slug=_slugify(payload.get("service_slug", "unknown")),
            source_slug=_slugify(payload.get("source_slug", "unknown")),
            payload_hash=payload_hash,
        )
        return Review(
            idx=ReviewId.new(),
            service_id=service_id,
            source_id=source_id,
            title=title,
            body=body,
            rating=rating,
            written_at=written_at,
            extra=extra,
        )


__all__ = ("ReviewFactory", "ServiceFactory")
