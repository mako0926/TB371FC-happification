#!/usr/bin/env bash
# DRAFT v2 capture script — paper/local only, not pushed, authorises nothing.
set -euo pipefail
out="${1:-env-fingerprint.txt}"
{
  echo "capture-script-sha256 $(sha256sum "$0" | awk '{print $1}')"
  echo "captured-utc $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "github-sha ${GITHUB_SHA:-UNKNOWN}"
  echo "github-run-id ${GITHUB_RUN_ID:-UNKNOWN}"
  echo "root-source-findmnt $(findmnt -no SOURCE / 2>/dev/null || echo UNKNOWN)"
  echo "root-source-procmounts $(awk '$2=="/" {print $1; exit}' /proc/mounts 2>/dev/null || echo UNKNOWN)"
  echo "root-source-df $(df --output=source / 2>/dev/null | tail -1 || echo UNKNOWN)"
  echo "lsblk-begin"
  lsblk -o NAME,TYPE,SIZE,ROTA,MODEL
  echo "lsblk-end"
} > "$out"
sha256sum "$out"
