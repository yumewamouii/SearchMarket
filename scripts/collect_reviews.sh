#!/usr/bin/env bash
set -euo pipefail

API_URL=${API_URL:-http://localhost:8000}
export API_URL

python - <<'PY'
import json
import os
import sys

import requests

api = os.environ["API_URL"]
service_payload = {
    "name": "Сбор отзывов",
    "description": "Экстрактор для московского рынка услуг",
    "category": "analytics",
    "sources": ["flamp-msk", "yandex-spb"],
    "tags": ["ml", "nlp"],
}
service = requests.post(f"{api}/api/v1/services", json=service_payload, timeout=10)
service.raise_for_status()
service_id = service.json()["id"]
response = requests.post(
    f"{api}/api/v1/reviews/aggregate",
    json={"service_id": service_id, "limit": 5},
    timeout=30,
)
response.raise_for_status()
print(json.dumps(response.json(), ensure_ascii=False, indent=2))
PY
