from datetime import datetime

from searchmarket.domain.entities.models import (
    Provider,
    Review,
    ReviewExtra,
    ReviewId,
    ReviewSource,
    ReviewSourceId,
    ServiceId,
    ServiceOffering,
)


def test_service_offering_holds_sources():
    service = ServiceOffering(
        idx=ServiceId.new(),
        name="Test",
        description="Desc",
        category="cat",
        source_slugs=("flamp-msk",),
    )
    assert service.source_slugs == ("flamp-msk",)


def test_review_structure():
    source = ReviewSource(
        idx=ReviewSourceId.new(),
        name="Flamp",
        base_url="https://example",
        provider=Provider(name="Flamp"),
        location="Москва",
    )
    extra = ReviewExtra(service_slug="test", source_slug="flamp", payload_hash="abc")
    review = Review(
        idx=ReviewId.new(),
        service_id=ServiceId.new(),
        source_id=source.idx,
        title="Great",
        body="text",
        rating=5,
        written_at=datetime.utcnow(),
        extra=extra,
    )
    assert review.extra.payload_hash == "abc"
