#!/usr/bin/env bash
# Launches the Skills Runbook locally.
# Requires: uv (https://docs.astral.sh/uv/)
set -euo pipefail
cd "$(dirname "$0")"
exec uv run serve.py "$@"
