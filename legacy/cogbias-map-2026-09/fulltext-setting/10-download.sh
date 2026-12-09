#!/usr/bin/env bash
# Retrieve + parse the full text of every scope paper that has a pdf_url.
# I/O bound, no LLM. Resumable: phd paper download skips an existing file
# unless --force, so re-running only picks up what failed.
set -uo pipefail
cd "$(dirname "$0")/../../.."
source scripts/cogbias/local.env
IDS="scripts/cogbias/fulltext-setting/ids-with-pdf.txt"
LOG="scripts/cogbias/fulltext-setting/download.log"
: > "$LOG"
# ponytail: 6 at a time, plain xargs. arXiv rate-limits above this and the
# whole set is 61 papers -- a job queue would outlive the work it schedules.
xargs -P 6 -I{} sh -c \
  'phd paper download --id {} >>"'"$LOG"'" 2>&1 && echo "ok {}" || echo "FAIL {}"' \
  < "$IDS"
