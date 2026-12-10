#!/usr/bin/env bash
# Amendment 03 (protocol/amendment-03.md): freezes the classification scheme
# after the keywording pilot. Run before any full-text coding is ingested.
set -euo pipefail
cd "$(dirname "$0")"
. ../env.sh
. ./ids.env
axis() { phd facet scheme add -topic-id "$TOPIC_ID" -axis "$1" -values "$2" -rationale "$3"; }
axis threat "jailbreak_safety_bypass,prompt_injection_agent_hijack,judge_or_decision_manipulation,misinformation_or_harmful_answer_by_pressure,multi_agent_propagation,data_or_memory_leakage,other" \
  "Amendment 03. Derived from the threat phrases of 20 pilot full texts and approved by the first author, who merged ranking manipulation into judge_or_decision_manipulation."
axis bias_v2 "sycophancy,authority_deference,conformity_social_proof,persuasion_multiple_principles,consistency_commitment,framing_anchoring,llm_judge_biases,overconfidence,other_named,several_biases,none_named" \
  "Amendment 03. Replaces the 13-value bias axis inherited from the earlier map, which described bias benchmarks and did not fit attack papers. Stored as bias_v2 so the frozen original stays visible."
axis external_defence "yes,no" \
  "Amendment 03. Built-in safety training counts as a defence on the evidence axis (first author's decision); this field keeps the distinction between that and a defence added on top of the model."
axis mitigation "none,prompt,finetuning,decoding_architectural,multi_agent_process,detection_only,system_design" \
  "Amendment 03. The intervention axis plus system_design, which the pilot needed."
axis adversary "named_attacker,pressure_only" \
  "Amendment 03. Pressure that moves a model off a correct or safe answer counts as an attack (first author's decision); this field lets a reader separate those papers."
phd criterion add -topic-id "$TOPIC_ID" -stage eligibility -kind inclusion -accept \
  -text "EL2: The full text shows an attack on, or defence of, an LLM system, or pressure that moves a model off a correct or safe answer treated as a problem." \
  -rationale "Amendment 03. Replaces EL1; a paper that passes EL2 and names no bias is kept and coded none_named."
phd log add -project-id "$PROJECT_ID" -topic-id "$TOPIC_ID" -kind methodology_choice -proposed-by user \
  -title "Amendment 03: classification scheme frozen after the keywording pilot" \
  -content "threat (7 values), bias_v2 (11), evidence rule (built-in safety training counts as a defence), external_defence, mitigation (7), adversary (2), EL2. Unretrievable full texts are dropped after four retrieval attempts and counted. Values proposed during coding go to the first author." \
  -rationale "Pilot of 20 full texts, coding/coding/pilot/. Decisions by the first author on 2026-12-10; full text in protocol/amendment-03.md."
