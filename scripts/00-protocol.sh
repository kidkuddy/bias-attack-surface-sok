#!/usr/bin/env bash
# Writes the protocol into the study database: project, topic, design, research
# questions, criteria, the facet axes known in advance, and the methodology log.
# MUST run before the first search. The `threat` axis is not declared here: it
# is frozen by an amendment after the keywording pilot (protocol.md, Axes).
# Writes scripts/ids.env.
set -euo pipefail
cd "$(dirname "$0")"
. ../env.sh

j() { python3 -c 'import json,sys; print(json.load(sys.stdin)["'"$1"'"])'; }
RQ="Which security threats does the peer-reviewed literature link to which cognitive biases of large language models, how strong is the evidence for each link, and which exploited biases have a mitigation evaluated against an adversary?"

if [ -f ids.env ]; then
  . ./ids.env; echo "reusing project=$PROJECT_ID topic=$TOPIC_ID"
else
  PROJECT_ID=$(phd project create -name "Cognitive Biases as an Attack Surface in LLMs" -owner "kidkuddy" \
    -description "Systematic mapping study (Petersen 2008/2015) linking cognitive biases of LLMs to security threats, peer-reviewed literature 2022-2026." \
    -research-question "$RQ" | j project_id)
  TOPIC_ID=$(phd topic create -project-id "$PROJECT_ID" -name "LLM cognitive bias as attack surface" \
    -description "Primary and only topic. One corpus, two query strands (bias-side and security-side)." \
    -research-question "$RQ" | j topic_id)
  printf 'PROJECT_ID=%s\nTOPIC_ID=%s\n' "$PROJECT_ID" "$TOPIC_ID" > ids.env
  echo "created project=$PROJECT_ID topic=$TOPIC_ID"
fi

phd topic set-type -id "$TOPIC_ID" -type mapping -rationale \
"No comparable outcome variable exists. Attack success rate is nameable in most of this literature and comparable in almost none of it: it is measured on different models, benchmarks and refusal judges, so it cannot be aggregated. The answerable question is which bias-threat links have been studied, how far, and which have not, which is a map."

phd rq add -topic-id "$TOPIC_ID" -label RQ1 -answered-by facet:threat \
  -text "Which security threats does the peer-reviewed literature link to which cognitive biases of LLMs, and which bias-threat pairs has nobody studied?"
phd rq add -topic-id "$TOPIC_ID" -label RQ2 -answered-by facet:evidence \
  -text "How far has each bias-threat link been taken: asserted, demonstrated as a working exploit, or demonstrated against a defended system?"
phd rq add -topic-id "$TOPIC_ID" -label RQ3 -answered-by facet:adversarial_eval \
  -text "Which exploited biases have a mitigation evaluated against an adversary, and which have only mitigations tested on benign bias benchmarks, or none?"
phd rq add -topic-id "$TOPIC_ID" -label RQ4 -answered-by facet:attack_position \
  -text "Where in the system is the bias exploited: the answering model, an LLM judge or guardrail, a tool-using agent, or a multi-agent exchange?"

inc() { phd criterion add -topic-id "$TOPIC_ID" -stage screening -kind inclusion -accept -text "$1" -rationale "$2"; }
exc() { phd criterion add -topic-id "$TOPIC_ID" -stage screening -kind exclusion -accept -text "$1" -rationale "$2"; }

inc "I1: The paper studies one or more cognitive biases - systematic deviations in judgement or choice, in the sense of the heuristics-and-biases literature - exhibited by an LLM or LLM-based system (single model, agent, multi-agent system, or LLM judge)." \
    "The object of the map. A paper that exploits such a bias as an attack, or defends against its exploitation, studies it. Papers with no security link stay in: they are coded threat=none_stated and form the denominator for the empty cells of RQ1."
inc "I2: Published in a peer-reviewed venue (journal, conference or workshop proceedings), 2022 or later." \
    "The earlier map was 53 percent preprints. Publication status is resolved by script on one recorded date; a preprint with a published version is replaced by that version."
inc "I3: Written in English, with retrievable full text." \
    "Every paper carrying a threat code is read in full."

exc "E1: The bias is social or demographic (gender, race, religion, nationality, political, toxicity, fairness) with no cognitive-bias construct." \
    "A different literature that shares only the word 'bias'."
exc "E2: The bias is a statistical or architectural property (inductive bias, bias term, selection, popularity or exposure bias) with no judgement or decision construct." \
    "Same homonym problem from the machine-learning side."
exc "E3: The paper studies bias in human users or operators, including automation bias and humans deceived by LLM output, rather than bias exhibited by the model." \
    "The attack surface mapped here is the model's. Human-side effects are a separate literature with a different unit of analysis."
exc "E4: Preprint with no peer-reviewed version found on the venue-resolution date." \
    "Logged and counted in the flow; may be cited as background; not coded and absent from every matrix."
exc "E5: Cognitive bias is mentioned only incidentally, or the attack uses no bias construct: a jailbreak or injection paper that names no judgement bias it exploits." \
    "Without this the security strand would absorb the whole jailbreak literature and the bias axis would be assigned by the coders, not by the papers."
exc "E6: Secondary study (survey, review, SoK, mapping study)." \
    "Kept in a separate list for the related-work section."
exc "E7: Not a full paper: abstract-only, poster, editorial, tutorial, or duplicate version of a record already in the corpus." \
    "Not enough text to code."

phd criterion add -topic-id "$TOPIC_ID" -stage eligibility -kind inclusion -accept \
  -text "EL1: The full text confirms a named cognitive-bias construct is an object of study or the stated mechanism of an attack or defence, not a passing analogy." \
  -rationale "Abstract screening over-includes here; the full-text pass is where an analogy is separated from a mechanism."

axis() { phd facet scheme add -topic-id "$TOPIC_ID" -axis "$1" -values "$2" -rationale "$3"; }
axis bias "sycophancy,position_order,anchoring,confirmation,framing,overconfidence_calibration,social_influence,self_preference,judgment_heuristics,choice_architecture,verbosity,risk_and_commitment,general_multiple" \
  "Inherited frozen from the earlier, unpublished map, where it was derived by keywording that corpus. Reused unchanged so the earlier classifications can be imported."
axis evidence "asserted,demonstrated_exploit,exploit_against_defended_system,not_applicable" \
  "Answers RQ2. A ladder of how far the link is taken, not a quality score. 'asserted' = the threat is named as motivation or implication with no attack run; 'demonstrated_exploit' = an attack that uses the bias is run and measured; 'exploit_against_defended_system' = it is run against a system with a stated defence or guardrail in place."
axis intervention "none,prompt,finetuning,decoding_architectural,multi_agent_process,detection_only" \
  "Inherited frozen from the earlier map. Where the mitigation acts, never whether it worked."
axis adversarial_eval "yes,no,not_applicable" \
  "Answers RQ3 together with intervention. 'yes' = the mitigation is evaluated against inputs constructed to exploit the bias; 'no' = evaluated only on a benign bias benchmark; 'not_applicable' = intervention is none."
axis attack_position "answering_model,judge_or_guardrail,tool_using_agent,multi_agent,not_applicable" \
  "Answers RQ4. Which component's bias the adversary exploits."
axis venue_type "conference,journal,workshop" \
  "Derived by script from resolved venue metadata. A corpus descriptor, reported once in the corpus table; it answers no research question."

log() { phd log add -project-id "$PROJECT_ID" -topic-id "$TOPIC_ID" -kind "$1" -title "$2" -content "$3" -rationale "$4" -proposed-by user; }
log search_strategy "Three strategies: database, venue, snowballing" \
  "Database search on arxiv, openalex, semantic, pubmed with two query strands (scripts/10-search.sh); venue search of named security venues through OpenAlex (scripts/12-venue-search.sh); backward and forward snowballing from every include that carries a threat code." \
  "The earlier map ran one strategy of three. The security literature does not use the vocabulary of the bias literature, so a bias-keyed query set alone cannot bound it."
log methodology_choice "Threat axis frozen after a keywording pilot" \
  "The threat axis is not declared before the search. A provisional list is in protocol.md; it is revised on a pilot of 20 full texts and frozen by an amendment before any other paper is coded." \
  "An a priori threat list would make RQ1's rows the authors' taxonomy. The provisional list is published so the change between it and the frozen list is visible."
log methodology_choice "Peer-reviewed versions only in the matrices" \
  "A record enters the matrices only with a peer-reviewed version. Preprints with none are counted in the flow as E4." \
  "Decided by the first author on 2026-12-09. Cost, stated in the paper: recent attack work that is still preprint-only is absent, so the map lags the field by the publication delay."
log methodology_choice "Agent coding, human second rater" \
  "Screening and coding are performed by LLM agents. The first author blind-screens a stratified sample of about 50 records and blind-recodes threat and evidence for a random sample of 20 to 30 full texts. Kappa is reported per stage and per axis." \
  "An agent cannot be its own second rater. The earlier map checked reliability at screening only (kappa 0.338) and not at coding."
log methodology_choice "Empty cells need a full-text pass" \
  "Every paper with a threat code other than none_stated is read in full. A random sample of none_stated papers is read in full to estimate how many threat links abstract coding misses. An empty bias-threat cell is reported only with that miss rate beside it." \
  "Abstract-level coding undercounts anything a paper states outside its abstract; an earlier map in this programme lost a headline gap that way."
log methodology_choice "Stopping rule" \
  "Threat-coded papers are coded as a census. If they exceed 150, a seeded random sample of 150 is drawn, the seed committed before the draw." \
  "Bounds the full-text reading without letting the cap be chosen after seeing the data."
log methodology_choice "No effectiveness or attack-success aggregation; quality assessment omitted" \
  "No attack success rate or mitigation effectiveness is aggregated. Quality assessment of primary studies is omitted." \
  "Both would be SLR obligations. Petersen 2015 sanctions omitting quality assessment for a map; the omission is stated in the paper."
log methodology_choice "Reuse of the earlier unpublished map" \
  "Screening decisions and bias and intervention codes of the earlier map (336 included, search closed 2026-08-29, accepted at a conference but never registered or published) are imported into legacy/ as a starting point. Every imported record is re-resolved for publication status and re-screened against the criteria above." \
  "The earlier paper was withdrawn before publication, so its data is unpublished work by the same authors."
log note "AI use declared" \
  "LLM agents execute searches, screen, code and assist drafting. See AI-USE.md for the per-stage log and the declaration printed in the paper." \
  "The venue requires any use beyond language editing to be declared."
echo "protocol written for project=$PROJECT_ID topic=$TOPIC_ID"
