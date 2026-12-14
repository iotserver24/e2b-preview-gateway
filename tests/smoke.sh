#!/bin/sh
set -eu
base=${GATEWAY_URL:-http://127.0.0.1:8080}
test "$(curl -fsS "$base/healthz")" = ok
for host in app.example.com preview-3000-abc.evil.com preview-0-abc.example.com; do
 test "$(curl -s -o /dev/null -w '%{http_code}' -H "Host: $host" "$base/")" = 404
done
if [ -n "${SANDBOX_ID:-}" ]; then
 curl -fsS -H "Host: preview-${SANDBOX_PORT:-3000}-${SANDBOX_ID}.example.com" "$base/"
fi
