#!/usr/bin/env bash
set -euo pipefail

FILEBEAT_BIN=${FILEBEAT_BIN:-$PWD/filebeat/filebeat}
FILEBEAT_CONFIG=${FILEBEAT_CONFIG:-$PWD/filebeat/filebeat.yml}

if [ ! -x "$FILEBEAT_BIN" ]; then
  echo "Filebeat binary not found. Download it and place it at $FILEBEAT_BIN" >&2
  exit 1
fi

"$FILEBEAT_BIN" -c "$FILEBEAT_CONFIG" -e
