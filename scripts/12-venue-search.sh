#!/usr/bin/env bash
# Identification, strategy 2 of 3: venue search.
#
# Security papers that exploit a bias often name the attack, not the bias, in
# the title and abstract, so the database queries can miss them. Restricting to
# the venues where security work concentrates and querying broadly recovers
# that stratum.
#
# Ids are OpenAlex source ids, resolved 2026-12-09 against the sources API and
# pinned. ESORICS is absent: its only OpenAlex source record holds 26 works, so
# a filter on it would search almost nothing. That is a stated gap.
set -uo pipefail
cd "$(dirname "$0")"
. ../env.sh
. ./ids.env
RUNS=../coding/search-runs; mkdir -p "$RUNS"

VENUES=(
  "S4306421123:usenix-security"
  "S4210233669:ieee-sp"
  "S4306418620:euro-sp"
  "S4393917527:ccs"
  "S4363609011:asiaccs"
  "S4306420590:ndss"
  "S4306417673:acsac"
  "S7407087861:satml"
  "S7407088062:raid"
  "S12529635:computers-and-security"
  "S61310614:tifs"
  "S133795288:tdsc"
)
STRANDS=(
  "large language model cognitive bias"
  "large language model persuasion manipulation"
  "jailbreak psychological"
  "LLM judge evaluator bias"
  "LLM agent social engineering"
)

for ventry in "${VENUES[@]}"; do
  vid="${ventry%%:*}"; vname="${ventry##*:}"; j=0
  for q in "${STRANDS[@]}"; do
    j=$((j+1))
    out="$RUNS/V-${vname}-$(printf '%02d' $j).json"
    [ -s "$out" ] && { echo "skip  [$vname] $q"; continue; }
    printf 'run   [%-22s] %-44s ... ' "$vname" "$q"
    sleep 3
    if timeout 300 phd search -query "$q" -topic-id "$TOPIC_ID" -providers openalex \
         -venue "$vid" -max-results 200 -start-year 2022 > "$out" 2>"$out.err"; then
      python3 -c "
import json
d=json.load(open('$out')); print('found=%d stored=%d' % (d['providers'][0]['found'], d['stored']))" || echo unparseable
    else
      echo "FAILED/TIMEOUT"; rm -f "$out"
    fi
  done
done
echo "venue search complete"
