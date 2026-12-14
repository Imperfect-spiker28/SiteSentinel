#!/usr/bin/env bash
echo '### SiteSentinel Verification' >> "$GITHUB_STEP_SUMMARY"
pytest -q >> "$GITHUB_STEP_SUMMARY"
