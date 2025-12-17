from __future__ import annotations

import os
import time
from typing import Optional

import requests
from paho.mqtt import client as mqtt_client

from searchmarket.services.logging_setup import configure_logger
from searchmarket.services.user_service import UserIdService

BROKER = os.getenv("MQTT_BROKER", "broker.emqx.io")
TOPIC = os.getenv("MQTT_TOPIC", "lab/leds/state")
USER_SERVICE_URL = os.getenv("USER_SERVICE_URL", "http://localhost:8000/api/v1/users/issue-id")

logger = configure_logger("subscriber")
user_service = UserIdService()


def _fetch_client_id(label: str) -> str:
    env_value = os.getenv("MQTT_SUBSCRIBER_ID")
    if env_value:
        user_service.register_existing(label, env_value)
        return env_value
    try:
        response = requests.post(USER_SERVICE_URL, json={"client_label": label}, timeout=3)
        response.raise_for_status()
        client_id = response.json()["client_id"]
        user_service.register_existing(label, client_id)
        return client_id
    except Exception:
        return user_service.issue_new_id(label)


def run_subscriber(duration: int = 5) -> None:
    client_id = _fetch_client_id("subscriber")
    client = mqtt_client.Client(client_id)
    logger.info("connecting to broker %s", BROKER)
    client.connect(BROKER)

    def on_message(_, __, message) -> None:
        payload = message.payload.decode("utf-8")
        logger.info("received payload %s", payload)

    client.on_message = on_message
    client.loop_start()
    client.subscribe(TOPIC)
    time.sleep(duration)
    client.loop_stop()
    client.disconnect()


if __name__ == "__main__":  # pragma: no cover
    run_subscriber()
