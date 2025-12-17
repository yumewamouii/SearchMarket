import types
from unittest.mock import MagicMock

import pytest

import searchmarket.messaging.publisher as publisher
import searchmarket.messaging.subscriber as subscriber


class DummyResponse:
    def __init__(self, client_id: str):
        self._client_id = client_id

    def raise_for_status(self) -> None:
        return None

    def json(self) -> dict[str, str]:
        return {"client_id": self._client_id}


@pytest.fixture(autouse=True)
def reset_env(monkeypatch):
    for key in ["MQTT_CLIENT_ID", "SIMULATE_DUPLICATE_ID", "MQTT_SUBSCRIBER_ID"]:
        monkeypatch.delenv(key, raising=False)
    yield


def test_fetch_client_id_env(monkeypatch):
    fake_service = MagicMock()
    monkeypatch.setattr(publisher, "user_service", fake_service)
    monkeypatch.setenv("MQTT_CLIENT_ID", "env-value")
    assert publisher._fetch_client_id("publisher") == "env-value"
    fake_service.register_existing.assert_called_once_with("publisher", "env-value")


def test_fetch_client_id_http_and_fallback(monkeypatch):
    fake_service = MagicMock()
    fake_service.issue_new_id.return_value = "fallback"
    monkeypatch.setattr(publisher, "user_service", fake_service)
    monkeypatch.setattr(publisher.requests, "post", lambda *_, **__: DummyResponse("remote"))
    assert publisher._fetch_client_id("publisher") == "remote"
    def boom(*args, **kwargs):  # pragma: no cover - helper
        raise RuntimeError("boom")
    monkeypatch.setattr(publisher.requests, "post", boom)
    assert publisher._fetch_client_id("publisher") == "fallback"


def test_simulate_duplicate(monkeypatch):
    fake_service = MagicMock()
    fake_service.register_existing.side_effect = [ValueError("dup"), None]
    monkeypatch.setattr(publisher, "user_service", fake_service)
    monkeypatch.setenv("SIMULATE_DUPLICATE_ID", "true")
    publisher._simulate_duplicate("dup-id")
    fake_service.register_existing.assert_called()


def test_run_publisher(monkeypatch):
    monkeypatch.setattr(publisher, "_fetch_client_id", lambda *_: "client")
    fake_client = MagicMock()
    monkeypatch.setattr(publisher.mqtt_client, "Client", lambda *_: fake_client)
    times = iter([0.0, 0.1, 2.0, 2.5])
    monkeypatch.setattr(publisher.time, "monotonic", lambda: next(times))
    monkeypatch.setattr(publisher.time, "sleep", lambda *_: None)
    monkeypatch.setattr(publisher, "user_service", MagicMock())
    publisher.run_publisher(messages=1, warning_after=0.5)
    fake_client.publish.assert_called()


def test_run_publisher_without_warning(monkeypatch):
    monkeypatch.setattr(publisher, "_fetch_client_id", lambda *_: "client")
    fake_client = MagicMock()
    monkeypatch.setattr(publisher.mqtt_client, "Client", lambda *_: fake_client)
    times = iter([0.0, 0.1, 0.2, 0.3])
    monkeypatch.setattr(publisher.time, "monotonic", lambda: next(times))
    monkeypatch.setattr(publisher.time, "sleep", lambda *_: None)
    publisher.run_publisher(messages=1, warning_after=5.0)


def test_subscriber_fetch_fallback(monkeypatch):
    fake_service = MagicMock()
    fake_service.issue_new_id.return_value = "fallback"
    monkeypatch.setattr(subscriber, "user_service", fake_service)

    def boom(*_, **__):
        raise RuntimeError("boom")

    monkeypatch.setattr(subscriber.requests, "post", boom)
    assert subscriber._fetch_client_id("subscriber") == "fallback"


def test_subscriber_fetch_and_run(monkeypatch):
    fake_service = MagicMock()
    monkeypatch.setattr(subscriber, "user_service", fake_service)
    monkeypatch.setattr(subscriber.requests, "post", lambda *_, **__: DummyResponse("subscriber-id"))
    assert subscriber._fetch_client_id("subscriber") == "subscriber-id"
    monkeypatch.setenv("MQTT_SUBSCRIBER_ID", "env-sub")
    assert subscriber._fetch_client_id("subscriber") == "env-sub"
    monkeypatch.setattr(subscriber, "_fetch_client_id", lambda *_: "cid")

    class DummyClient:
        def __init__(self) -> None:
            self.on_message = None

        def connect(self, *_):
            return None

        def loop_start(self):
            return None

        def subscribe(self, *_):
            return None

        def loop_stop(self):
            return None

        def disconnect(self):
            return None

    dummy = DummyClient()
    monkeypatch.setattr(subscriber.mqtt_client, "Client", lambda *_: dummy)
    monkeypatch.setattr(subscriber.time, "sleep", lambda *_: None)
    subscriber.run_subscriber(duration=0)
    assert callable(dummy.on_message)
    dummy.on_message(None, None, types.SimpleNamespace(payload=b"payload"))
