from datetime import datetime

from searchmarket.domain.entities.models import (
    Provider,
    Review,
    ReviewId,
    ReviewSource,
    ReviewSourceId,
    ServiceId,
)
from searchmarket.domain.repositories.base import (
    InMemoryReviewRepository,
    InMemoryReviewSourceRepository,
    InMemoryServiceRepository,
    ServiceOffering,
)


def test_service_repo_roundtrip():
    repo = InMemoryServiceRepository()
    service = ServiceOffering(
        idx=ServiceId.new(),
        name="Name",
        description="Desc",
        category="cat",
        source_slugs=("slug",),
    )
    repo.add(service)
    assert list(repo.list_all())[0] == service


def test_review_repo_filters_by_service():
    repo = InMemoryReviewRepository()
    service_id = ServiceId.new()
    review = Review(
        idx=ReviewId.new(),
        service_id=service_id,
        source_id=ReviewSourceId.new(),
        title="t",
        body="b",
        rating=5,
        written_at=datetime.utcnow(),
    )
    repo.add(review)
    assert repo.list_by_service(service_id) == [review]


def test_source_repo_fetch():
    repo = InMemoryReviewSourceRepository()
    source = ReviewSource(
        idx=ReviewSourceId.new(),
        name="Flamp",
        base_url="https://example",
        provider=Provider(name="Flamp"),
        location="Москва",
    )
    repo.add("slug", source)
    assert repo.get("slug") == source
