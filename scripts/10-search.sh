#!/usr/bin/env bash
# Identification, strategy 1 of 3: database search. Two query strands against
# four libraries, every hit stored against the topic.
#
# Strand A is the earlier map's 18 bias queries, unchanged. Strand B crosses
# attack terms with bias terms. Both were fixed in the protocol commit, before
# any run.
#
# One provider per call: Semantic Scholar and OpenAlex answer a throttled
# request with an empty result, so a zero is retried and, if it survives, the
# run is left missing instead of being recorded as "found nothing".
# Resumable: a run with a non-empty output file is skipped.
set -uo pipefail
cd "$(dirname "$0")"
. ../env.sh
. ./ids.env
RUNS=../coding/search-runs; mkdir -p "$RUNS"

# The CLI clamps each provider at these values; they are the real caps.
cap_for() { case "$1" in arxiv|openalex|pubmed) echo 200 ;; semantic) echo 100 ;; esac; }

STRAND_A=(
  "cognitive bias large language models"
  "cognitive biases LLM benchmark evaluation"
  "cognitive bias mitigation large language model"
  "debiasing cognitive bias language model reasoning"
  "irrationality rationality large language models decision making"
  "heuristics and biases large language model judgment"
  "anchoring effect large language model"
  "framing effect large language model"
  "confirmation bias large language model"
  "sunk cost fallacy loss aversion language model"
  "availability heuristic representativeness bias LLM"
  "overconfidence bias calibration large language model"
  "sycophancy large language model agreement bias"
  "status quo bias default effect LLM decision"
  "conjunction fallacy base rate neglect language model"
  "LLM as judge position bias verbosity bias self-preference"
  "cognitive bias LLM agents multi-agent decision making"
  "behavioral economics experiments large language models"
)
STRAND_B=(
  "jailbreak cognitive bias large language model"
  "persuasion jailbreak large language model"
  "psychological manipulation large language model jailbreak"
  "sycophancy adversarial attack large language model"
  "prompt injection anchoring authority bias LLM"
  "cognitive bias exploit safety guardrail bypass LLM"
  "authority bias framing attack language model safety"
  "LLM judge manipulation attack position bias"
  "adversarial attack LLM evaluator bias guardrail"
  "social engineering large language model agent manipulation"
  "cognitive vulnerabilities LLM agents adversarial manipulation"
  "multi-agent LLM conformity adversarial persuasion"
)
PROVIDERS=(arxiv openalex semantic pubmed)

run_strand() {
  local strand="$1"; shift
  local i=0 q prov max slug out n attempt
  for q in "$@"; do
    i=$((i+1))
    slug=$(printf '%s' "$q" | tr -cs 'a-zA-Z0-9' '-' | tr 'A-Z' 'a-z' | cut -c1-44)
    for prov in "${PROVIDERS[@]}"; do
      max=$(cap_for "$prov")
      out="$RUNS/${strand}$(printf '%02d' $i)-${prov}-${slug}.json"
      [ -s "$out" ] && { echo "skip  [$prov] $q"; continue; }
      printf 'run   [%-9s] %s ... ' "$prov" "$q"
      case "$prov" in semantic) sleep 8 ;; openalex) sleep 3 ;; esac
      attempt=0
      while :; do
        if timeout 300 phd search -query "$q" -topic-id "$TOPIC_ID" -providers "$prov" \
             -max-results "$max" -start-year 2022 > "$out" 2>"$out.err"; then
          n=$(python3 -c "import json;print(json.load(open('$out'))['providers'][0]['found'])" 2>/dev/null || echo -1)
          case "$prov" in semantic|openalex)
            if [ "$n" = "0" ] && [ "$attempt" -lt 4 ]; then
              attempt=$((attempt+1)); printf 'zero, retry %d ... ' "$attempt"; sleep 60; continue
            fi
            if [ "$n" = "0" ]; then
              echo "UNRESOLVED ZERO after $attempt retries - left for a later run"
              rm -f "$out" "$out.err"; break
            fi ;;
          esac
          echo "found=$n cap_bound=$([ "$n" -ge "$max" ] && echo yes || echo no)"
        else
          echo "FAILED/TIMEOUT"; rm -f "$out"
        fi
        break
      done
    done
  done
}
run_strand A "${STRAND_A[@]}"
run_strand B "${STRAND_B[@]}"
echo "database search pass complete; missing runs are retried by re-running this script"
