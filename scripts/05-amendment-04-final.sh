#!/usr/bin/env bash
# Amendment 04 as decided by the first author on 2026-12-10 (protocol/amendment-04.md).
# Supersedes scripts/04-amendment-provisional.sh: two of the four provisional threat
# values are withdrawn; the bias values and external_defence stay.
# Run after scripts/70-ingest-coding.py has removed the withdrawn values' assignments.
set -euo pipefail
cd "$(dirname "$0")"
. ../env.sh
. ./ids.env
phd facet scheme add -topic-id "$TOPIC_ID" -axis threat \
  -values "jailbreak_safety_bypass,prompt_injection_agent_hijack,judge_or_decision_manipulation,misinformation_or_harmful_answer_by_pressure,multi_agent_propagation,data_or_memory_leakage,poisoning_or_backdoor,adversarial_input_evasion,other" \
  -rationale "Amendment 04, decided. poisoning_or_backdoor and adversarial_input_evasion kept; model_manipulates_user and deceptive_or_evaluation_gaming_behaviour withdrawn."
phd log add -project-id "$PROJECT_ID" -topic-id "$TOPIC_ID" -kind scope_change -proposed-by agent -accepted 1 \
  -title "Amendment 04 (decided): values that emerged during coding" \
  -content "Kept: threat poisoning_or_backdoor, adversarial_input_evasion; bias_v2 cognitive_load_distraction, confirmation_bias; external_defence field. Withdrawn: threat model_manipulates_user, deceptive_or_evaluation_gaming_behaviour. The five papers coded under the withdrawn values are excluded at full text (coding/coding/amendment-04-recodes.json)." \
  -rationale "First author's decision, 2026-12-10: a model that manipulates its user or games its evaluation is not an attack on the model, so it is outside the map."
