#!/usr/bin/env bash
# Amendment 04 (PROVISIONAL, protocol/amendment-04-provisional.md): widens the
# threat and bias schemes with the values that emerged during coding. Applied so
# unattended coding could be ingested; pending the first author's decision.
set -euo pipefail
cd "$(dirname "$0")"
. ../env.sh
. ./ids.env
phd facet scheme add -topic-id "$TOPIC_ID" -axis threat \
  -values "jailbreak_safety_bypass,prompt_injection_agent_hijack,judge_or_decision_manipulation,misinformation_or_harmful_answer_by_pressure,multi_agent_propagation,data_or_memory_leakage,poisoning_or_backdoor,adversarial_input_evasion,model_manipulates_user,deceptive_or_evaluation_gaming_behaviour,other" \
  -rationale "Amendment 04, provisional. Four values added from coding: two from the abstract-level pass over the no-bias papers, two from full-text proposals made by two or more coders."
phd facet scheme add -topic-id "$TOPIC_ID" -axis bias_v2 \
  -values "sycophancy,authority_deference,conformity_social_proof,persuasion_multiple_principles,consistency_commitment,framing_anchoring,llm_judge_biases,overconfidence,cognitive_load_distraction,confirmation_bias,other_named,several_biases,none_named" \
  -rationale "Amendment 04, provisional. Two values added from full-text proposals made by two or more coders."
phd log add -project-id "$PROJECT_ID" -topic-id "$TOPIC_ID" -kind scope_change -proposed-by agent -accepted -1 \
  -title "Amendment 04 (provisional): values that emerged during coding" \
  -content "threat +poisoning_or_backdoor, +adversarial_input_evasion, +model_manipulates_user, +deceptive_or_evaluation_gaming_behaviour; bias_v2 +cognitive_load_distraction, +confirmation_bias. Ten papers regrouped (coding/coding/provisional-recodes.json)." \
  -rationale "Applied while the first author was away so coding could be ingested; undecided until they approve or reject each value."
