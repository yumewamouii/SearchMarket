from __future__ import annotations

import hashlib
from datetime import datetime

from searchmarket.domain.repositories.base import UserLedger
from searchmarket.services.logging_setup import configure_logger


class UserIdService:
    """Generates and tracks MQTT client identifiers."""

    def __init__(self, ledger: UserLedger | None = None) -> None:
        self._ledger = ledger or UserLedger()
        self._logger = configure_logger("user-service")

    def issue_new_id(self, client_label: str) -> str:
        timestamp = datetime.utcnow().isoformat()
        digest = hashlib.md5(f"{client_label}-{timestamp}".encode()).hexdigest()
        self._ledger.register(client_label, digest)
        self._logger.info("issued user id %s", digest)
        return digest

    def register_existing(self, client_label: str, client_id: str) -> None:
        try:
            self._ledger.register(client_label, client_id)
        except ValueError as exc:
            self._logger.error("duplicate client id %s", client_id)
            raise ValueError("Client ID conflict") from exc
        else:
            self._logger.debug("registered external id %s", client_id)

    def is_known(self, client_id: str) -> bool:
        return self._ledger.is_known(client_id)


__all__ = ("UserIdService",)
