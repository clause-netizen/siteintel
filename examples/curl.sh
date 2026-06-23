#!/usr/bin/env bash
# SiteIntel — detect a website's tech stack with curl.  Run: RAPIDAPI_KEY=xxx ./examples/curl.sh [url]
set -euo pipefail
HOST="siteintel.p.rapidapi.com"        # copy the exact host from your RapidAPI listing
URL="${1:-https://stripe.com}"

curl -sS "https://${HOST}/v1/analyze?url=${URL}" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: ${HOST}"
