#!/usr/bin/env bash
set -euo pipefail

URL="${1:-http://localhost:8000/}"
COUNT="${2:-100}"

for i in $(seq 1 "$COUNT"); do
  curl -s "$URL" >/dev/null
done

echo "Generated $COUNT requests against $URL"
