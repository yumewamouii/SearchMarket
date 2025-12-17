from __future__ import annotations

import os
import random
import time
from typing import Optional

import requests
from paho.mqtt import client as mqtt_client

from searchmarket.services.logging_setup import configure_logger
from searchmarket.services.user_service import UserIdService

BROKER = os.getenv("MQTT_BROKER", "broker.emqx.io")
TOPIC = os.getenv("MQTT_TOPIC", "lab/leds/state")
USER_SERVICE_URL = os.getenv("USER_SERVICE_URL", "http://localhost:8000/api/v1/users/issue-id")

logger = configure_logger("publisher")
user_service = UserIdService()


def _fetch_client_id(label: str) -> str:
    env_value = os.getenv("MQTT_CLIENT_ID")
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


def _simulate_duplicate(client_id: str) -> None:
    if os.getenv("SIMULATE_DUPLICATE_ID", "false").lower() != "true":
        return
    try:
        user_service.register_existing("duplicate-check", client_id)
    except ValueError:
        logger.error("detected duplicate client id usage: %s", client_id)


def run_publisher(messages: int = 5, warning_after: float = 3.0) -> None:
    client_id = _fetch_client_id("publisher")
    _simulate_duplicate(client_id)
    client = mqtt_client.Client(client_id)
    logger.info("connecting to broker %s", BROKER)
    client.connect(BROKER)
    client.loop_start()
    logger.info("publishing to %s", TOPIC)
    last_publish = time.monotonic()
    for _ in range(messages):
        state = random.choice(["on", "off"])
        payload = f"{state}-searchmarket"
        client.publish(TOPIC, payload)
        logger.debug("published payload %s", payload)
        last_publish = time.monotonic()
        time.sleep(0.5)
    client.loop_stop()
    client.disconnect()
    if time.monotonic() - last_publish >= warning_after:
        logger.warning("publisher idle for %.2f seconds", time.monotonic() - last_publish)


if __name__ == "__main__":  # pragma: no cover
    run_publisher()
