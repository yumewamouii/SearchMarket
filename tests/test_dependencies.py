from searchmarket.api import dependencies


def test_container_singleton_and_accessors():
    if hasattr(dependencies.get_container, "cache_clear"):
        dependencies.get_container.cache_clear()
    container = dependencies.get_container()
    assert dependencies.get_aggregator() is container.aggregator
    assert dependencies.get_service_factory() is container.service_factory
    assert dependencies.get_user_service() is container.user_service
    assert dependencies.get_service_repo() is container.service_repo
    assert dependencies.get_review_repo() is container.review_repo
