import pytest

from searchmarket.services.user_service import UserIdService


def test_issue_and_register_user_id():
    service = UserIdService()
    client_id = service.issue_new_id("tester")
    assert service.is_known(client_id)
    with pytest.raises(ValueError):
        service.register_existing("other", client_id)


def test_register_existing_success():
    service = UserIdService()
    service.register_existing("external", "custom-id")
    assert service.is_known("custom-id")
