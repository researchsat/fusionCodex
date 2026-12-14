#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
bin="${CODEX_BIN:-codex}"
if [ -z "${CODEX_BIN:-}" ] && [ -x /Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex ]; then
  bin=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex
fi
exec "$bin" -c 'mcp_servers.autodesk-fusion.url="http://127.0.0.1:27182/mcp"' -c 'mcp_servers.autodesk-fusion.tool_timeout_sec=180' "$@"
