#!/usr/bin/env bash
set -euo pipefail
echo 'Running SiteSentinel checks'
pytest -q
