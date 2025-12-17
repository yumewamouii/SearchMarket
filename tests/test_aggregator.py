from searchmarket.domain.factories.review_factory import ServiceFactory
from searchmarket.services.extractors.static_payload import StaticReviewExtractor, bootstrap_static_sources
from searchmarket.services.review_aggregator import bootstrap_aggregator


def test_aggregator_collects_from_registered_sources():
    boot = bootstrap_aggregator()
    sources = bootstrap_static_sources()
    for slug, source in sources.items():
        boot.source_repo.add(slug, source)
        boot.registry.register(StaticReviewExtractor(slug, source.provider.name))
    service = boot.service_factory.build(
        name="Demo",
        description="Desc",
        category="cat",
        sources=sources.keys(),
        tags=["tag"],
    )
    boot.aggregator.add_service(service)
    reviews = boot.aggregator.aggregate(service.idx)
    assert reviews


def test_aggregator_skips_unknown_sources():
    boot = bootstrap_aggregator()
    service = boot.service_factory.build(
        name="No source",
        description="Desc",
        category="cat",
        sources=["missing-slug"],
    )
    boot.aggregator.add_service(service)
    assert boot.aggregator.aggregate(service.idx) == []
