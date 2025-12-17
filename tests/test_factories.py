from datetime import datetime

import pytest

from searchmarket.domain.entities.models import ReviewSourceId, ServiceId
from searchmarket.domain.factories.review_factory import ReviewFactory, ServiceFactory


def test_service_factory_slugifies_sources():
    factory = ServiceFactory()
    service = factory.build(
        name="My Service",
        description="Desc",
        category="cat",
        sources=["Flamp-MSK", "Yandex SPB"],
        tags=["ML"],
    )
    assert service.source_slugs == ("flamp-msk", "yandex-spb")


def test_review_factory_defaults_datetime():
    factory = ReviewFactory()
    payload = {
        "title": "Cool",
        "body": "text",
        "rating": 4,
        "service_slug": "svc",
        "source_slug": "src",
    }
    review = factory.build(payload, ServiceId.new(), ReviewSourceId.new())
    assert review.title == "Cool"
    assert review.extra.service_slug == "svc"


def test_review_factory_accepts_datetime():
    factory = ReviewFactory()
    now = datetime.utcnow()
    payload = {
        "title": "Cool",
        "body": "text",
        "rating": 4,
        "service_slug": "svc",
        "source_slug": "src",
        "written_at": now,
    }
    review = factory.build(payload, ServiceId.new(), ReviewSourceId.new())
    assert review.written_at == now


def test_service_factory_requires_sources():
    factory = ServiceFactory()
    with pytest.raises(ValueError):
        factory.build(
            name="No sources",
            description="Desc",
            category="cat",
            sources=[],
        )
