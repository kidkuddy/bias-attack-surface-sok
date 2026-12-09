#!/usr/bin/env bash
# Amendment 01 (protocol/amendment-01.md): the search becomes Boolean and
# exhaustive. Logs the amendment and activates the topic. Runs after
# 00-protocol.sh and before the first stored search.
set -euo pipefail
cd "$(dirname "$0")"
. ../env.sh
. ./ids.env
log() { phd log add -project-id "$PROJECT_ID" -topic-id "$TOPIC_ID" -kind "$1" -title "$2" -content "$3" -rationale "$4" -proposed-by user; }
log scope_change "Amendment 01: Boolean queries fetched to exhaustion replace ranked word-list queries" \
  "The 30 word-list queries of the frozen protocol are replaced by two Boolean queries matched on title and abstract (A: bias terms AND LLM terms; B: attack terms AND psychology terms AND LLM terms), run on arxiv, openalex, semantic and pubmed, and by one venue query (LLM terms) on 12 security venues. Every record a query matches is retrieved; a run that returns fewer records than the library reports as matching is treated as failed and retried. Term lists are in scripts/10-search.py." \
  "The first two runs under the frozen protocol matched 754171 records on arXiv and 500329 on OpenAlex and returned 200 each: a word list is OR-matched across all fields and ranked, so any depth is a slice of a ranking. A Boolean title-and-abstract query has a finite match set that can be retrieved whole. Those two runs (396 records) were discarded by rebuilding the database from scripts/00-protocol.sh; no record from them was screened."
log search_strategy "Three strategies, as amended" \
  "1. Database: Boolean queries A and B on four libraries, exhaustive. 2. Venue: every LLM paper since 2022 in 12 named security venues, through OpenAlex. 3. Backward and forward snowballing from every include carrying a threat code." \
  "Supersedes the search_strategy entry written by 00-protocol.sh."
phd topic activate -id "$TOPIC_ID" -rationale "Protocol and amendment 01 written; no search stored."
