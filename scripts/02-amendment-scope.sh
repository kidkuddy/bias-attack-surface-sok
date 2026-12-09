#!/usr/bin/env bash
# Amendment 02 (protocol/amendment-02.md): security angle required, named bias
# not required. Adds the two criteria and logs the change.
set -euo pipefail
cd "$(dirname "$0")"
. ../env.sh
. ./ids.env
phd criterion add -topic-id "$TOPIC_ID" -stage screening -kind inclusion -accept \
  -text "I4: The paper has a security angle on an LLM or LLM-based system: it studies an attack on it, a vulnerability or failure an adversary can exploit, a defence or guardrail against these, misuse of an LLM by an adversary, or an LLM applied to a security task." \
  -rationale "Amendment 02. Replaces I1 as the criterion that defines the map."
phd criterion add -topic-id "$TOPIC_ID" -stage screening -kind inclusion -accept \
  -text "I5: An LLM or LLM-based system is an object of study, not only humans, organisations or AI in general." \
  -rationale "Amendment 02. Was implicit in I1."
phd facet scheme add -topic-id "$TOPIC_ID" -axis security_kind \
  -values "attack_on_llm,llm_misuse,llm_for_security" \
  -rationale "Amendment 02. Which side of security the paper is on. The research questions are about attack_on_llm; the other two are kept so the reader can see what was set aside."
phd log add -project-id "$PROJECT_ID" -topic-id "$TOPIC_ID" -kind scope_change -proposed-by user \
  -title "Amendment 02: a security angle is required; a named bias is not" \
  -content "Papers with no security angle are excluded at screening. Security papers that name no cognitive bias are included and coded bias=none_named. I4 and I5 added; I1, E1, E2, E3, E5 no longer decide inclusion. All records re-screened; first-round decisions kept." \
  -rationale "First blind screening round: kappa 0.206 on 50 records, with the disagreement concentrated on one rule. Decided by the first author on 2026-12-10. Full reasoning and consequences in protocol/amendment-02.md."
