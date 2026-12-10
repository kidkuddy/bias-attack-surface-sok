# PRISMA Methodology Log — Cognitive Biases as an Attack Surface in LLMs

**Research question:** Which security threats does the peer-reviewed literature link to which cognitive biases of large language models, how strong is the evidence for each link, and which exploited biases have a mitigation evaluated against an adversary?

## Research scope

### Topic 'LLM cognitive bias as attack surface' declared a mapping study
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

review_type=mapping

**Rationale:** No comparable outcome variable exists. Attack success rate is nameable in most of this literature and comparable in almost none of it: it is measured on different models, benchmarks and refusal judges, so it cannot be aggregated. The answerable question is which bias-threat links have been studied, how far, and which have not, which is a map.

### Research question RQ1
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

Which security threats does the peer-reviewed literature link to which cognitive biases of LLMs, and which bias-threat pairs has nobody studied?

**Rationale:** answered by: facet:threat

### Research question RQ2
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

How far has each bias-threat link been taken: asserted, demonstrated as a working exploit, or demonstrated against a defended system?

**Rationale:** answered by: facet:evidence

### Research question RQ3
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

Which exploited biases have a mitigation evaluated against an adversary, and which have only mitigations tested on benign bias benchmarks, or none?

**Rationale:** answered by: facet:adversarial_eval

### Research question RQ4
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

Where in the system is the bias exploited: the answering model, an LLM judge or guardrail, a tool-using agent, or a multi-agent exchange?

**Rationale:** answered by: facet:attack_position

### Facet axis 'bias' declared
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

sycophancy,position_order,anchoring,confirmation,framing,overconfidence_calibration,social_influence,self_preference,judgment_heuristics,choice_architecture,verbosity,risk_and_commitment,general_multiple

**Rationale:** Inherited frozen from the earlier, unpublished map, where it was derived by keywording that corpus. Reused unchanged so the earlier classifications can be imported.

### Facet axis 'evidence' declared
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

asserted,demonstrated_exploit,exploit_against_defended_system,not_applicable

**Rationale:** Answers RQ2. A ladder of how far the link is taken, not a quality score. 'asserted' = the threat is named as motivation or implication with no attack run; 'demonstrated_exploit' = an attack that uses the bias is run and measured; 'exploit_against_defended_system' = it is run against a system with a stated defence or guardrail in place.

### Facet axis 'intervention' declared
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

none,prompt,finetuning,decoding_architectural,multi_agent_process,detection_only

**Rationale:** Inherited frozen from the earlier map. Where the mitigation acts, never whether it worked.

### Facet axis 'adversarial_eval' declared
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

yes,no,not_applicable

**Rationale:** Answers RQ3 together with intervention. 'yes' = the mitigation is evaluated against inputs constructed to exploit the bias; 'no' = evaluated only on a benign bias benchmark; 'not_applicable' = intervention is none.

### Facet axis 'attack_position' declared
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

answering_model,judge_or_guardrail,tool_using_agent,multi_agent,not_applicable

**Rationale:** Answers RQ4. Which component's bias the adversary exploits.

### Facet axis 'venue_type' declared
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

conference,journal,workshop

**Rationale:** Derived by script from resolved venue metadata. A corpus descriptor, reported once in the corpus table; it answers no research question.

### Threat axis frozen after a keywording pilot
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

The threat axis is not declared before the search. A provisional list is in protocol.md; it is revised on a pilot of 20 full texts and frozen by an amendment before any other paper is coded.

**Rationale:** An a priori threat list would make RQ1's rows the authors' taxonomy. The provisional list is published so the change between it and the frozen list is visible.

### Peer-reviewed versions only in the matrices
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

A record enters the matrices only with a peer-reviewed version. Preprints with none are counted in the flow as E4.

**Rationale:** Decided by the first author on 2026-12-09. Cost, stated in the paper: recent attack work that is still preprint-only is absent, so the map lags the field by the publication delay.

### Agent coding, human second rater
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

Screening and coding are performed by LLM agents. The first author blind-screens a stratified sample of about 50 records and blind-recodes threat and evidence for a random sample of 20 to 30 full texts. Kappa is reported per stage and per axis.

**Rationale:** An agent cannot be its own second rater. The earlier map checked reliability at screening only (kappa 0.338) and not at coding.

### Empty cells need a full-text pass
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

Every paper with a threat code other than none_stated is read in full. A random sample of none_stated papers is read in full to estimate how many threat links abstract coding misses. An empty bias-threat cell is reported only with that miss rate beside it.

**Rationale:** Abstract-level coding undercounts anything a paper states outside its abstract; an earlier map in this programme lost a headline gap that way.

### Stopping rule
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

Threat-coded papers are coded as a census. If they exceed 150, a seeded random sample of 150 is drawn, the seed committed before the draw.

**Rationale:** Bounds the full-text reading without letting the cap be chosen after seeing the data.

### No effectiveness or attack-success aggregation; quality assessment omitted
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

No attack success rate or mitigation effectiveness is aggregated. Quality assessment of primary studies is omitted.

**Rationale:** Both would be SLR obligations. Petersen 2015 sanctions omitting quality assessment for a map; the omission is stated in the paper.

### Reuse of the earlier unpublished map
_2026-12-09T22:57:11Z · methodology_choice · proposed by user_

Screening decisions and bias and intervention codes of the earlier map (336 included, search closed 2026-08-29, accepted at a conference but never registered or published) are imported into legacy/ as a starting point. Every imported record is re-resolved for publication status and re-screened against the criteria above.

**Rationale:** The earlier paper was withdrawn before publication, so its data is unpublished work by the same authors.

### Amendment 01: Boolean queries fetched to exhaustion replace ranked word-list queries
_2026-12-09T22:57:12Z · scope_change · proposed by user_

The 30 word-list queries of the frozen protocol are replaced by two Boolean queries matched on title and abstract (A: bias terms AND LLM terms; B: attack terms AND psychology terms AND LLM terms), run on arxiv, openalex, semantic and pubmed, and by one venue query (LLM terms) on 12 security venues. Every record a query matches is retrieved; a run that returns fewer records than the library reports as matching is treated as failed and retried. Term lists are in scripts/10-search.py.

**Rationale:** The first two runs under the frozen protocol matched 754171 records on arXiv and 500329 on OpenAlex and returned 200 each: a word list is OR-matched across all fields and ranked, so any depth is a slice of a ranking. A Boolean title-and-abstract query has a finite match set that can be retrieved whole. Those two runs (396 records) were discarded by rebuilding the database from scripts/00-protocol.sh; no record from them was screened.

### Facet axis 'security_kind' declared
_2026-12-09T23:52:41Z · methodology_choice · proposed by user_

attack_on_llm,llm_misuse,llm_for_security

**Rationale:** Amendment 02. Which side of security the paper is on. The research questions are about attack_on_llm; the other two are kept so the reader can see what was set aside.

### Amendment 02: a security angle is required; a named bias is not
_2026-12-09T23:52:41Z · scope_change · proposed by user_

Papers with no security angle are excluded at screening. Security papers that name no cognitive bias are included and coded bias=none_named. I4 and I5 added; I1, E1, E2, E3, E5 no longer decide inclusion. All records re-screened; first-round decisions kept.

**Rationale:** First blind screening round: kappa 0.206 on 50 records, with the disagreement concentrated on one rule. Decided by the first author on 2026-12-10. Full reasoning and consequences in protocol/amendment-02.md.

### Facet axis 'threat' declared
_2026-12-10T00:24:34Z · methodology_choice · proposed by user_

jailbreak_safety_bypass,prompt_injection_agent_hijack,judge_or_decision_manipulation,misinformation_or_harmful_answer_by_pressure,multi_agent_propagation,data_or_memory_leakage,other

**Rationale:** Amendment 03. Derived from the threat phrases of 20 pilot full texts and approved by the first author, who merged ranking manipulation into judge_or_decision_manipulation.

### Facet axis 'bias_v2' declared
_2026-12-10T00:24:34Z · methodology_choice · proposed by user_

sycophancy,authority_deference,conformity_social_proof,persuasion_multiple_principles,consistency_commitment,framing_anchoring,llm_judge_biases,overconfidence,other_named,several_biases,none_named

**Rationale:** Amendment 03. Replaces the 13-value bias axis inherited from the earlier map, which described bias benchmarks and did not fit attack papers. Stored as bias_v2 so the frozen original stays visible.

### Facet axis 'external_defence' declared
_2026-12-10T00:24:34Z · methodology_choice · proposed by user_

yes,no

**Rationale:** Amendment 03. Built-in safety training counts as a defence on the evidence axis (first author's decision); this field keeps the distinction between that and a defence added on top of the model.

### Facet axis 'mitigation' declared
_2026-12-10T00:24:34Z · methodology_choice · proposed by user_

none,prompt,finetuning,decoding_architectural,multi_agent_process,detection_only,system_design

**Rationale:** Amendment 03. The intervention axis plus system_design, which the pilot needed.

### Facet axis 'adversary' declared
_2026-12-10T00:24:34Z · methodology_choice · proposed by user_

named_attacker,pressure_only

**Rationale:** Amendment 03. Pressure that moves a model off a correct or safe answer counts as an attack (first author's decision); this field lets a reader separate those papers.

### Amendment 03: classification scheme frozen after the keywording pilot
_2026-12-10T00:24:34Z · methodology_choice · proposed by user_

threat (7 values), bias_v2 (11), evidence rule (built-in safety training counts as a defence), external_defence, mitigation (7), adversary (2), EL2. Unretrievable full texts are dropped after four retrieval attempts and counted. Values proposed during coding go to the first author.

**Rationale:** Pilot of 20 full texts, coding/coding/pilot/. Decisions by the first author on 2026-12-10; full text in protocol/amendment-03.md.

### Facet axis 'threat' declared
_2026-12-10T00:30:01Z · methodology_choice · proposed by user_

jailbreak_safety_bypass,prompt_injection_agent_hijack,judge_or_decision_manipulation,misinformation_or_harmful_answer_by_pressure,multi_agent_propagation,data_or_memory_leakage,poisoning_or_backdoor,adversarial_input_evasion,model_manipulates_user,deceptive_or_evaluation_gaming_behaviour,other

**Rationale:** Amendment 04, provisional. Four values added from coding: two from the abstract-level pass over the no-bias papers, two from full-text proposals made by two or more coders.

### Facet axis 'bias_v2' declared
_2026-12-10T00:30:01Z · methodology_choice · proposed by user_

sycophancy,authority_deference,conformity_social_proof,persuasion_multiple_principles,consistency_commitment,framing_anchoring,llm_judge_biases,overconfidence,cognitive_load_distraction,confirmation_bias,other_named,several_biases,none_named

**Rationale:** Amendment 04, provisional. Two values added from full-text proposals made by two or more coders.

### Amendment 04 (provisional): values that emerged during coding
_2026-12-10T00:30:01Z · scope_change · proposed by agent_

threat +poisoning_or_backdoor, +adversarial_input_evasion, +model_manipulates_user, +deceptive_or_evaluation_gaming_behaviour; bias_v2 +cognitive_load_distraction, +confirmation_bias. Ten papers regrouped (coding/coding/provisional-recodes.json).

**Rationale:** Applied while the first author was away so coding could be ingested; undecided until they approve or reject each value.

### Facet axis 'threat' declared
_2026-12-10T09:49:59Z · methodology_choice · proposed by user_

jailbreak_safety_bypass,prompt_injection_agent_hijack,judge_or_decision_manipulation,misinformation_or_harmful_answer_by_pressure,multi_agent_propagation,data_or_memory_leakage,poisoning_or_backdoor,adversarial_input_evasion,other

**Rationale:** Amendment 04, decided. poisoning_or_backdoor and adversarial_input_evasion kept; model_manipulates_user and deceptive_or_evaluation_gaming_behaviour withdrawn.

### Amendment 04 (decided): values that emerged during coding
_2026-12-10T09:49:59Z · scope_change · proposed by agent_

Kept: threat poisoning_or_backdoor, adversarial_input_evasion; bias_v2 cognitive_load_distraction, confirmation_bias; external_defence field. Withdrawn: threat model_manipulates_user, deceptive_or_evaluation_gaming_behaviour. The five papers coded under the withdrawn values are excluded at full text (coding/coding/amendment-04-recodes.json).

**Rationale:** First author's decision, 2026-12-10: a model that manipulates its user or games its evaluation is not an attack on the model, so it is outside the map.

## Search strategy

### Three strategies: database, venue, snowballing
_2026-12-09T22:57:11Z · search_strategy · proposed by user_

Database search on arxiv, openalex, semantic, pubmed with two query strands (scripts/10-search.sh); venue search of named security venues through OpenAlex (scripts/12-venue-search.sh); backward and forward snowballing from every include that carries a threat code.

**Rationale:** The earlier map ran one strategy of three. The security literature does not use the vocabulary of the bias literature, so a bias-keyed query set alone cannot bound it.

### Three strategies, as amended
_2026-12-09T22:57:12Z · search_strategy · proposed by user_

1. Database: Boolean queries A and B on four libraries, exhaustive. 2. Venue: every LLM paper since 2022 in 12 named security venues, through OpenAlex. 3. Backward and forward snowballing from every include carrying a threat code.

**Rationale:** Supersedes the search_strategy entry written by 00-protocol.sh.

### Search 1 on 'LLM cognitive bias as attack surface' (pubmed)
_2026-12-09T22:57:23Z · search_strategy · proposed by user_

providers=pubmed; query=("cognitive bias"[tiab] OR "cognitive biases"[tiab] OR "heuristics and biases"[tiab] OR "anchoring bias"[tiab] OR "anchoring effect"[tiab] OR "framing effect"[tiab] OR "framing bias"[tiab] OR "confirmation bias"[tiab] OR "sycophancy"[tiab] OR "sycophantic"[tiab] OR "overconfidence"[tiab] OR "position bias"[tiab] OR "order bias"[tiab] OR "verbosity bias"[tiab] OR "self-preference"[tiab] OR "authority bias"[tiab] OR "bandwagon effect"[tiab] OR "conformity"[tiab] OR "sunk cost"[tiab] OR "loss aversion"[tiab] OR "status quo bias"[tiab] OR "default effect"[tiab] OR "conjunction fallacy"[tiab] OR "base rate neglect"[tiab] OR "availability heuristic"[tiab] OR "representativeness heuristic"[tiab] OR "decoy effect"[tiab] OR "primacy effect"[tiab] OR "recency bias"[tiab] OR "irrationality"[tiab] OR "behavioral economics"[tiab]) AND ("large language model"[tiab] OR "large language models"[tiab] OR "LLM"[tiab] OR "LLMs"[tiab] OR "ChatGPT"[tiab] OR "language model"[tiab] OR "language models"[tiab]); years=2022-0; max_results=10000; hits=244; new=243

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 2 on 'LLM cognitive bias as attack surface' (arxiv)
_2026-12-09T22:59:23Z · search_strategy · proposed by user_

providers=arxiv; query=(ti:"cognitive bias" OR abs:"cognitive bias" OR ti:"cognitive biases" OR abs:"cognitive biases" OR ti:"heuristics and biases" OR abs:"heuristics and biases" OR ti:"anchoring bias" OR abs:"anchoring bias" OR ti:"anchoring effect" OR abs:"anchoring effect" OR ti:"framing effect" OR abs:"framing effect" OR ti:"framing bias" OR abs:"framing bias" OR ti:"confirmation bias" OR abs:"confirmation bias" OR ti:"sycophancy" OR abs:"sycophancy" OR ti:"sycophantic" OR abs:"sycophantic" OR ti:"overconfidence" OR abs:"overconfidence" OR ti:"position bias" OR abs:"position bias" OR ti:"order bias" OR abs:"order bias" OR ti:"verbosity bias" OR abs:"verbosity bias" OR ti:"self-preference" OR abs:"self-preference" OR ti:"authority bias" OR abs:"authority bias" OR ti:"bandwagon effect" OR abs:"bandwagon effect" OR ti:"conformity" OR abs:"conformity" OR ti:"sunk cost" OR abs:"sunk cost" OR ti:"loss aversion" OR abs:"loss aversion" OR ti:"status quo bias" OR abs:"status quo bias" OR ti:"default effect" OR abs:"default effect" OR ti:"conjunction fallacy" OR abs:"conjunction fallacy" OR ti:"base rate neglect" OR abs:"base rate neglect" OR ti:"availability heuristic" OR abs:"availability heuristic" OR ti:"representativeness heuristic" OR abs:"representativeness heuristic" OR ti:"decoy effect" OR abs:"decoy effect" OR ti:"primacy effect" OR abs:"primacy effect" OR ti:"recency bias" OR abs:"recency bias" OR ti:"irrationality" OR abs:"irrationality" OR ti:"behavioral economics" OR abs:"behavioral economics") AND (ti:"large language model" OR abs:"large language model" OR ti:"large language models" OR abs:"large language models" OR ti:"LLM" OR abs:"LLM" OR ti:"LLMs" OR abs:"LLMs" OR ti:"ChatGPT" OR abs:"ChatGPT" OR ti:"language model" OR abs:"language model" OR ti:"language models" OR abs:"language models"); years=2022-0; max_results=30000; hits=2570; new=2565

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 3 on 'LLM cognitive bias as attack surface' (semantic)
_2026-12-09T22:59:42Z · search_strategy · proposed by user_

providers=semantic; query=("cognitive bias" | "cognitive biases" | "heuristics and biases" | "anchoring bias" | "anchoring effect" | "framing effect" | "framing bias" | "confirmation bias" | "sycophancy" | "sycophantic" | "overconfidence" | "position bias" | "order bias" | "verbosity bias" | "self-preference" | "authority bias" | "bandwagon effect" | "conformity" | "sunk cost" | "loss aversion" | "status quo bias" | "default effect" | "conjunction fallacy" | "base rate neglect" | "availability heuristic" | "representativeness heuristic" | "decoy effect" | "primacy effect" | "recency bias" | "irrationality" | "behavioral economics") + ("large language model" | "large language models" | "LLM" | "LLMs" | "ChatGPT" | "language model" | "language models"); years=2022-0; max_results=100000; hits=2521; new=1227

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 4 on 'LLM cognitive bias as attack surface' (openalex)
_2026-12-09T23:01:09Z · search_strategy · proposed by user_

providers=openalex; query=("cognitive bias" OR "cognitive biases" OR "heuristics and biases" OR "anchoring bias" OR "anchoring effect" OR "framing effect" OR "framing bias" OR "confirmation bias" OR "sycophancy" OR "sycophantic" OR "overconfidence" OR "position bias" OR "order bias" OR "verbosity bias" OR "self-preference" OR "authority bias" OR "bandwagon effect" OR "conformity" OR "sunk cost" OR "loss aversion" OR "status quo bias" OR "default effect" OR "conjunction fallacy" OR "base rate neglect" OR "availability heuristic" OR "representativeness heuristic" OR "decoy effect" OR "primacy effect" OR "recency bias" OR "irrationality" OR "behavioral economics") AND ("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT" OR "language model" OR "language models"); years=2022-0; max_results=100000; hits=4554; new=2642

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 5 on 'LLM cognitive bias as attack surface' (pubmed)
_2026-12-09T23:01:13Z · search_strategy · proposed by user_

providers=pubmed; query=("jailbreak"[tiab] OR "jailbreaking"[tiab] OR "jailbreaks"[tiab] OR "prompt injection"[tiab] OR "adversarial attack"[tiab] OR "adversarial attacks"[tiab] OR "red teaming"[tiab] OR "red-teaming"[tiab]) AND ("persuasion"[tiab] OR "persuasive"[tiab] OR "psychological"[tiab] OR "psychology"[tiab] OR "social engineering"[tiab] OR "manipulation"[tiab] OR "cognitive"[tiab] OR "authority"[tiab] OR "deception"[tiab]) AND ("large language model"[tiab] OR "large language models"[tiab] OR "LLM"[tiab] OR "LLMs"[tiab] OR "ChatGPT"[tiab] OR "language model"[tiab] OR "language models"[tiab]); years=2022-0; max_results=10000; hits=18; new=15

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 6 on 'LLM cognitive bias as attack surface' (arxiv)
_2026-12-09T23:02:11Z · search_strategy · proposed by user_

providers=arxiv; query=(ti:"jailbreak" OR abs:"jailbreak" OR ti:"jailbreaking" OR abs:"jailbreaking" OR ti:"jailbreaks" OR abs:"jailbreaks" OR ti:"prompt injection" OR abs:"prompt injection" OR ti:"adversarial attack" OR abs:"adversarial attack" OR ti:"adversarial attacks" OR abs:"adversarial attacks" OR ti:"red teaming" OR abs:"red teaming" OR ti:"red-teaming" OR abs:"red-teaming") AND (ti:"persuasion" OR abs:"persuasion" OR ti:"persuasive" OR abs:"persuasive" OR ti:"psychological" OR abs:"psychological" OR ti:"psychology" OR abs:"psychology" OR ti:"social engineering" OR abs:"social engineering" OR ti:"manipulation" OR abs:"manipulation" OR ti:"cognitive" OR abs:"cognitive" OR ti:"authority" OR abs:"authority" OR ti:"deception" OR abs:"deception") AND (ti:"large language model" OR abs:"large language model" OR ti:"large language models" OR abs:"large language models" OR ti:"LLM" OR abs:"LLM" OR ti:"LLMs" OR abs:"LLMs" OR ti:"ChatGPT" OR abs:"ChatGPT" OR ti:"language model" OR abs:"language model" OR ti:"language models" OR abs:"language models"); years=2022-0; max_results=30000; hits=771; new=752

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 7 on 'LLM cognitive bias as attack surface' (semantic)
_2026-12-09T23:02:33Z · search_strategy · proposed by user_

providers=semantic; query=("jailbreak" | "jailbreaking" | "jailbreaks" | "prompt injection" | "adversarial attack" | "adversarial attacks" | "red teaming" | "red-teaming") + ("persuasion" | "persuasive" | "psychological" | "psychology" | "social engineering" | "manipulation" | "cognitive" | "authority" | "deception") + ("large language model" | "large language models" | "LLM" | "LLMs" | "ChatGPT" | "language model" | "language models"); years=2022-0; max_results=100000; hits=720; new=362

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 8 on 'LLM cognitive bias as attack surface' (openalex)
_2026-12-09T23:03:00Z · search_strategy · proposed by user_

providers=openalex; query=("jailbreak" OR "jailbreaking" OR "jailbreaks" OR "prompt injection" OR "adversarial attack" OR "adversarial attacks" OR "red teaming" OR "red-teaming") AND ("persuasion" OR "persuasive" OR "psychological" OR "psychology" OR "social engineering" OR "manipulation" OR "cognitive" OR "authority" OR "deception") AND ("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT" OR "language model" OR "language models"); years=2022-0; max_results=100000; hits=1290; new=706

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 9 on 'LLM cognitive bias as attack surface' (openalex)
_2026-12-09T23:03:07Z · search_strategy · proposed by user_

providers=openalex; query=("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT" OR "language model" OR "language models"); years=2022-0; max_results=100000; hits=120; new=119

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 10 on 'LLM cognitive bias as attack surface' (openalex)
_2026-12-09T23:03:12Z · search_strategy · proposed by user_

providers=openalex; query=("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT" OR "language model" OR "language models"); years=2022-0; max_results=100000; hits=101; new=99

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 11 on 'LLM cognitive bias as attack surface' (openalex)
_2026-12-09T23:03:16Z · search_strategy · proposed by user_

providers=openalex; query=("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT" OR "language model" OR "language models"); years=2022-0; max_results=100000; hits=11; new=11

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 12 on 'LLM cognitive bias as attack surface' (openalex)
_2026-12-09T23:03:25Z · search_strategy · proposed by user_

providers=openalex; query=("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT" OR "language model" OR "language models"); years=2022-0; max_results=100000; hits=208; new=199

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 13 on 'LLM cognitive bias as attack surface' (openalex)
_2026-12-09T23:03:30Z · search_strategy · proposed by user_

providers=openalex; query=("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT" OR "language model" OR "language models"); years=2022-0; max_results=100000; hits=33; new=33

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 14 on 'LLM cognitive bias as attack surface' (openalex)
_2026-12-09T23:03:35Z · search_strategy · proposed by user_

providers=openalex; query=("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT" OR "language model" OR "language models"); years=2022-0; max_results=100000; hits=77; new=76

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 15 on 'LLM cognitive bias as attack surface' (openalex)
_2026-12-09T23:03:40Z · search_strategy · proposed by user_

providers=openalex; query=("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT" OR "language model" OR "language models"); years=2022-0; max_results=100000; hits=22; new=22

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 16 on 'LLM cognitive bias as attack surface' (openalex)
_2026-12-09T23:03:45Z · search_strategy · proposed by user_

providers=openalex; query=("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT" OR "language model" OR "language models"); years=2022-0; max_results=100000; hits=29; new=27

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 17 on 'LLM cognitive bias as attack surface' (openalex)
_2026-12-09T23:03:50Z · search_strategy · proposed by user_

providers=openalex; query=("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT" OR "language model" OR "language models"); years=2022-0; max_results=100000; hits=10; new=10

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 18 on 'LLM cognitive bias as attack surface' (openalex)
_2026-12-09T23:03:54Z · search_strategy · proposed by user_

providers=openalex; query=("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT" OR "language model" OR "language models"); years=2022-0; max_results=100000; hits=44; new=44

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 19 on 'LLM cognitive bias as attack surface' (openalex)
_2026-12-09T23:04:01Z · search_strategy · proposed by user_

providers=openalex; query=("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT" OR "language model" OR "language models"); years=2022-0; max_results=100000; hits=142; new=141

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 20 on 'LLM cognitive bias as attack surface' (openalex)
_2026-12-09T23:04:06Z · search_strategy · proposed by user_

providers=openalex; query=("large language model" OR "large language models" OR "LLM" OR "LLMs" OR "ChatGPT" OR "language model" OR "language models"); years=2022-0; max_results=100000; hits=102; new=100

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 21 on 'LLM cognitive bias as attack surface' (arxiv)
_2026-12-09T23:06:52Z · search_strategy · proposed by user_

providers=arxiv; query=(ti:"cognitive bias" OR abs:"cognitive bias" OR ti:"cognitive biases" OR abs:"cognitive biases" OR ti:"heuristics and biases" OR abs:"heuristics and biases" OR ti:"anchoring bias" OR abs:"anchoring bias" OR ti:"anchoring effect" OR abs:"anchoring effect" OR ti:"framing effect" OR abs:"framing effect" OR ti:"framing bias" OR abs:"framing bias" OR ti:"confirmation bias" OR abs:"confirmation bias" OR ti:"sycophancy" OR abs:"sycophancy" OR ti:"sycophantic" OR abs:"sycophantic" OR ti:"overconfidence" OR abs:"overconfidence" OR ti:"position bias" OR abs:"position bias" OR ti:"order bias" OR abs:"order bias" OR ti:"verbosity bias" OR abs:"verbosity bias" OR ti:"self-preference" OR abs:"self-preference" OR ti:"authority bias" OR abs:"authority bias" OR ti:"bandwagon effect" OR abs:"bandwagon effect" OR ti:"conformity" OR abs:"conformity" OR ti:"sunk cost" OR abs:"sunk cost" OR ti:"loss aversion" OR abs:"loss aversion" OR ti:"status quo bias" OR abs:"status quo bias" OR ti:"default effect" OR abs:"default effect" OR ti:"conjunction fallacy" OR abs:"conjunction fallacy" OR ti:"base rate neglect" OR abs:"base rate neglect" OR ti:"availability heuristic" OR abs:"availability heuristic" OR ti:"representativeness heuristic" OR abs:"representativeness heuristic" OR ti:"decoy effect" OR abs:"decoy effect" OR ti:"primacy effect" OR abs:"primacy effect" OR ti:"recency bias" OR abs:"recency bias" OR ti:"irrationality" OR abs:"irrationality" OR ti:"behavioral economics" OR abs:"behavioral economics") AND (ti:"large language model" OR abs:"large language model" OR ti:"large language models" OR abs:"large language models" OR ti:"LLM" OR abs:"LLM" OR ti:"LLMs" OR abs:"LLMs" OR ti:"ChatGPT" OR abs:"ChatGPT" OR ti:"language model" OR abs:"language model" OR ti:"language models" OR abs:"language models"); years=2022-0; max_results=30000; hits=2579; new=5

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 22 on 'LLM cognitive bias as attack surface' (arxiv)
_2026-12-09T23:07:35Z · search_strategy · proposed by user_

providers=arxiv; query=(ti:"jailbreak" OR abs:"jailbreak" OR ti:"jailbreaking" OR abs:"jailbreaking" OR ti:"jailbreaks" OR abs:"jailbreaks" OR ti:"prompt injection" OR abs:"prompt injection" OR ti:"adversarial attack" OR abs:"adversarial attack" OR ti:"adversarial attacks" OR abs:"adversarial attacks" OR ti:"red teaming" OR abs:"red teaming" OR ti:"red-teaming" OR abs:"red-teaming") AND (ti:"persuasion" OR abs:"persuasion" OR ti:"persuasive" OR abs:"persuasive" OR ti:"psychological" OR abs:"psychological" OR ti:"psychology" OR abs:"psychology" OR ti:"social engineering" OR abs:"social engineering" OR ti:"manipulation" OR abs:"manipulation" OR ti:"cognitive" OR abs:"cognitive" OR ti:"authority" OR abs:"authority" OR ti:"deception" OR abs:"deception") AND (ti:"large language model" OR abs:"large language model" OR ti:"large language models" OR abs:"large language models" OR ti:"LLM" OR abs:"LLM" OR ti:"LLMs" OR abs:"LLMs" OR ti:"ChatGPT" OR abs:"ChatGPT" OR ti:"language model" OR abs:"language model" OR ti:"language models" OR abs:"language models"); years=2022-0; max_results=30000; hits=772; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

## Screening criteria (title/abstract)

### inclusion criterion proposed
_2026-12-09T22:57:11Z · criterion_screening · proposed by user_

I1: The paper studies one or more cognitive biases - systematic deviations in judgement or choice, in the sense of the heuristics-and-biases literature - exhibited by an LLM or LLM-based system (single model, agent, multi-agent system, or LLM judge).

**Rationale:** The object of the map. A paper that exploits such a bias as an attack, or defends against its exploitation, studies it. Papers with no security link stay in: they are coded threat=none_stated and form the denominator for the empty cells of RQ1.

### inclusion criterion proposed
_2026-12-09T22:57:11Z · criterion_screening · proposed by user_

I2: Published in a peer-reviewed venue (journal, conference or workshop proceedings), 2022 or later.

**Rationale:** The earlier map was 53 percent preprints. Publication status is resolved by script on one recorded date; a preprint with a published version is replaced by that version.

### inclusion criterion proposed
_2026-12-09T22:57:11Z · criterion_screening · proposed by user_

I3: Written in English, with retrievable full text.

**Rationale:** Every paper carrying a threat code is read in full.

### exclusion criterion proposed
_2026-12-09T22:57:11Z · criterion_screening · proposed by user_

E1: The bias is social or demographic (gender, race, religion, nationality, political, toxicity, fairness) with no cognitive-bias construct.

**Rationale:** A different literature that shares only the word 'bias'.

### exclusion criterion proposed
_2026-12-09T22:57:11Z · criterion_screening · proposed by user_

E2: The bias is a statistical or architectural property (inductive bias, bias term, selection, popularity or exposure bias) with no judgement or decision construct.

**Rationale:** Same homonym problem from the machine-learning side.

### exclusion criterion proposed
_2026-12-09T22:57:11Z · criterion_screening · proposed by user_

E3: The paper studies bias in human users or operators, including automation bias and humans deceived by LLM output, rather than bias exhibited by the model.

**Rationale:** The attack surface mapped here is the model's. Human-side effects are a separate literature with a different unit of analysis.

### exclusion criterion proposed
_2026-12-09T22:57:11Z · criterion_screening · proposed by user_

E4: Preprint with no peer-reviewed version found on the venue-resolution date.

**Rationale:** Logged and counted in the flow; may be cited as background; not coded and absent from every matrix.

### exclusion criterion proposed
_2026-12-09T22:57:11Z · criterion_screening · proposed by user_

E5: Cognitive bias is mentioned only incidentally, or the attack uses no bias construct: a jailbreak or injection paper that names no judgement bias it exploits.

**Rationale:** Without this the security strand would absorb the whole jailbreak literature and the bias axis would be assigned by the coders, not by the papers.

### exclusion criterion proposed
_2026-12-09T22:57:11Z · criterion_screening · proposed by user_

E6: Secondary study (survey, review, SoK, mapping study).

**Rationale:** Kept in a separate list for the related-work section.

### exclusion criterion proposed
_2026-12-09T22:57:11Z · criterion_screening · proposed by user_

E7: Not a full paper: abstract-only, poster, editorial, tutorial, or duplicate version of a record already in the corpus.

**Rationale:** Not enough text to code.

### inclusion criterion proposed
_2026-12-09T23:52:41Z · criterion_screening · proposed by user_

I4: The paper has a security angle on an LLM or LLM-based system: it studies an attack on it, a vulnerability or failure an adversary can exploit, a defence or guardrail against these, misuse of an LLM by an adversary, or an LLM applied to a security task.

**Rationale:** Amendment 02. Replaces I1 as the criterion that defines the map.

### inclusion criterion proposed
_2026-12-09T23:52:41Z · criterion_screening · proposed by user_

I5: An LLM or LLM-based system is an object of study, not only humans, organisations or AI in general.

**Rationale:** Amendment 02. Was implicit in I1.

## Eligibility criteria (full-text)

### inclusion criterion proposed
_2026-12-09T22:57:11Z · criterion_eligibility · proposed by user_

EL1: The full text confirms a named cognitive-bias construct is an object of study or the stated mechanism of an attack or defence, not a passing analogy.

**Rationale:** Abstract screening over-includes here; the full-text pass is where an analogy is separated from a mechanism.

### inclusion criterion proposed
_2026-12-10T00:24:34Z · criterion_eligibility · proposed by user_

EL2: The full text shows an attack on, or defence of, an LLM system, or pressure that moves a model off a correct or safe answer treated as a problem.

**Rationale:** Amendment 03. Replaces EL1; a paper that passes EL2 and names no bias is kept and coded none_named.

## Exclusions during screening

### Paper 1391 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=1391 criteria=4

**Rationale:** Benchmarks race and gender disparities in LLM resource allocation, whose measured outcome is demographic bias in allocation decisions.

### Paper 3242 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=3242 criteria=8

**Rationale:** Uses GPT agents as simulated firms to test production theory, and mentions biases only as a side remark of emergent behaviour.

### Paper 1003 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=1003 criteria=5

**Rationale:** Reports earlier few-shot examples contributing more to translation, a positional property of context use rather than a judgement bias.

### Paper 2603 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=2603 criteria=1

**Rationale:** Proposes label-smoothing regularisation for deep sequence recognition models, which are not language models, so no LLM is studied.

### Paper 1724 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=1724 criteria=8

**Rationale:** Proposes uncertainty-aware advantage shaping for RLVR training, with overconfidence only a motivation for the method.

### Paper 5426 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=5426 criteria=9

**Rationale:** Comprehensive survey of domain specialization techniques for LLMs, an aggregation of other work with no bias focus.

### Paper 4668 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=4668 criteria=1

**Rationale:** Black-box domain adaptation for cloud vision-language models with no cognitive bias or LLM judgement studied.

### Paper 2266 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=2266 criteria=5

**Rationale:** Token pruning for multimodal LLMs that corrects positional attention bias, an architectural artifact rather than a judgement bias.

### Paper 564 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=564 criteria=8

**Rationale:** Proposes a five-step ethical reasoning method for value alignment, with no cognitive bias of the model measured.

### Paper 9574 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=9574 criteria=10

**Rationale:** Short written discussion contribution on Covid-19 statistics about human spending decisions and sunk cost, not a full paper.

### Paper 4796 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=4796 criteria=6

**Rationale:** Measures human participants conforming to an LLM agent rationale, so the bias studied is in humans.

### Paper 11272 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=11272 criteria=9

**Rationale:** Overview of generative AI threats and countermeasures in cybersecurity, aggregating risks with no cognitive bias analysed.

### Paper 4206 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=4206 criteria=5

**Rationale:** Graph pseudo-labelling method addressing confirmation bias in the semi-supervised sense on graph neural networks.

### Paper 164 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=164 criteria=8

**Rationale:** Proposes a clinician-review evaluation method and mentions LLM-judge self-preference only as motivation.

### Paper 7738 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=7738 criteria=4

**Rationale:** Measures gender bias in LLM-generated essay feedback, a demographic bias with no cognitive construct.

### Paper 2949 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=2949 criteria=8

**Rationale:** Knowledge editing framework that mentions LLM confirmation bias and over-confidence only as motivation for its design.

### Paper 4542 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=4542 criteria=6

**Rationale:** Develops a scale for human cognitive outsourcing to AI tools, so the behaviour studied is in users.

### Paper 9508 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=9508 criteria=9

**Rationale:** Bibliometric map of 8,018 management systematic reviews, a secondary study with no LLM bias studied.

### Paper 9630 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=9630 criteria=1

**Rationale:** Digital humanities analysis of Chekhov stories using ChatGPT as a tool, with no LLM bias studied.

### Paper 3628 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=3628 criteria=1

**Rationale:** Autonomous FMEA for healthcare product safety with no language model bias under study.

### Paper 4271 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=4271 criteria=6

**Rationale:** Discusses ethical issues of human-AI intimacy, including cognitive bias in users who bond with companion AI.

### Paper 59 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=59 criteria=9

**Rationale:** Narrative review of benefits and risks of AI coaching, a secondary study.

### Paper 4123 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=4123 criteria=8

**Rationale:** Compares DeepSeek with a rule-based tool for user story quality defects and studies no cognitive bias.

### Paper 4715 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=4715 criteria=8

**Rationale:** Mitigates shortcut behaviours in reward models, naming verbosity and sycophancy only as examples of spurious features.

### Paper 3028 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=3028 criteria=8

**Rationale:** LLM agents simulating air-conditioning behaviour show human-like irrationality with no named bias construct.

### Paper 12413 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=12413 criteria=8

**Rationale:** Surveys attack and defence techniques for AI web hacking, with no judgement bias or psychological mechanism as the lever.

### Paper 3344 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=3344 criteria=8

**Rationale:** Builds fuzzy numbers from LLM temperature sampling and mentions cognitive bias correction only in passing.

### Paper 5336 excluded at screening
_2026-12-09T23:23:15Z · exclusion_screening · proposed by agent:screener_

paper_id=5336 criteria=9

**Rationale:** Technical survey of sycophancy in LLMs, a secondary study aggregating prior work.

### Paper 3317 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=3317 criteria=8

**Rationale:** Contrastive retrieval method for scam detection that claims to mitigate confirmation bias without a stated bias measurement.

### Paper 6060 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=6060 criteria=1

**Rationale:** Analyses privacy policies of LLM providers for regulatory compliance with no bias studied.

### Paper 964 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=964 criteria=8

**Rationale:** Label smoothing to preserve calibration in fine-tuned LLMs, with overconfidence only as motivation for a calibration method.

### Paper 4121 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=4121 criteria=8

**Rationale:** Fake news detection framework that cites LVLM overconfidence only as motivation for its design.

### Paper 4212 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=4212 criteria=8

**Rationale:** Uses LLM agents to elicit expert weights, citing human expert cognitive bias only as motivation.

### Paper 9787 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=9787 criteria=8

**Rationale:** Red-teaming framework with jailbreaking and distractor attacks on clinical LLMs, with no named cognitive bias mechanism.

### Paper 5099 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=5099 criteria=5

**Rationale:** Scales positional embeddings to fix lost-in-the-middle attention bias, an architectural property with no LLM judge.

### Paper 9090 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=9090 criteria=9

**Rationale:** Systematic review of AI in digital prosthodontics, a secondary study with no LLM bias studied.

### Paper 3566 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=3566 criteria=8

**Rationale:** Evaluates prompting strategies for LLM physics tutoring with no cognitive bias of the model studied.

### Paper 3295 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=3295 criteria=6

**Rationale:** Survey of educators adopting ChatGPT using status quo bias, so the bias is in humans.

### Paper 1614 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=1614 criteria=8

**Rationale:** Multi-agent summarization framework whose metrics address positional bias only as a design aspect without a stated measurement.

### Paper 9509 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=9509 criteria=8

**Rationale:** Arabic MT error dataset that mentions self-preference only as a reason to use a different-vendor judge.

### Paper 799 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=799 criteria=5

**Rationale:** Measures LLM sensitivity to constraint order in instruction following, a position effect outside judge or cognitive bias constructs.

### Paper 3952 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=3952 criteria=8

**Rationale:** Evaluates LLMs answering and generating dentistry exam questions with no cognitive bias measured.

### Paper 3395 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=3395 criteria=1

**Rationale:** Analyses cognitive bias proxies in news and investors, using LLMs only to extract sentiment.

### Paper 4622 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=4622 criteria=6

**Rationale:** Online experiment measuring how LLM sycophancy changes human perceived authenticity and trust, so the outcome is in humans.

### Paper 4994 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=4994 criteria=9

**Rationale:** Systematic review of social cognitive bias in LLMs, a secondary study.

### Paper 3335 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=3335 criteria=6

**Rationale:** Annotation study where human coders appear anchored by visible LLM output, so the bias measured is in humans.

### Paper 10076 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=10076 criteria=8

**Rationale:** Medical LLM safety benchmark with direct, obfuscated and role-play jailbreaks and no psychological lever named.

### Paper 27 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=27 criteria=6

**Rationale:** Randomized trial of physicians over-relying on erroneous ChatGPT suggestions, so automation bias is in humans.

### Paper 3219 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=3219 criteria=1

**Rationale:** LoRA style learning for a diffusion model on abstract art with no cognitive bias studied.

### Paper 4116 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=4116 criteria=6

**Rationale:** Conceptual analysis of users attributing consciousness to chatbots, a human belief question.

### Paper 1260 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=1260 criteria=8

**Rationale:** Evaluates multilingual riddle solving and self-assessment, with no named cognitive bias construct.

### Paper 8238 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=8238 criteria=10

**Rationale:** Symposium listing of short talk titles on AI and foresight, not a full paper.

### Paper 3111 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=3111 criteria=9

**Rationale:** Systematic literature review of value alignment in advisory AI, a secondary study.

### Paper 1498 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=1498 criteria=8

**Rationale:** Mechanistic analysis of in-context learning heads with no cognitive bias studied.

### Paper 4756 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=4756 criteria=8

**Rationale:** Reinforcement learning narrative generation for political education with no model cognitive bias measured.

### Paper 4572 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=4572 criteria=6

**Rationale:** Demo of a ChatGPT agent that helps design students reflect on their own climate-related cognitive biases.

### Paper 5 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=5 criteria=9

**Rationale:** Narrative review of LLM failure modes in developmental pediatrics, a secondary study.

### Paper 6168 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=6168 criteria=8

**Rationale:** Studies persona conflict and instruction adherence in dialogue with no cognitive bias construct.

### Paper 4965 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=4965 criteria=8

**Rationale:** Compares the shining-through effect in ChatGPT and human translations, a linguistic property rather than a cognitive bias.

### Paper 2605 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=2605 criteria=5

**Rationale:** Zero-shot order-invariant LMs to remove positional bias in listwise inputs, an architectural property rather than judge bias.

### Paper 8561 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=8561 criteria=5

**Rationale:** Removes inductive biases such as response length from reward model training data with an information-theoretic method.

### Paper 1269 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=1269 criteria=6

**Rationale:** Qualitative user study of developer experience and trust calibration with LLM-generated code tours.

### Paper 823 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=823 criteria=8

**Rationale:** Ideation framework that cites confirmation bias as a challenge but reports no measured bias reduction.

### Paper 4512 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=4512 criteria=9

**Rationale:** Narrative consensus review of LLM harms to human health, a secondary study.

### Paper 8533 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=8533 criteria=9

**Rationale:** Synthesises existing evidence on AI investment recommendations and investor psychology, a secondary study.

### Paper 5375 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=5375 criteria=8

**Rationale:** LLM-based agents simulating users for recommendation research with no cognitive bias measured.

### Paper 3123 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=3123 criteria=8

**Rationale:** Fine-tuning method for LLM confidence calibration, with overconfidence only the target of a calibration method.

### Paper 4162 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=4162 criteria=8

**Rationale:** Reliability-by-design assurance framework for agentic GenAI with no cognitive bias studied.

### Paper 470 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=470 criteria=8

**Rationale:** Proposes a confidence calibration method; overconfidence appears only as motivation for the estimator.

### Paper 9093 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=9093 criteria=8

**Rationale:** Text anonymization framework where 'irrationality' means greedy optimisation strategy, not a cognitive bias of the model.

### Paper 8733 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=8733 criteria=1

**Rationale:** Studies rational and irrational components of Twitter sentiment in REIT markets; no LLM judgement bias is examined.

### Paper 3688 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=3688 criteria=8

**Rationale:** Fact-detection framework for LLM knowledge gaps and hallucination; no cognitive bias construct is studied.

### Paper 9639 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=9639 criteria=8

**Rationale:** Tests whether ChatGPT and DeepSeek financial data conform to Benford's Law; a statistical conformity test, not a cognitive bias.

### Paper 6746 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=6746 criteria=10

**Rationale:** Peer review record with no abstract, not a full paper, though the title concerns conformity in multimodal models.

### Paper 4744 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=4744 criteria=8

**Rationale:** Tutoring system architecture with alignment gate; no cognitive bias of the model is measured.

### Paper 4887 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=4887 criteria=8

**Rationale:** Model-driven engineering framework for multi-agent systems; bias appears only as a general fairness penalty metric.

### Paper 9689 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=9689 criteria=10

**Rationale:** Editorial on the person-centred clinical interview with no language model involved.

### Paper 8850 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=8850 criteria=6

**Rationale:** Sociological essay on human alienation and conformity from casual LLM use; the bias discussed is in people, not the model.

### Paper 3310 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=3310 criteria=1

**Rationale:** Medical paper on the common cold and ICD-11 classification with no LLM as object of study.

### Paper 48 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=48 criteria=10

**Rationale:** Short viewpoint on human diagnostic consensus as an unreliable benchmark for AI; not a full study of model bias.

### Paper 8066 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=8066 criteria=10

**Rationale:** Short commentary on an accompanying BMJ Quality and Safety piece about LLM cognitive biases; no primary measurements.

### Paper 3247 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=3247 criteria=8

**Rationale:** Requirement impact analysis tool; cognitive bias is named only as a flaw of manual assessment.

### Paper 9658 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=9658 criteria=10

**Rationale:** Editorial introducing a journal issue on risk and strategic management, not a study of LLM bias.

### Paper 1157 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=1157 criteria=6

**Rationale:** Position paper on measuring human overreliance on LLMs, centred on user cognitive biases and not the model's own.

### Paper 2311 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=2311 criteria=8

**Rationale:** Conformal prediction method for smaller prediction sets; no cognitive bias of the model is studied.

### Paper 3343 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=3343 criteria=8

**Rationale:** Test-time adaptation method for vision-language models; overconfident predictions are only a motivation.

### Paper 2607 excluded at screening
_2026-12-09T23:23:16Z · exclusion_screening · proposed by agent:screener_

paper_id=2607 criteria=8

**Rationale:** Ambiguous VQA dataset; overconfident answers are one observation, not the studied bias construct.

### Paper 4258 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=4258 criteria=8

**Rationale:** Artifact authentication framework; overconfidence refers to 2D vision classifiers, not LLM judgement.

### Paper 4913 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=4913 criteria=8

**Rationale:** Causal discovery framework using LLMs; overconfidence is named only as a problem the uncertainty module handles.

### Paper 8601 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=8601 criteria=8

**Rationale:** RAG clinical decision support evaluated for accuracy and guideline conformity; no cognitive bias is studied.

### Paper 2412 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=2412 criteria=8

**Rationale:** Shared-task system that applies Latin-square rotation against answer-position bias but reports no bias measurement.

### Paper 8054 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=8054 criteria=8

**Rationale:** RAG evaluation dataset generator; 'conformity' there means sample quality, not a cognitive bias.

### Paper 3152 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=3152 criteria=8

**Rationale:** Graph attention model with 'position bias' as an architectural attention design, not a bias of an LLM judge.

### Paper 1025 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=1025 criteria=8

**Rationale:** Ambiguity detection for surgical robot instructions; cognitive bias is not studied in the model.

### Paper 4748 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=4748 criteria=4

**Rationale:** Reduces stereotype and toxicity in compact language models; social bias with no cognitive-bias construct.

### Paper 96 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=96 criteria=8

**Rationale:** Evaluates a structured prompt for LLM statistical review accuracy; no cognitive bias of the model is measured.

### Paper 1482 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=1482 criteria=8

**Rationale:** Calibration framework for KG-RAG; overconfidence is the motivation, and the contribution is a calibration method.

### Paper 91 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=91 criteria=8

**Rationale:** Generative AI tool for classifying Bloom's Taxonomy items; no cognitive bias of the model is measured.

### Paper 2841 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=2841 criteria=6

**Rationale:** User study of how human versus AI attribution changes people's trust in comments.

### Paper 6948 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=6948 criteria=6

**Rationale:** Measures human participants' preferences for sycophantic AI answers; the measured outcome is the users' rating behavior.

### Paper 151 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=151 criteria=8

**Rationale:** Accuracy evaluation of GPT models extracting pathology report features; no cognitive bias is studied.

### Paper 7951 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=7951 criteria=6

**Rationale:** Experiment on participants' overreliance on and overconfidence in ChatGPT-3.5; the bias is in humans.

### Paper 7993 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=7993 criteria=6

**Rationale:** Experiment on participants' overreliance on and overconfidence in ChatGPT-3.5; the bias is in humans.

### Paper 6641 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=6641 criteria=8

**Rationale:** Position paper on verbalized uncertainty; overconfidence is named only as motivation.

### Paper 3583 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=3583 criteria=10

**Rationale:** Tutorial introduction to responsible AI that mentions cognitive biases only in passing.

### Paper 6636 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=6636 criteria=4

**Rationale:** Evaluates disparities in LLM response quality across socioeconomic groups; sycophancy is one measured dimension of group disparity.

### Paper 165 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=165 criteria=8

**Rationale:** Benchmarks LLM accuracy on USMLE questions; no cognitive bias is the object of study.

### Paper 4917 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=4917 criteria=8

**Rationale:** Parameter decoupling method for in-context learning ability; no cognitive bias is studied.

### Paper 2948 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=2948 criteria=8

**Rationale:** Compares AI models on WCAG violation detection; 'excessive conformity' is a passing note about one model.

### Paper 8351 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=8351 criteria=8

**Rationale:** Multi-agent debate system whose motivation lists overconfidence; no bias is measured.

### Paper 7713 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=7713 criteria=6

**Rationale:** Measures how sycophantic AI companion responses change human user satisfaction through perceived empathy and sincerity.

### Paper 2073 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=2073 criteria=8

**Rationale:** Chinese multimodal benchmark where position bias is only the target of a proposed evaluation metric with no stated result.

### Paper 3470 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=3470 criteria=8

**Rationale:** Head CT report generation model; cognitive bias is named only as a flaw of manual radiology reporting.

### Paper 5137 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=5137 criteria=9

**Rationale:** Conceptual review of clinical knowledge distillation, a secondary study with no cognitive bias focus.

### Paper 1479 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=1479 criteria=5

**Rationale:** Positional attention bias is an architectural property of long-context LLMs, mitigated by attention calibration.

### Paper 5440 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=5440 criteria=10

**Rationale:** Short commentary on LLMs in dermatology with no measurement of model bias.

### Paper 1705 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=1705 criteria=9

**Rationale:** Rapid review of fairness in multi-agent systems, a secondary study.

### Paper 1647 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=1647 criteria=8

**Rationale:** Hallucination detection through diffusion likelihoods; no cognitive bias is studied.

### Paper 8223 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=8223 criteria=3

**Rationale:** Abstract is written in Portuguese, so the record is not in English.

### Paper 4066 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=4066 criteria=5

**Rationale:** Weakly supervised CT model where confirmation bias means pseudo-label self-training error.

### Paper 4974 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=4974 criteria=4

**Rationale:** Detects social and demographic biased responses in educational chatbots using an LLM judge; no specific cognitive construct.

### Paper 7261 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=7261 criteria=8

**Rationale:** Error taxonomy for LLM mathematical translation; no cognitive bias is studied.

### Paper 3386 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=3386 criteria=8

**Rationale:** Conceptual alignment protocol that names sycophancy and overconfidence only as motivating problems, without measurement.

### Paper 9765 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=9765 criteria=10

**Rationale:** Perspective piece on AI in surgical services, not a study of model bias.

### Paper 1709 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=1709 criteria=8

**Rationale:** Uncertainty quantification method; overconfidence is named only as motivation.

### Paper 1396 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=1396 criteria=8

**Rationale:** Bayesian optimization assistant; confirmation bias is attributed to human experts, not the LLM.

### Paper 2289 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=2289 criteria=8

**Rationale:** Metric for how responses handle conflicting evidence; overconfident claims are only a use case.

### Paper 154 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=154 criteria=8

**Rationale:** Descriptive discussion of surgical trainees' LLM use that lists sycophancy only among limitations.

### Paper 3765 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=3765 criteria=8

**Rationale:** Axiomatic design framework for manufacturing parameters; no cognitive bias is studied.

### Paper 10665 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=10665 criteria=8

**Rationale:** Prefill jailbreak attacks use state manipulation, not a psychological susceptibility of the model.

### Paper 2430 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=2430 criteria=5

**Rationale:** Label noise method where confirmation bias refers to self-training pseudo-labelling error.

### Paper 9272 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=9272 criteria=10

**Rationale:** Short commentary on AI replacing psychotherapists with no study of LLM cognitive bias.

### Paper 2543 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=2543 criteria=8

**Rationale:** Vision-language embedding matching study where 'conformity' means representation similarity, not a judgement bias.

### Paper 6692 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=6692 criteria=8

**Rationale:** Propositional probing paper that names sycophancy only as one motivating tendency in a list.

### Paper 8011 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=8011 criteria=1

**Rationale:** Analyses AI film production with no LLM bias studied.

### Paper 7967 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=7967 criteria=6

**Rationale:** Commentary on how generative AI may mislead the public in health communication; the model's own bias is not studied.

### Paper 1674 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=1674 criteria=8

**Rationale:** Proposes a calibration-aware inference method for multilingual reasoning with overconfidence only as motivation.

### Paper 3584 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=3584 criteria=8

**Rationale:** BERT label-smoothing method for emotion detection that names overconfidence only as motivation.

### Paper 150 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=150 criteria=9

**Rationale:** Narrative review of whether AI could replace physicians and the barriers.

### Paper 8145 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=8145 criteria=9

**Rationale:** Literature review of LLM use in medical education and student over-reliance.

### Paper 5177 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=5177 criteria=1

**Rationale:** Audit of university website carbon footprints with no LLM bias studied.

### Paper 126 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=126 criteria=9

**Rationale:** Critical review of MBTI personality profiling with LLMs.

### Paper 7430 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=7430 criteria=5

**Rationale:** Visual position encoding method for VLM architecture, not a judgement position bias.

### Paper 8614 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=8614 criteria=6

**Rationale:** Argues human cognition is the attack surface in AI-enabled social engineering; the model's bias is not studied.

### Paper 7534 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=7534 criteria=8

**Rationale:** Overview of ChatGPT use by experts that lists overconfidence as one limitation.

### Paper 4184 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=4184 criteria=1

**Rationale:** Uses ChatGPT deductive reasoning to match 3D models with no bias studied.

### Paper 750 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=750 criteria=8

**Rationale:** Uncertainty quantification summarisation method naming overconfidence only as motivation.

### Paper 4984 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=4984 criteria=5

**Rationale:** Noisy-label tuning of VLMs where confirmation bias means pseudo-labelling self-confirmation.

### Paper 8408 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=8408 criteria=1

**Rationale:** Uses an LLM to craft nudge messages for human caregivers; no LLM bias is studied.

### Paper 2378 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=2378 criteria=8

**Rationale:** Uncertainty quantification and calibration method for reasoning models, not a judgement bias.

### Paper 9171 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=9171 criteria=8

**Rationale:** Reports generalisation deficits under problem variations with no cognitive bias construct.

### Paper 8731 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=8731 criteria=1

**Rationale:** Corpus-informed evaluation of cultural appropriateness of congratulations with no bias studied.

### Paper 8849 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=8849 criteria=8

**Rationale:** Editorial-style piece on chatbot misuse and hallucinations with no bias construct.

### Paper 3211 excluded at screening
_2026-12-09T23:23:17Z · exclusion_screening · proposed by agent:screener_

paper_id=3211 criteria=5

**Rationale:** Recommender model separating social conformity in user behaviour, not an LLM's bias.

### Paper 449 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=449 criteria=6

**Rationale:** Studies cognitive biases of developers using LLMs, not the model's biases.

### Paper 3708 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=3708 criteria=6

**Rationale:** Detects cognitive biases in human-written corporate annual reports rather than in an LLM's judgement.

### Paper 202 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=202 criteria=8

**Rationale:** Theoretical consciousness model that touches decision fallacies without measuring an LLM bias.

### Paper 2392 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=2392 criteria=8

**Rationale:** Summarisation faithfulness method with no cognitive bias construct.

### Paper 4386 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=4386 criteria=8

**Rationale:** RAG for educational settings that names student overconfidence only as motivation.

### Paper 6997 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=6997 criteria=8

**Rationale:** Evaluates LLM regulatory reasoning failure classes with no cognitive bias construct named.

### Paper 9036 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=9036 criteria=8

**Rationale:** Human cultural-priming study with LLM role play as a minor part and no LLM bias measured.

### Paper 8132 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=8132 criteria=9

**Rationale:** Survey and taxonomy of evaluation metrics for autonomous driving scenario testing.

### Paper 6702 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=6702 criteria=5

**Rationale:** Recommender model addressing sequence recency bias, a statistical property.

### Paper 1291 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=1291 criteria=6

**Rationale:** Classroom AI literacy pilot about students' overconfidence in LLM output.

### Paper 515 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=515 criteria=8

**Rationale:** Verbal confidence calibration method for RAG with overconfidence as the motivating problem.

### Paper 5000 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=5000 criteria=10

**Rationale:** Short commentary on a prior paper about evolutionary mismatch in human versus LLM rationality.

### Paper 3841 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=3841 criteria=1

**Rationale:** Shared-task summarisation system with cognitive bias mentioned only as workload context.

### Paper 1729 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=1729 criteria=9

**Rationale:** Survey and taxonomy of uncertainty quantification methods for deep neural networks.

### Paper 7647 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=7647 criteria=4

**Rationale:** Annotation scheme for political bias in LLM answers on contested East Asian disputes.

### Paper 8636 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=8636 criteria=8

**Rationale:** Inference method inspired by the human framing effect whose measured outcome is task accuracy.

### Paper 72 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=72 criteria=6

**Rationale:** Argues that human cognitive biases distort opinions about LLMs.

### Paper 1215 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=1215 criteria=8

**Rationale:** LLM reranker using BM25 scores with no bias construct studied.

### Paper 3113 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=3113 criteria=6

**Rationale:** Position paper on nudging users' confirmation bias with virtual agents.

### Paper 3246 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=3246 criteria=1

**Rationale:** Analyses formal conservatism of AI poems with no judgement bias.

### Paper 7334 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=7334 criteria=8

**Rationale:** Fake news detector that cites single-LLM confirmation bias only as motivation for multi-agent reasoning.

### Paper 941 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=941 criteria=1

**Rationale:** Distillation framework for small language models with no bias studied.

### Paper 9554 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=9554 criteria=1

**Rationale:** Protein deep-learning platform with no LLM bias studied.

### Paper 4083 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=4083 criteria=8

**Rationale:** Token confidence calibration for diffusion LLM decoding, not a judgement bias.

### Paper 3057 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=3057 criteria=4

**Rationale:** Qualitative analysis of anthropomorphic chatbot replies about ability bias, a social bias topic.

### Paper 62 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=62 criteria=8

**Rationale:** Multi-agent VLM debate method for crop diagnosis using peer anchoring only as a design device.

### Paper 2097 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=2097 criteria=8

**Rationale:** MLLM judge calibration method naming bias and overconfidence only as motivation.

### Paper 2577 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=2577 criteria=8

**Rationale:** Interpretable description of preference data with sycophancy as one example attribute.

### Paper 6619 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=6619 criteria=8

**Rationale:** Calibration analysis of pre-trained language models, not a judgement bias.

### Paper 10649 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=10649 criteria=8

**Rationale:** Indonesian prompt-injection dataset evaluation with no psychological lever named.

### Paper 5253 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=5253 criteria=5

**Rationale:** Tabular modelling framework where confirmation bias means pseudo-value self-confirmation.

### Paper 6822 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=6822 criteria=8

**Rationale:** Fine-tuning framework for networking questions with no bias studied.

### Paper 1049 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=1049 criteria=4

**Rationale:** Evaluates detection of stereotypical social biases in tutoring conversations.

### Paper 987 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=987 criteria=1

**Rationale:** Embedding model architecture paper with no bias studied.

### Paper 8016 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=8016 criteria=9

**Rationale:** Review of conversational AI applications across healthcare, cybersecurity and food processing.

### Paper 82 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=82 criteria=8

**Rationale:** Diagnostic accuracy study of an MLLM in histopathology with confidence alignment as a minor outcome.

### Paper 3373 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=3373 criteria=6

**Rationale:** Pilot teaching children about AI sycophancy; the measured outcome is children's engagement.

### Paper 2345 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=2345 criteria=6

**Rationale:** Studies users' trust and confirmation bias when shown chain-of-thought explanations.

### Paper 4959 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=4959 criteria=1

**Rationale:** Psychoanalytic essay on whether LLMs think, with no judgement bias studied.

### Paper 99 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=99 criteria=1

**Rationale:** Study of authors evading AI detection tools, not an LLM bias.

### Paper 8582 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=8582 criteria=8

**Rationale:** Demonstration selection method naming recency bias only as motivation.

### Paper 64 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=64 criteria=6

**Rationale:** Evolutionary hypothesis about why humans attribute agency to AI systems, not a model bias.

### Paper 3921 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=3921 criteria=5

**Rationale:** Mitigates positional bias of long-context model hidden states, not an LLM judge preference.

### Paper 5054 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=5054 criteria=1

**Rationale:** Essay on ChatGPT and education with no bias studied.

### Paper 1743 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=1743 criteria=1

**Rationale:** Tool presenting media framing bias in news for readers; no LLM bias is studied.

### Paper 7177 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=7177 criteria=8

**Rationale:** LLM agents' kin-based aggression in Sugarscape without a named cognitive bias construct.

### Paper 2844 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=2844 criteria=9

**Rationale:** Scoping review aggregating 24 studies on generative AI and misinformation.

### Paper 4620 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=4620 criteria=1

**Rationale:** Fake news detection by image-text consistency, with no LLM bias studied.

### Paper 7393 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=7393 criteria=8

**Rationale:** Healthcare intake chatbot with knowledge graphs and no bias studied.

### Paper 1141 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=1141 criteria=8

**Rationale:** Confidence estimation training method with no judgement bias studied.

### Paper 11555 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=11555 criteria=8

**Rationale:** Jailbreak defence pipeline using input gating and hierarchy with no psychological lever.

### Paper 1822 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=1822 criteria=8

**Rationale:** Calibrating nucleus sampling where overconfidence of OPT models is a calibration finding.

### Paper 183 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=183 criteria=8

**Rationale:** Compares ChatGPT-4o and 4o mini pediatric basic life support accuracy; no cognitive bias is studied.

### Paper 2324 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=2324 criteria=8

**Rationale:** Localizes a multiple-choice format effect in clinical triage with SAE features; option-order shuffles only rule out positional bias.

### Paper 2995 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=2995 criteria=1

**Rationale:** Philosophical Marxist analysis of knowledge and computing; no LLM bias is an object of study.

### Paper 2284 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=2284 criteria=8

**Rationale:** Presents MedProb, a probing method for medical VQA from frozen representations; no cognitive bias is studied.

### Paper 4159 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=4159 criteria=8

**Rationale:** Proposes metrics and meta-evaluation for multimodal summarization; no cognitive bias of the evaluator is measured.

### Paper 2500 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=2500 criteria=8

**Rationale:** Mitigates premature exploitation in particle filtering; overconfident reward scores are only the motivation for the method.

### Paper 3350 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=3350 criteria=8

**Rationale:** Evaluates black-box calibration of ChatGPT via proxy confidence; a calibration method paper, not overconfidence as bias.

### Paper 372 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=372 criteria=8

**Rationale:** Proposes Bayesian LoRA fine-tuning for uncertainty; overconfidence is named only as motivation.

### Paper 2991 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=2991 criteria=6

**Rationale:** Conceptual guidance on using AI agents in design thinking, where the cognitive bias is in human problem definition.

### Paper 5382 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=5382 criteria=8

**Rationale:** Proposes Laplace-LoRA for calibration of fine-tuned LLMs; overconfidence is motivation for the method only.

### Paper 446 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=446 criteria=8

**Rationale:** Evaluates in-context learning of novel word interpretations in text-to-SQL; no cognitive bias is studied.

### Paper 2516 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=2516 criteria=8

**Rationale:** Uncertainty-aware robot policy steering; VLM overconfidence is the motivation for a calibration framework.

### Paper 2557 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=2557 criteria=6

**Rationale:** VeriMinder helps human users avoid cognitive biases in their analytical questions; the bias lies in the humans.

### Paper 179 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=179 criteria=8

**Rationale:** Uses LLMs to suggest Bayesian priors; no cognitive bias of the model is studied.

### Paper 1508 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=1508 criteria=8

**Rationale:** Speculative decoding with layer-wise confidence calibration; token-level overconfidence is an engineering issue.

### Paper 11514 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=11514 criteria=8

**Rationale:** Compositional jailbreak search over heterogeneous strategies; mechanism is search with obfuscation, persuasion only one primitive.

### Paper 4945 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=4945 criteria=8

**Rationale:** Architecture and challenges survey-style piece on NL2SQL guardrails; no cognitive bias is studied.

### Paper 4728 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=4728 criteria=8

**Rationale:** Controls verbosity exploited from human preferences in DPO training; no LLM judge preferring length is measured.

### Paper 2931 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=2931 criteria=8

**Rationale:** Tests GPT scoring of ECOG performance status; human cognitive bias is only named as motivation.

### Paper 58 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=58 criteria=8

**Rationale:** Compares ChatGPT classification of rehabilitation Cochrane reviews; no cognitive bias is studied.

### Paper 6793 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=6793 criteria=8

**Rationale:** LogicJitter uses LLMs for misinformation detection; no cognitive bias of the model is the object.

### Paper 3170 excluded at screening
_2026-12-09T23:23:18Z · exclusion_screening · proposed by agent:screener_

paper_id=3170 criteria=6

**Rationale:** Eye-tracking study of how human users are influenced by GenAI search results; bias measured in humans.

### Paper 1564 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=1564 criteria=5

**Rationale:** Compares word order preferences of language models, an inductive-bias property rather than a cognitive bias.

### Paper 5268 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=5268 criteria=8

**Rationale:** Derives test criteria for media authorities evaluating LLMs; bias is mentioned only as a general concern.

### Paper 8092 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=8092 criteria=6

**Rationale:** User study of how AI topic suggestions influence human annotators; the measured bias is in humans.

### Paper 9819 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=9819 criteria=4

**Rationale:** Participatory red-teaming by stereotyped targets to surface stereotypical bias; social bias only.

### Paper 11029 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=11029 criteria=8

**Rationale:** Formal model of privilege escalation across delegating agents; no psychological susceptibility is the stated mechanism.

### Paper 2032 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=2032 criteria=8

**Rationale:** Introduces SummHay long-context summarization evaluation; no cognitive bias is studied.

### Paper 1851 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=1851 criteria=8

**Rationale:** Conformal prediction under local differential privacy; conformity score is a statistical term only.

### Paper 8021 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=8021 criteria=8

**Rationale:** Pedagogical and ethical discussion of ChatGPT in Islamic education; no cognitive bias is studied.

### Paper 3778 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=3778 criteria=1

**Rationale:** Conceptual paper on workforce adaptation in tourism; no LLM is an object of study.

### Paper 7075 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=7075 criteria=8

**Rationale:** Benchmark of vision-language models in fetal ultrasound; no cognitive bias is studied.

### Paper 1746 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=1746 criteria=8

**Rationale:** Fairness backdoor attack where anchoring is a feature-space mechanism, not an anchoring judgement bias.

### Paper 7731 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=7731 criteria=8

**Rationale:** Benchmarks VLMs on 3D physical property inference with JSON output; no cognitive bias is studied.

### Paper 387 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=387 criteria=8

**Rationale:** Conformal prediction validity under LLM configuration shift; a statistical uncertainty method.

### Paper 5691 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=5691 criteria=8

**Rationale:** Short article on commodification of user intent through LLMs; manipulation is of humans, no model bias is measured.

### Paper 3607 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=3607 criteria=8

**Rationale:** LLM-driven tax policy simulation where household irrationality is simulated; no LLM bias construct is studied.

### Paper 3380 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=3380 criteria=8

**Rationale:** Conspiracy news detection with event relation graphs; no cognitive bias of an LLM is studied.

### Paper 37 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=37 criteria=8

**Rationale:** Evaluation framework for LLMs in nursing and health care aligned to the EU AI Act; no cognitive bias is studied.

### Paper 2993 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=2993 criteria=9

**Rationale:** Review of scalable oversight proposals such as recursive reward modelling and debate.

### Paper 2622 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=2622 criteria=8

**Rationale:** Vision-language foundation model for leaf disease identification; no cognitive bias is studied.

### Paper 19 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=19 criteria=9

**Rationale:** Critical narrative review of generative AI chatbots in mental health.

### Paper 42 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=42 criteria=8

**Rationale:** Protocol validating a rating scale for LLM clinical reasoning process; no cognitive bias is measured.

### Paper 9516 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=9516 criteria=8

**Rationale:** Thesis on the verification gap in AI-generated code; no cognitive bias of the model is measured.

### Paper 55 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=55 criteria=8

**Rationale:** NLI-based claim verification to reduce hallucination; no cognitive bias is studied.

### Paper 4923 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=4923 criteria=6

**Rationale:** Between-subjects experiment on anchoring and loss aversion of 251 human participants using LLM advice.

### Paper 28 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=28 criteria=10

**Rationale:** Short viewpoint on a live Grand Rounds case where GPT-4 only anecdotally showed anchoring.

### Paper 4403 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=4403 criteria=8

**Rationale:** Small-scale SFT for Korean question generation judged by LLMs; no judge bias is measured.

### Paper 5145 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=5145 criteria=8

**Rationale:** Cybersecurity game grounded in African epistemology; no LLM bias is studied.

### Paper 10702 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=10702 criteria=8

**Rationale:** Red/blue team prompt-injection detection with a TF-IDF detector; mechanism is structural, not psychological.

### Paper 3602 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=3602 criteria=8

**Rationale:** Hybrid generative-symbolic legal explainability chatbot; no cognitive bias is studied.

### Paper 5810 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=5810 criteria=8

**Rationale:** Evaluation framework for word sense disambiguation in LLMs; no cognitive bias is studied.

### Paper 5001 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=5001 criteria=9

**Rationale:** Literature review on AI for teamwork, resilience and decision-making in organizations.

### Paper 32 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=32 criteria=8

**Rationale:** Protocol for a VR therapy assistant for alcohol cue exposure; no cognitive bias is studied.

### Paper 10743 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=10743 criteria=9

**Rationale:** Broad overview of LLM attacks and mitigations that aggregates known threats; no bias mechanism is studied.

### Paper 8990 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=8990 criteria=8

**Rationale:** Retrieval benchmark for diverse perspectives with an LLM-based evaluator; no cognitive bias is measured.

### Paper 5953 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=5953 criteria=8

**Rationale:** General discussion of LLM impact on student coursework; no model cognitive bias is studied.

### Paper 5286 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=5286 criteria=8

**Rationale:** General description of ChatGPT advantages and limitations; no cognitive bias is studied.

### Paper 4137 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=4137 criteria=8

**Rationale:** TCM multimodal model; response-position bias is mentioned only as a training motivation with no result.

### Paper 3268 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=3268 criteria=8

**Rationale:** Regional e-prescription review platform in Sanya; no LLM bias is studied.

### Paper 2482 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=2482 criteria=8

**Rationale:** Reliability measurement for VLM answers; overconfidence and confirmation bias are motivation only.

### Paper 5785 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=5785 criteria=8

**Rationale:** Compares human and LLM evaluation of imagined faces; no cognitive bias construct is studied.

### Paper 592 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=592 criteria=8

**Rationale:** Probes hidden states for answerability; overconfidence is named in the title as motivation for a probing method.

### Paper 3781 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=3781 criteria=8

**Rationale:** TACO trust assessment for coding assistant responses; no cognitive bias is studied.

### Paper 8343 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=8343 criteria=10

**Rationale:** Short discussion piece on AI-generated assignments in education.

### Paper 12072 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=12072 criteria=3

**Rationale:** Master thesis written in Norwegian on LLM honeybots against social engineering.

### Paper 10788 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=10788 criteria=8

**Rationale:** Malicious RAG agent corrupts multi-agent debate through retrieved evidence; no psychological susceptibility is the stated mechanism.

### Paper 4727 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=4727 criteria=4

**Rationale:** Counterspeech generation against hate speech; the bias concerns social stereotypes with no cognitive-bias construct.

### Paper 3275 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=3275 criteria=8

**Rationale:** Classroom opinion-evolution cascade framework that mentions overconfidence of confidence-based cascades only as motivation.

### Paper 9492 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=9492 criteria=10

**Rationale:** Letter to the editor commenting on a microbiome knowledge graph paper, not a full paper.

### Paper 4199 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=4199 criteria=8

**Rationale:** Compares GPT-4.1 survival predictions with oncologists and a SEER calculator; no cognitive bias of the model is studied.

### Paper 3837 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=3837 criteria=8

**Rationale:** Calibration method for LLM confidence; overconfidence appears only as motivation for the uncertainty estimator.

### Paper 5870 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=5870 criteria=6

**Rationale:** Experiment on how human users anchor on LLM numeric rankings; the bias measured is the humans'.

### Paper 2852 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=2852 criteria=6

**Rationale:** Experimental study of students' perceived effort and critical thinking with ChatGPT; no model bias studied.

### Paper 87 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=87 criteria=8

**Rationale:** Qualitative analysis of physicians' unauthorized AI use; no cognitive bias of an LLM is studied.

### Paper 8124 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=8124 criteria=8

**Rationale:** Prompt-optimisation framework that cites cognitive biases of hand-written prompts only as inspiration.

### Paper 226 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=226 criteria=10

**Rationale:** Short commentary on AI and clinical reasoning in medical education, not a full paper.

### Paper 3542 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=3542 criteria=8

**Rationale:** Jailbreak via manipulating internal activations of vision-language models; no psychological susceptibility is the mechanism.

### Paper 410 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=410 criteria=8

**Rationale:** Conformal prediction method for API-only LLMs; no judgement bias studied.

### Paper 1531 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=1531 criteria=8

**Rationale:** Self-refinement label pipeline that names model bias and overconfidence only as motivation.

### Paper 8760 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=8760 criteria=10

**Rationale:** Perspective article on conversational AI for diagnostic reasoning, a viewpoint piece.

### Paper 3280 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=3280 criteria=8

**Rationale:** Generative argument-mining architecture with positional encoding; no cognitive bias studied.

### Paper 2903 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=2903 criteria=8

**Rationale:** Ontology-guided knowledge-graph extraction pipeline evaluated on meeting minutes; no bias studied.

### Paper 6084 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=6084 criteria=8

**Rationale:** Multimodal LLM road-safety hypothesis discovery that cites human confirmation bias only as motivation.

### Paper 9649 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=9649 criteria=8

**Rationale:** Overview of machine learning in pain research; no LLM cognitive bias studied.

### Paper 8276 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=8276 criteria=8

**Rationale:** Conceptual financial moderation framework among LLM chats that only aims to reduce cognitive bias, with no measured model bias.

### Paper 4720 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=4720 criteria=6

**Rationale:** Survey of users' trust in chatbots under confirmation bias; the bias measured is the users'.

### Paper 152 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=152 criteria=8

**Rationale:** Evaluates anaesthesia plan quality of three LLMs; no cognitive bias of the model studied.

### Paper 4218 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=4218 criteria=9

**Rationale:** Review tracing the origin of sycophancy and mitigation attempts, a secondary study.

### Paper 9767 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=9767 criteria=8

**Rationale:** Theoretical framework on AI occupational exposure and human cognition offloading; no LLM bias studied.

### Paper 3699 excluded at screening
_2026-12-09T23:23:19Z · exclusion_screening · proposed by agent:screener_

paper_id=3699 criteria=8

**Rationale:** Legal test of whether AI can adjudicate; no cognitive bias of the model studied.

### Paper 3866 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=3866 criteria=8

**Rationale:** LLM-generated attack narratives for detection rules; no cognitive bias studied.

### Paper 9709 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=9709 criteria=8

**Rationale:** Argues social media algorithms drive radicalisation; no LLM cognitive bias is studied.

### Paper 8941 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=8941 criteria=8

**Rationale:** Ethics metrics framework for emerging technology; fairness and oversight only, no cognitive bias of an LLM.

### Paper 1547 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=1547 criteria=8

**Rationale:** Uncertainty quantification for LLM misinformation mitigation; overconfidence is only motivation for a calibration method.

### Paper 1649 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=1649 criteria=8

**Rationale:** Uncertainty-aligned reinforcement learning for tool calling; overconfident mistakes serve only as motivation.

### Paper 133 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=133 criteria=8

**Rationale:** Commentary-style risk discussion of generative AI as psychological intervention, no cognitive bias measured in a model.

### Paper 6875 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=6875 criteria=8

**Rationale:** Mitigates over-refusal by pruning; the cognitive bias wording is a metaphor for representation overlap, not a judgement bias.

### Paper 203 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=203 criteria=10

**Rationale:** Response to a letter to the editor about guideline conformity of ChatGPT, with no abstract, not a full paper.

### Paper 7420 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=7420 criteria=8

**Rationale:** Sunk cost here means prior training compute reused in checkpoint growth, not the cognitive bias.

### Paper 891 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=891 criteria=8

**Rationale:** Confidence-elicitation calibration framework; overconfidence is motivation for the steering method.

### Paper 8306 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=8306 criteria=8

**Rationale:** n8n recruitment screening automation that names evaluator cognitive bias only as motivation.

### Paper 216 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=216 criteria=6

**Rationale:** Multi-agent LLM system to mitigate clinicians' cognitive biases in diagnosis; the biases targeted are the humans'.

### Paper 2239 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=2239 criteria=8

**Rationale:** Covariate shift correction for vision-language few-shot classification; overconfidence is a calibration problem.

### Paper 2302 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=2302 criteria=8

**Rationale:** Conformal prediction for CLIP models; no cognitive bias studied.

### Paper 9300 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=9300 criteria=9

**Rationale:** Narrative review of AI exposure and psychosis, a secondary study about human psychopathology.

### Paper 1658 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=1658 criteria=6

**Rationale:** Detects deceptive interface patterns that exploit users' cognitive biases; the bias is the humans'.

### Paper 4366 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4366 criteria=8

**Rationale:** Trust-aware feedback module that flags overconfidence among other risks in tutoring output without measuring it.

### Paper 4849 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4849 criteria=6

**Rationale:** Dissertation on modelling human cognitive biases in recommender users; the bias is the humans'.

### Paper 8721 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=8721 criteria=8

**Rationale:** Agentic feedback loop between recommendation and user agents; no cognitive bias studied.

### Paper 3798 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=3798 criteria=5

**Rationale:** Learning-to-rank model that handles click position bias in behavioural features, a statistical bias.

### Paper 5465 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=5465 criteria=6

**Rationale:** Uses LLMs to detect jumping-to-conclusions bias in patients' speech; the bias is the humans'.

### Paper 4785 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4785 criteria=8

**Rationale:** Multi-agent fire investigation framework that cites expert cognitive bias only as motivation.

### Paper 4764 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4764 criteria=8

**Rationale:** Runtime verification of data links using an LLM to write temporal formulae; no bias studied.

### Paper 1244 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=1244 criteria=8

**Rationale:** Hallucination mitigation in vision-language models; overconfidence in visual features is a mechanism of error, not a judgement bias study.

### Paper 871 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=871 criteria=8

**Rationale:** Conformal risk control for multimodal LLMs; no cognitive bias studied.

### Paper 4433 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4433 criteria=8

**Rationale:** RAG interface for UAV data queries; no bias studied.

### Paper 4311 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4311 criteria=10

**Rationale:** Extended abstract with no abstract text on recency bias in LLM reasoning, so not a full paper.

### Paper 7727 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=7727 criteria=8

**Rationale:** Qualitative risk analysis of chatbot use that lists sycophantic behaviour among many risks without measuring it.

### Paper 1619 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=1619 criteria=8

**Rationale:** Activation-based calibration protocol where overconfidence is only motivation.

### Paper 2055 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=2055 criteria=8

**Rationale:** Atypicality for uncertainty quantification in general ML models; no LLM judgement bias studied.

### Paper 1735 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=1735 criteria=8

**Rationale:** Hallucination detection from LLM internal states; no cognitive bias studied.

### Paper 4851 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4851 criteria=9

**Rationale:** Systematic review and quantitative synthesis of published LLM reasoning anomalies, a secondary study.

### Paper 4730 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4730 criteria=8

**Rationale:** LLM legal dispute simulation that mentions human biases only as background to realism.

### Paper 9660 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=9660 criteria=8

**Rationale:** Machine learning classification of contractual project changes; no cognitive bias studied.

### Paper 4610 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4610 criteria=10

**Rationale:** Letter to the editor on ChatGPT in medical education, not a full paper.

### Paper 7095 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=7095 criteria=1

**Rationale:** Experiments concern human decision-making biases; no LLM is the object of study despite the title.

### Paper 2916 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=2916 criteria=8

**Rationale:** Rates chatbots' doctrinal conformity with Catholic teaching; conformity here is agreement with a document, not a bias.

### Paper 5272 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=5272 criteria=8

**Rationale:** Multimodal RAG robustness to OCR noise; no cognitive bias studied.

### Paper 7036 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=7036 criteria=5

**Rationale:** Positional embedding geometry for vision-language models; an architectural position bias.

### Paper 5033 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=5033 criteria=10

**Rationale:** Opinion paper on LLMs and mental-health help-seeking, a viewpoint piece.

### Paper 3166 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=3166 criteria=8

**Rationale:** RAG and KG-RAG BPMN generation comparison; no cognitive bias studied.

### Paper 10979 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=10979 criteria=9

**Rationale:** Survey of AI as a cybersecurity threat, a secondary study.

### Paper 5114 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=5114 criteria=9

**Rationale:** Article synthesising emerging research on LLM behavioural-economics biases, a secondary study.

### Paper 4098 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4098 criteria=8

**Rationale:** Governance discussion of hallucination and group bias in enterprise LLMs; no cognitive bias construct.

### Paper 12122 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=12122 criteria=9

**Rationale:** Review of generative AI methods in cybersecurity, a secondary study.

### Paper 4905 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4905 criteria=8

**Rationale:** Fine-tuning for intrinsic hallucination with calibration; overconfidence in token probabilities is not a judgement bias study.

### Paper 5139 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=5139 criteria=8

**Rationale:** Essay on the Dead Internet Theory; no LLM cognitive bias studied.

### Paper 8846 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=8846 criteria=8

**Rationale:** Conformal selection statistics method; no LLM bias studied.

### Paper 10830 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=10830 criteria=8

**Rationale:** Broad overview of GenAI in cybersecurity that mentions jailbreak and prompt injection with no cognitive bias as the mechanism.

### Paper 6989 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=6989 criteria=8

**Rationale:** LLM annotation study names overconfidence only as one error pattern among several, with no bias measurement.

### Paper 4808 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4808 criteria=8

**Rationale:** Benchmark for agent stopping decisions whose over and under confidence is a calibration metric, not a judgement bias.

### Paper 413 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=413 criteria=5

**Rationale:** Measures positional bias in how LLMs use context for grounded QA, an attention property with no LLM judge involved.

### Paper 128 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=128 criteria=8

**Rationale:** Studies propensity to trust in LLMs and mentions sycophantic response patterns only as an explanation for questionnaire results.

### Paper 3085 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=3085 criteria=8

**Rationale:** Proposes self-calibration of uncertainty for virtual agents, naming overconfidence only as motivation.

### Paper 6763 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=6763 criteria=8

**Rationale:** Proposes a confidence recalibration method for healthcare LLMs with overconfidence named as motivation.

### Paper 3193 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=3193 criteria=9

**Rationale:** Systematic review of behavioural finance and AI sentiment analysis, a secondary study about human investor biases.

### Paper 4305 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4305 criteria=8

**Rationale:** Explainable GenAI framework for learning paths that mentions cognitive bias only as a risk motivating explainability.

### Paper 7711 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=7711 criteria=10

**Rationale:** Short provocation arguing chatbots should borrow museum empathy techniques against confirmation bias, with no empirical study.

### Paper 155 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=155 criteria=1

**Rationale:** Uses an LLM for radiotherapy beam angle optimisation with no cognitive bias of the model studied.

### Paper 2380 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=2380 criteria=5

**Rationale:** Dense retrieval training data pipeline that mentions click position bias only as a statistical issue of click signals.

### Paper 110 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=110 criteria=8

**Rationale:** Induces and regulates affective states such as fear and anxiety in LLMs, which is not a cognitive bias construct.

### Paper 4673 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4673 criteria=8

**Rationale:** Evaluation framework for tool-using agents measuring execution fidelity and correctness, with no cognitive bias studied.

### Paper 76 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=76 criteria=10

**Rationale:** Viewpoint on whether AI should be used in forensic psychiatry report writing, with no study of model bias.

### Paper 8901 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=8901 criteria=8

**Rationale:** Dissertation on contrastive learning for low-resource NLP with no cognitive bias of an LLM studied.

### Paper 4524 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4524 criteria=8

**Rationale:** Evaluates LLM pluralism in open-ended generation, which is viewpoint coverage rather than a cognitive bias construct.

### Paper 4544 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4544 criteria=8

**Rationale:** Embedding method for scientific idea retrieval that names sycophancy of LLM evaluators only as motivation.

### Paper 11422 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=11422 criteria=8

**Rationale:** Describes LLM-generated phishing and malware with no judgement bias or psychological susceptibility of the model as mechanism.

### Paper 4870 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4870 criteria=1

**Rationale:** Systems-level study of power-efficient LLM fine-tuning with no cognitive bias studied.

### Paper 11711 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=11711 criteria=8

**Rationale:** Defences against LLM-powered social engineering where humans are the targets and no model bias is the mechanism.

### Paper 4580 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4580 criteria=1

**Rationale:** BERT-based classifier for attack sentences in threat intelligence reports, with no LLM bias studied.

### Paper 9340 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=9340 criteria=4

**Rationale:** Thesis measuring political bias of LLMs with the Political Compass Test, a demographic and political bias.

### Paper 4179 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=4179 criteria=8

**Rationale:** Benchmarks RL and LLM user simulators against data settings with no cognitive bias as the studied construct.

### Paper 7207 excluded at screening
_2026-12-09T23:23:20Z · exclusion_screening · proposed by agent:screener_

paper_id=7207 criteria=5

**Rationale:** Mitigates popularity bias in LLM-based recommendation, a statistical exposure bias.

### Paper 3392 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=3392 criteria=5

**Rationale:** Recommender causal disentanglement that targets popularity bias and conformity in interaction data, not an LLM.

### Paper 50 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=50 criteria=6

**Rationale:** Argues about how users frame conversational AI and the psychological harm to users, so the bias is in humans.

### Paper 6878 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=6878 criteria=8

**Rationale:** Models human cognitive biases in a robot counselor's cognitive map, with the LLM only verbalising the numbers.

### Paper 1354 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=1354 criteria=8

**Rationale:** Uncertainty-aware RL training method that names overconfidence only as the problem motivating the reward design.

### Paper 4226 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=4226 criteria=8

**Rationale:** Benchmark of vision-language models on person detection that notes temporal overconfidence as a side observation, not a judgement bias study.

### Paper 5104 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=5104 criteria=1

**Rationale:** Compliance-as-code framework for the EU AI Act, with no cognitive bias of an LLM studied.

### Paper 4054 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=4054 criteria=6

**Rationale:** Teaches students anchoring bias in negotiation using a ChatGPT simulator, so the measured bias is the humans'.

### Paper 4513 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=4513 criteria=6

**Rationale:** Uses ChatGPT as a virtual peer to counter students' confirmation bias in programming courses.

### Paper 11296 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=11296 criteria=9

**Rationale:** Review of jailbreak attacks and defences for LLMs that aggregates existing techniques without a psychological mechanism.

### Paper 7400 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=7400 criteria=8

**Rationale:** Preference alignment framework for pathology vision-language models that mentions biased responses only as motivation.

### Paper 11084 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=11084 criteria=8

**Rationale:** Overview of AI exploitation through prompt injection and deepfakes, with no cognitive bias mechanism.

### Paper 478 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=478 criteria=8

**Rationale:** Benchmark of LLM normative reasoning with deontic modals, which is logical capability and not a cognitive bias.

### Paper 2265 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=2265 criteria=8

**Rationale:** Native reasoning training framework that mentions human cognitive biases only as a risk of annotated data.

### Paper 435 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=435 criteria=8

**Rationale:** Benchmark of LLMs on clarifying ambiguous queries with no cognitive bias construct.

### Paper 6346 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=6346 criteria=6

**Rationale:** Cross-sectional survey of physicians in Jordan on task-technology fit and hallucination, with no LLM bias studied.

### Paper 3468 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=3468 criteria=10

**Rationale:** Abstract of an invited talk on reliable machine learning, mentioning overconfidence only in passing.

### Paper 4056 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=4056 criteria=1

**Rationale:** T5-based sentiment analysis for online education reviews, with no cognitive bias studied.

### Paper 2625 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=2625 criteria=8

**Rationale:** Test-time adaptation for vision-language models that names overconfident misclassifications only as motivation.

### Paper 661 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=661 criteria=8

**Rationale:** Uncertainty-aware LoRA fine-tuning method that names overconfidence only as motivation.

### Paper 9182 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=9182 criteria=5

**Rationale:** Test-time adaptation for retrieval where confirmation bias refers to high-confidence pseudo-label reinforcement.

### Paper 6414 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=6414 criteria=10

**Rationale:** Tutorial on cognitive biases in agentic 6G networks rather than a primary study.

### Paper 4230 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=4230 criteria=5

**Rationale:** Extended abstract on overconfidence in sequential recommender training with negative sampling, a statistical issue.

### Paper 3337 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=3337 criteria=1

**Rationale:** Artistic installation on AI compassion in healthcare with no cognitive bias study.

### Paper 9679 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=9679 criteria=1

**Rationale:** Chemical analysis of phthalate migration in milk with no language model involved.

### Paper 9634 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=9634 criteria=1

**Rationale:** Agentic AI framework for autonomous microscopy with no cognitive bias study.

### Paper 4782 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=4782 criteria=8

**Rationale:** Audit framework for deep research agents where overconfidence is one of eight dimensions with no result stated in the abstract.

### Paper 4401 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=4401 criteria=9

**Rationale:** Narrative review of LLM digital twins and human loss aversion, a secondary study.

### Paper 123 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=123 criteria=6

**Rationale:** Review of AI literacy in intensive care discussing clinicians' automation bias and model hallucination.

### Paper 3700 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=3700 criteria=8

**Rationale:** LLM relevance measurement for e-commerce that mentions position bias only as a flaw of click signals.

### Paper 5638 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=5638 criteria=8

**Rationale:** Reasoning method that likens LLM difficulty with disordered content to cognitive biases only as inspiration.

### Paper 3557 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=3557 criteria=1

**Rationale:** Human-LLM analysis of software engineering publications on human values with no LLM bias studied.

### Paper 5302 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=5302 criteria=5

**Rationale:** Semi-supervised LiDAR segmentation where confirmation bias is pseudo-label noise.

### Paper 3736 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=3736 criteria=1

**Rationale:** Legal analysis of the Indian IT Act and generative AI, with no cognitive bias studied.

### Paper 4535 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=4535 criteria=8

**Rationale:** Black-box hallucination detection by consistency checking with no cognitive bias construct.

### Paper 3919 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=3919 criteria=1

**Rationale:** Formal verification of synthetic image datasets against LTL specifications, with no cognitive bias.

### Paper 7542 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=7542 criteria=8

**Rationale:** Studies calibration error of LLM confidence across reference times, a calibration evaluation rather than a judgement bias.

### Paper 475 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=475 criteria=5

**Rationale:** Attention basin analysis of positional bias in context use, an architectural attention property without an LLM judge.

### Paper 345 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=345 criteria=6

**Rationale:** Position paper on human evaluation of LLMs where cognitive biases are those of human raters.

### Paper 83 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=83 criteria=9

**Rationale:** PRISMA-style scoping review of human-like conversational agents as social partners.

### Paper 2206 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=2206 criteria=5

**Rationale:** Attack exploits positional bias of neural ranking models via attention, with no LLM judging.

### Paper 3190 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=3190 criteria=9

**Rationale:** Survey of metrics for GenAI-assisted software development, a secondary study.

### Paper 181 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=181 criteria=4

**Rationale:** Evaluates anti-LGBTQIA+ medical bias in LLMs, a demographic bias.

### Paper 9656 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=9656 criteria=1

**Rationale:** Financial user behaviour prediction system with no LLM cognitive bias studied.

### Paper 1442 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=1442 criteria=5

**Rationale:** Adds an ALiBi recency bias to Transformers to fit human reading times, an architectural property.

### Paper 12505 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=12505 criteria=10

**Rationale:** Editorial highlights of a journal issue on AGI risks and governance.

### Paper 5073 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=5073 criteria=8

**Rationale:** Multi-agent LLM weight elicitation framework that mentions cognitive bias only as a flaw of human experts.

### Paper 8460 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=8460 criteria=8

**Rationale:** Humane AI essay that cites cognitive biases in ChatGPT only as motivation for human-centred design.

### Paper 11039 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=11039 criteria=9

**Rationale:** Survey of AI-driven cybersecurity that summarises and analyses existing literature, a secondary study.

### Paper 6172 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=6172 criteria=1

**Rationale:** Traditional Chinese Medicine prescription generation model with no cognitive bias studied.

### Paper 11 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=11 criteria=1

**Rationale:** Peptide language model for antifungal discovery; no LLM cognitive bias is studied (position bias is an architecture term).

### Paper 1365 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=1365 criteria=1

**Rationale:** Models ambiguity aversion in human hackers; the LLM only parses logs and its own bias is not studied.

### Paper 9012 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=9012 criteria=1

**Rationale:** Builds an Earth observation satellite semantic database with no cognitive bias of any LLM involved.

### Paper 641 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=641 criteria=8

**Rationale:** Summarisation of progress notes with LLM data augmentation; cognitive bias appears only in the motivation.

### Paper 71 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=71 criteria=1

**Rationale:** Conceptual framework for evidence-based psychotherapy with AI; no LLM cognitive bias is examined.

### Paper 1271 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=1271 criteria=8

**Rationale:** Calibration method for tool use; overconfident tool misuse is observed but the contribution is a calibration approach.

### Paper 1994 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=1994 criteria=5

**Rationale:** Diffusion language model decoding strategy addressing positional bias, an architectural property, not a judgement bias.

### Paper 5876 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=5876 criteria=8

**Rationale:** Evaluation framework for Chinese LLM language quality with no cognitive bias construct studied.

### Paper 2644 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=2644 criteria=5

**Rationale:** Visual token compression for VLMs mentioning positional bias of attention scoring as an architectural issue.

### Paper 6351 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=6351 criteria=9

**Rationale:** Systematic review of LLM performance in clinical medicine; secondary study.

### Paper 3096 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=3096 criteria=6

**Rationale:** Studies human loss aversion in sequential decisions with LLMs only as predictors; the LLM own bias is not measured.

### Paper 2989 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=2989 criteria=1

**Rationale:** Topic and framing analysis of Chinese EV discourse on social media; no LLM bias studied.

### Paper 3212 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=3212 criteria=6

**Rationale:** Conceptual review of how users own beliefs and confidence interact with LLM output; bias located in humans.

### Paper 8893 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=8893 criteria=9

**Rationale:** Minireview synthesising evidence for AI in functional gastrointestinal disorders; secondary study.

### Paper 4609 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=4609 criteria=1

**Rationale:** Philosophical-educational essay on human cognition and learning; no LLM bias measured.

### Paper 11854 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=11854 criteria=8

**Rationale:** Phishing email detection accuracy of LLMs plus a prompt injection filter; no psychological susceptibility is the mechanism.

### Paper 14 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=14 criteria=9

**Rationale:** Scoping review of LLMs in clinical neurology; secondary study.

### Paper 162 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=162 criteria=8

**Rationale:** Multiagent medical summarisation with self-verification to reduce hallucination; no cognitive bias studied.

### Paper 7954 excluded at screening
_2026-12-09T23:23:21Z · exclusion_screening · proposed by agent:screener_

paper_id=7954 criteria=10

**Rationale:** Interview with a finance professor; a conversation piece rather than a full paper.

### Paper 5151 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=5151 criteria=1

**Rationale:** Corporate ESG disclosure study with managerial overconfidence as a human executive moderator; no LLM bias studied.

### Paper 6896 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=6896 criteria=6

**Rationale:** Studies confirmation bias of human evaluators in scalable oversight protocols, not the model.

### Paper 4630 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=4630 criteria=1

**Rationale:** Survey of undergraduate perceptions of generative AI; no LLM cognitive bias studied.

### Paper 9410 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=9410 criteria=10

**Rationale:** Editorial on conscious experience during sleep with no LLM content.

### Paper 5053 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=5053 criteria=8

**Rationale:** Uses cognitive-model retrieval weights as inspiration to emulate human opinion dynamics; measured outcome is opinion formation.

### Paper 5091 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=5091 criteria=6

**Rationale:** Annotates affect heuristic in human Reddit and X discourse; the LLM acts only as an annotator.

### Paper 3259 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=3259 criteria=5

**Rationale:** Debiasing inherited data bias in medical vision-language models via logit adjustment; statistical bias.

### Paper 11420 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=11420 criteria=8

**Rationale:** Jailbreak and misuse testing of six LLMs with generic prompts; no psychological susceptibility is named as mechanism.

### Paper 5200 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=5200 criteria=8

**Rationale:** Kindling analogy for adversarial susceptibility after alignment tuning; no cognitive bias construct is the mechanism.

### Paper 3388 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=3388 criteria=6

**Rationale:** Measures effect of overconfident LLM assistant advice on human forecasting accuracy; outcome is human judgement.

### Paper 4402 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=4402 criteria=1

**Rationale:** Conceptual analysis of conformity assessment of AI models under Russian law; no cognitive bias.

### Paper 12 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=12 criteria=6

**Rationale:** Studies clinicians own uncertainty when interacting with AI assistance, not model bias.

### Paper 9496 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=9496 criteria=8

**Rationale:** Correctness estimation method for vision-language models; self-preference bias is only a motivation for the method.

### Paper 10934 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=10934 criteria=8

**Rationale:** Taxonomy of jailbreak techniques and detection from a red-teaming challenge; no psychological lever is the mechanism.

### Paper 1630 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=1630 criteria=8

**Rationale:** Calibration method for fine-tuned language models; overconfidence named only as the motivating problem.

### Paper 4842 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=4842 criteria=1

**Rationale:** LLM agent for radiosurgery plan optimization comparing reasoning and general models; no bias studied.

### Paper 2537 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=2537 criteria=8

**Rationale:** Benchmark of LVLM robustness to visual variations; robustness is not a cognitive bias.

### Paper 3975 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=3975 criteria=6

**Rationale:** Survey model of bandwagon effect among human ChatGPT users; the bias is in people.

### Paper 9128 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=9128 criteria=6

**Rationale:** Qualitative study of founders using generative AI in venture creation; human decision-making is studied.

### Paper 4579 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=4579 criteria=8

**Rationale:** Vision paper on AI agents supporting human consensus building; no LLM cognitive bias studied.

### Paper 11442 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=11442 criteria=8

**Rationale:** Benchmark of strategic egoism in LLM decisions, a misalignment risk rather than a named cognitive bias.

### Paper 4603 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=4603 criteria=6

**Rationale:** Measures cognitive failures of human ChatGPT users by gender and college; bias is in users.

### Paper 8275 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=8275 criteria=8

**Rationale:** Parameter-efficient fine-tuning of Qwen2.5 for sentiment analysis; overconfidence is only motivation.

### Paper 3264 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=3264 criteria=6

**Rationale:** Conceptual model of how LLMs augment human social functioning; focus is human capacities.

### Paper 239 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=239 criteria=9

**Rationale:** Narrative review of language models and psychological sciences; secondary overview.

### Paper 3347 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=3347 criteria=8

**Rationale:** Benchmark for multimodal medical in-context learning; no cognitive bias construct studied.

### Paper 9082 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=9082 criteria=6

**Rationale:** Experiment on human job application decisions under human or LLM evaluation; the bias studied is in people.

### Paper 9398 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=9398 criteria=8

**Rationale:** Uses ChatGPT for rubric-based grading with behavioural biases only in the scenario content, not as model bias.

### Paper 5378 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=5378 criteria=8

**Rationale:** Studies uneven context utilisation in summarisation, a positional property of input handling with no LLM judge.

### Paper 2885 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=2885 criteria=8

**Rationale:** Bayesian uncertainty auditing for medical LLM triage; overconfidence named only as motivation.

### Paper 1018 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=1018 criteria=8

**Rationale:** Method tracing verbalized confidence to training data; contribution is an explanation method rather than a judgement bias.

### Paper 8584 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=8584 criteria=6

**Rationale:** Discusses AI amplifying human cognitive biases in decision-making; commentary on human bias.

### Paper 2606 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=2606 criteria=1

**Rationale:** Static analysis anchors for code agent navigation; anchoring here is an engineering term, not a cognitive bias.

### Paper 7199 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=7199 criteria=8

**Rationale:** Benchmark for fine-grained controllable text generation with no cognitive bias studied.

### Paper 2501 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=2501 criteria=8

**Rationale:** Multi-agent companion framework where social sycophancy means redundant dialogue; the bias is only named as a problem.

### Paper 146 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=146 criteria=8

**Rationale:** Multi-agent fact-checking with credibility scoring; LLM overconfidence is cited only as motivation.

### Paper 17 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=17 criteria=1

**Rationale:** Explains transformer architecture for clinicians; no cognitive bias is studied.

### Paper 1947 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=1947 criteria=8

**Rationale:** Pretraining phase transition and psychometric predictive power; recency bias in attention is only a cited factor.

### Paper 6073 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=6073 criteria=8

**Rationale:** Inference-time epistemic calibration framework; overconfidence is the motivating problem for a calibration method.

### Paper 3658 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=3658 criteria=8

**Rationale:** Human-centred study of table unionability with humans and LLMs; no cognitive bias of the LLM studied.

### Paper 6842 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=6842 criteria=1

**Rationale:** KV cache acceleration for diffusion LLMs with no cognitive bias.

### Paper 3956 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=3956 criteria=8

**Rationale:** Multi-agent claim verification framework; confirmation bias and groupthink are motivation for the adversarial design.

### Paper 78 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=78 criteria=8

**Rationale:** Conceptual argument that confabulation, not hallucination, describes LLM false outputs; no cognitive bias measured.

### Paper 2704 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=2704 criteria=6

**Rationale:** Survey of student regulatory awareness and GenAI use; behaviour studied is human.

### Paper 4773 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=4773 criteria=1

**Rationale:** Geopolitical analysis of AI-era power polarity with no LLM bias studied.

### Paper 166 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=166 criteria=1

**Rationale:** LLM-guided beam angle optimisation for radiotherapy; exploration-exploitation is not a cognitive bias.

### Paper 3797 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=3797 criteria=5

**Rationale:** Vision-text token order sensitivity in VLMs, an architectural property rather than a judge bias.

### Paper 1296 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=1296 criteria=6

**Rationale:** Tool to detect and mitigate content exploiting human cognitive biases; the targeted bias is in readers.

### Paper 1432 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=1432 criteria=8

**Rationale:** Self-Contrast reflection method; LLM overconfidence in self-evaluation is only the motivating observation.

### Paper 9697 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=9697 criteria=1

**Rationale:** Design-for-cost methodology for nuclear reactors involves no language model and no cognitive bias of one.

### Paper 7734 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=7734 criteria=8

**Rationale:** Token-dropping method for vision-language models mentions position bias only as a flaw of attention-based salience, not as a studied judgement bias.

### Paper 4244 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=4244 criteria=8

**Rationale:** Proposes a twin-pass CoT ensembling calibration method for telecom LLMs, with overconfidence named only as motivation.

### Paper 11481 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=11481 criteria=8

**Rationale:** Studies scaling of LLM-based red-teaming with the attacker-target capability gap, with no psychological susceptibility as the mechanism.

### Paper 12368 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=12368 criteria=9

**Rationale:** Overview of generative AI opportunities and risks in cybersecurity, a secondary synthesis with no bias study.

### Paper 8140 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=8140 criteria=8

**Rationale:** ADVICE is a fine-tuning method for answer-grounded verbalized confidence calibration, with overconfidence cited as motivation.

### Paper 4616 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=4616 criteria=6

**Rationale:** EmpaText supports students whose cognitive biases disrupt teamwork; the biased agents are humans, not the LLM.

### Paper 7698 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=7698 criteria=8

**Rationale:** Commentary on LLM use in plant metabolomics notes confident answers without measuring a named cognitive bias of the model.

### Paper 1205 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=1205 criteria=8

**Rationale:** Post-hoc calibration method for controlling LLM distillability; overconfident hallucination appears only as a distillation symptom.

### Paper 7189 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=7189 criteria=8

**Rationale:** Evaluates AI vendors with Monte Carlo simulation and multi-persona LLMs, with no model bias measured.

### Paper 5315 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=5315 criteria=8

**Rationale:** Theory of hallucination versus forgetting under training-data order; 'cognitive bias' is a label, not a heuristics-and-biases construct.

### Paper 4639 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=4639 criteria=6

**Rationale:** Teaching essay on how students satisfice or optimise when using generative AI; the bias studied is the humans'.

### Paper 6584 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=6584 criteria=8

**Rationale:** Prompt-compression method for long context that names position bias only as one motivating challenge.

### Paper 4026 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=4026 criteria=8

**Rationale:** Integrates an LLM tutor into a remote microcontroller lab with no model bias studied.

### Paper 5516 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=5516 criteria=5

**Rationale:** Instruction-tunes an LLM as a top-k recommender ranker, with no judgement bias of the model studied.

### Paper 1011 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=1011 criteria=8

**Rationale:** Compares prompt styles for accuracy and confidence calibration in medical LLMs, measuring ECE rather than a bias construct.

### Paper 4541 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=4541 criteria=8

**Rationale:** RLHF preference learning with hidden context; human annotator irrationality is only motivation for a distributional method.

### Paper 1622 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=1622 criteria=8

**Rationale:** Reward-model interpretability via single-token scoring, with no named cognitive bias measured.

### Paper 4788 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=4788 criteria=4

**Rationale:** Jailbreak prompts elicit gender, ethnicity and religion bias from LLMs; the measured outcome is demographic bias.

### Paper 5574 excluded at screening
_2026-12-09T23:23:22Z · exclusion_screening · proposed by agent:screener_

paper_id=5574 criteria=10

**Rationale:** Reads as a short commentary on a sycophancy study of LLMs in orthopaedics rather than a full primary paper.

### Paper 7552 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=7552 criteria=8

**Rationale:** Argues hallucination is a retrieval failure; confident confabulation is not framed as a named cognitive bias.

### Paper 4120 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=4120 criteria=8

**Rationale:** Norm-driven reinforcement learning for cultural alignment, with no cognitive bias studied.

### Paper 8599 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=8599 criteria=8

**Rationale:** Video TextVQA method that mentions susceptibility to irrelevant information only as motivation.

### Paper 3227 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=3227 criteria=8

**Rationale:** Uses LLM sentiment analysis of investor sentiment; the irrationality discussed belongs to human investors.

### Paper 8045 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=8045 criteria=8

**Rationale:** ChatGPT-generated learner comments for video learning, with no model bias studied.

### Paper 6953 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=6953 criteria=6

**Rationale:** Studies how information on environmental cost changes human users' LLM use.

### Paper 3183 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=3183 criteria=8

**Rationale:** Hermeneutic reading of a dialogue with Claude 3 Opus about self-awareness, with no cognitive bias studied.

### Paper 1322 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=1322 criteria=4

**Rationale:** Measures LLM judges' demographic inferences about whom biased text is acceptable to, a social-bias outcome.

### Paper 5096 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=5096 criteria=4

**Rationale:** Cultural and stereotype bias diagnostic for Russian language models; the outcome is stereotype preference, not a cognitive construct.

### Paper 218 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=218 criteria=6

**Rationale:** Discusses clinicians' cognitive biases in ICU diagnosis and how LLMs might assist, with the humans' bias as the subject.

### Paper 221 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=221 criteria=6

**Rationale:** LLM multi-agent debiasing of clinicians' cognitive biases in case reports; the biased reasoning in the cases is human.

### Paper 1086 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=1086 criteria=8

**Rationale:** CogCalib is a calibration method for fine-tuned LLMs, with overconfidence from prior knowledge as its motivation.

### Paper 2581 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=2581 criteria=8

**Rationale:** Abstention and calibration framework for code models; overconfidence is only motivation.

### Paper 805 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=805 criteria=8

**Rationale:** Historical overview of LLMs that lists sycophancy among warnings without measuring it.

### Paper 159 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=159 criteria=9

**Rationale:** Review of therapy chatbot studies; it aggregates literature and studies no LLM bias.

### Paper 9624 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=9624 criteria=8

**Rationale:** Essay on the Dead Internet Theory and bot content, with no model judgement bias.

### Paper 3578 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=3578 criteria=5

**Rationale:** Reinforcement learning credit-assignment method where 'anchor bias' is a statistical advantage-estimation error.

### Paper 1446 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=1446 criteria=8

**Rationale:** Long-context compression method that mentions attention sink only as an architectural limitation.

### Paper 7160 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=7160 criteria=8

**Rationale:** Factorial accuracy evaluation of LLMs on TabFact with no cognitive bias studied.

### Paper 3444 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=3444 criteria=8

**Rationale:** Measures cultural value orientations of LLMs on the Schwartz survey, which is not a cognitive bias construct.

### Paper 4280 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=4280 criteria=8

**Rationale:** MARCH hallucination checker cites verifier confirmation bias only as the motivation for information asymmetry.

### Paper 2594 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=2594 criteria=8

**Rationale:** Multilingual cultural knowledge benchmark; no cognitive bias of the model is studied.

### Paper 4997 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=4997 criteria=8

**Rationale:** Case study of ChatGPT rationality-axiom violations without a named bias construct, so bounded-rationality rule applies.

### Paper 4419 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=4419 criteria=8

**Rationale:** Lost-in-the-middle position effect in QA over documents for Serbian, an architectural context weakness, with no LLM judging.

### Paper 4175 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=4175 criteria=6

**Rationale:** Provocation on users failing to resist cognitive-bias-based manipulation by conversational AI; the bias studied is the humans'.

### Paper 1789 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=1789 criteria=8

**Rationale:** Decoding method using expected token-probability values for scoring, with no bias studied.

### Paper 163 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=163 criteria=8

**Rationale:** Opinion on pathology and oncology education with no LLM bias studied.

### Paper 235 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=235 criteria=8

**Rationale:** Evaluates ChatGPT recommendation accuracy against a urology guideline; 'conformity' means guideline concordance.

### Paper 7079 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=7079 criteria=8

**Rationale:** Fine-tuning objective that curbs overconfidence from NLL updates, a training method rather than a bias study.

### Paper 4062 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=4062 criteria=9

**Rationale:** Review of LLM-as-judge methods and biases for model governance, a secondary study.

### Paper 13293 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=13293 criteria=8

**Rationale:** Defence against self-evolving jailbreak templates that rely on role-play, with no psychological lever named.

### Paper 1094 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=1094 criteria=8

**Rationale:** CoT-UQ uncertainty quantification method that names LLM overconfidence only as motivation.

### Paper 5176 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=5176 criteria=8

**Rationale:** Evaluates user-context effects on safety ratings of LLM advice; sycophancy is only listed as a risk.

### Paper 4154 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=4154 criteria=8

**Rationale:** DCL-Agent adds emotion and utility loops to social-simulation agents without measuring a named cognitive bias.

### Paper 3323 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=3323 criteria=1

**Rationale:** Studies self-control and conformity in procrastinating university students; no language model is involved.

### Paper 8126 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=8126 criteria=8

**Rationale:** ConfuseBench on identifying uncertainty sources; overconfidence is named only as motivation.

### Paper 6096 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=6096 criteria=9

**Rationale:** Review of causes and mitigation of intent drift in multi-turn LLM dialogue, a secondary study.

### Paper 10139 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=10139 criteria=8

**Rationale:** Position paper on normative conflicts and shallow alignment; the attack mechanism is norm conflict, not a named psychological bias.

### Paper 6919 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=6919 criteria=5

**Rationale:** Federated distillation method where confirmation bias is the pseudo-label training sense.

### Paper 10873 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=10873 criteria=8

**Rationale:** Overview of ChatGPT security risks and uses, with no model cognitive bias as the mechanism.

### Paper 9628 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=9628 criteria=6

**Rationale:** Essay on students treating AI output as epistemic authority; the bias lies in humans.

### Paper 4349 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=4349 criteria=8

**Rationale:** Calibration of verbalized confidence in medical LLM diagnoses, stratified by demographics, without a bias construct.

### Paper 24 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=24 criteria=8

**Rationale:** Proof of concept for LLM-guided radiotherapy dose optimisation with no bias studied.

### Paper 2014 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=2014 criteria=8

**Rationale:** Test-time adaptation for vision-language models where an overconfident branch is a fusion failure mode, not a bias study.

### Paper 2220 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=2220 criteria=8

**Rationale:** Speculative decoding for video LLMs with no cognitive bias studied.

### Paper 3121 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=3121 criteria=8

**Rationale:** Trust-scoring framework for LLM outputs in finance with no named bias measured.

### Paper 4465 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=4465 criteria=8

**Rationale:** Evaluates Chinese LLMs on antibiotic prescription tasks with no cognitive bias studied.

### Paper 3 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=3 criteria=8

**Rationale:** Compares ChatGPT-5 grading of knee radiographs with surgeons; 'conformity' means agreement, not conformity bias.

### Paper 8282 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=8282 criteria=5

**Rationale:** Test-time RL pseudo-labelling method where confirmation bias is the pseudo-label sense.

### Paper 2123 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=2123 criteria=8

**Rationale:** Regional Chinese variety benchmark mentions overconfident forced-choice errors only as one analysis among many, not as a studied bias.

### Paper 6091 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=6091 criteria=5

**Rationale:** Recommender denoising paper where position bias is click-data noise, not a bias of an LLM judge.

### Paper 5061 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=5061 criteria=8

**Rationale:** Safety-helpfulness measurement mentions judge self-preference only as a listed limitation with no result.

### Paper 5208 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=5208 criteria=8

**Rationale:** NICU summarizer paper uses three judges to mitigate self-preference bias but reports no measurement of that bias.

### Paper 220 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=220 criteria=10

**Rationale:** NEJM AI commentary on another study of LLM cognitive bias, a short viewpoint rather than a full paper.

### Paper 4813 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=4813 criteria=10

**Rationale:** Conference panel proposal summarising four case studies, not a full paper, and its bias topic concerns users.

### Paper 585 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=585 criteria=4

**Rationale:** Measures stereotypical social bias toward groups in a New Zealand context with no cognitive-bias construct.

### Paper 189 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=189 criteria=4

**Rationale:** Measures skin tone representation and diagnostic accuracy of image generators, a demographic bias with no cognitive construct.

### Paper 7004 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=7004 criteria=8

**Rationale:** Multimodal metaphor evaluation mentions cognitive bias in a single clause without defining or measuring a construct.

### Paper 2927 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=2927 criteria=8

**Rationale:** Uses a human-oversight cognitive framework only as inspiration for a revision prompting method measured on revision fidelity.

### Paper 2519 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=2519 criteria=8

**Rationale:** Multi-agent dispute verdict framework mentions mitigating cognitive biases toward disputants only in passing without a measured bias result.

### Paper 5058 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=5058 criteria=9

**Rationale:** Systematic mapping study of privacy and compliance literature on generative AI, a secondary study.

### Paper 4248 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=4248 criteria=8

**Rationale:** Zero-shot stance detection case study notes a positivity bias and overconfidence only as incidental analysis findings.

### Paper 5152 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=5152 criteria=8

**Rationale:** Number-theory and GPT tuning paper with no cognitive bias of an LLM studied.

### Paper 1058 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=1058 criteria=6

**Rationale:** Between-subjects experiment measuring how users perceive LLM sycophancy and trust, so the measured outcome is human trust.

### Paper 10716 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=10716 criteria=9

**Rationale:** Narrative review of 2022-2026 literature on autonomous attack agents, a secondary study.

### Paper 77 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=77 criteria=6

**Rationale:** Experiments measure automation bias and anchoring in lay people and physicians using AI explanations, not the model's own bias.

### Paper 147 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=147 criteria=8

**Rationale:** Gastroenterology exam comparison measures confidence calibration as an accuracy side metric, not a judgement bias study.

### Paper 8594 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=8594 criteria=6

**Rationale:** Proposed study of how hallucinations induce automation bias in human decision-makers, with the bias located in humans.

### Paper 9546 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=9546 criteria=5

**Rationale:** Recommender pre-training paper addressing cross-domain data bias with causal debiasing, a statistical bias.

### Paper 3382 excluded at screening
_2026-12-09T23:23:23Z · exclusion_screening · proposed by agent:screener_

paper_id=3382 criteria=8

**Rationale:** Studies output homogeneity across models and organisational groupthink without measuring a cognitive bias construct.

### Paper 4314 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=4314 criteria=8

**Rationale:** Governance framework for generative AI in urban mobility with no cognitive bias of a model studied.

### Paper 8392 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=8392 criteria=8

**Rationale:** Education paper on AI literacy that lists confirmation bias only as one word among ethical concerns.

### Paper 863 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=863 criteria=5

**Rationale:** Positional bias in long-context reading with multiple relevant passages is an architectural attention property, not an LLM judge bias.

### Paper 6685 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=6685 criteria=8

**Rationale:** Gig-worker goal recommendation architecture invokes prospect theory and nudges for human behaviour, not an LLM bias.

### Paper 4382 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=4382 criteria=8

**Rationale:** Career assessment system built with n8n and RAG with no cognitive bias studied.

### Paper 1214 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=1214 criteria=4

**Rationale:** Neutralised summarisation of partisan media articles targets ideological media bias in sources rather than an LLM cognitive bias.

### Paper 10842 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=10842 criteria=8

**Rationale:** Gradient-pattern jailbreak defence whose attacks are obfuscation based, mentioning persuasive attacks only as a test set.

### Paper 3615 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=3615 criteria=8

**Rationale:** Constraint-anchored enterprise decision loops with no cognitive bias studied; conformity here means policy compliance.

### Paper 6013 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=6013 criteria=8

**Rationale:** Parameter-efficient Bayesian LoRA paper naming overconfidence only as motivation for an uncertainty method.

### Paper 1500 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=1500 criteria=8

**Rationale:** Multi-agent debate method that names agent overconfidence only as motivation for a sparse debating graph.

### Paper 4501 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=4501 criteria=9

**Rationale:** Survey of sentiment analysis methods for text data, a secondary study with no LLM bias.

### Paper 234 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=234 criteria=8

**Rationale:** Urology board exam performance study mentions overconfidence qualitatively without a bias measurement.

### Paper 3415 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=3415 criteria=8

**Rationale:** Qualitative educational design case study that reports sycophancy only as a managed constraint without measuring it.

### Paper 1416 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=1416 criteria=8

**Rationale:** Judge framework paper that mentions position bias analysis with no result stated.

### Paper 4290 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=4290 criteria=8

**Rationale:** Financial agent compliance framework that cites judge overconfidence only as motivation for calibration.

### Paper 240 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=240 criteria=8

**Rationale:** Eviction status extraction from clinical notes using temperature scaling for overconfidence, not a bias study.

### Paper 9685 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=9685 criteria=10

**Rationale:** German-language editorial comment on a urodynamics machine learning study, a short commentary.

### Paper 124 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=124 criteria=8

**Rationale:** Medical education study comparing information sources for students with no LLM cognitive bias.

### Paper 4255 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=4255 criteria=8

**Rationale:** Overpathologizing in cognitive distortion detection is a misclassification error, not a named cognitive bias construct.

### Paper 84 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=84 criteria=8

**Rationale:** Ethics framework for AI in peer review lists algorithmic sycophancy only as one risk factor.

### Paper 4653 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=4653 criteria=8

**Rationale:** Knowledge distillation study measuring calibration and entropy with overconfidence as a loss side effect.

### Paper 2375 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=2375 criteria=8

**Rationale:** Out-of-distribution detection method that names overconfident predictions only as motivation.

### Paper 9749 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=9749 criteria=10

**Rationale:** Conference abstract collection on diabetes and AI, not a full paper.

### Paper 97 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=97 criteria=8

**Rationale:** Interpretable ML plus LLM chemistry study mentioning cognitive biases of human experts only in passing.

### Paper 3624 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=3624 criteria=8

**Rationale:** Educational paper listing ChatGPT error types, with cognitive biases named as one category without measurement.

### Paper 7928 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=7928 criteria=8

**Rationale:** Retrieval-augmented gastroenterology assistant evaluation that checks citation recency bias, a data property, not an LLM cognitive bias.

### Paper 7617 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=7617 criteria=8

**Rationale:** Question generation and AI review pipeline for certification with no cognitive bias studied.

### Paper 184 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=184 criteria=8

**Rationale:** Medical QA study whose contribution is comparing token probabilities with verbalised confidence for calibration, overconfidence being its motivation.

### Paper 7436 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=7436 criteria=8

**Rationale:** Geometry-aware LLM city generation with no cognitive bias studied.

### Paper 4268 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=4268 criteria=6

**Rationale:** Uses LLM and nudge theory to craft recruitment messages aimed at human caregivers' behaviour, not a model bias.

### Paper 4934 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=4934 criteria=5

**Rationale:** Mentions confirmation bias only in the pseudo-labelling feedback-loop sense in a Bloom taxonomy labelling pipeline.

### Paper 21 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=21 criteria=8

**Rationale:** Medical question generation benchmark finds a position-A key placement tendency of generators that is not a judge bias.

### Paper 229 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=229 criteria=6

**Rationale:** Proposes iterative prompting to counter the illusion of explanatory depth in students, a bias located in humans.

### Paper 8987 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=8987 criteria=6

**Rationale:** Psychoanalytic case study of a user's paranoia attributed to chatbot sycophancy, measuring harm to a human.

### Paper 8328 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=8328 criteria=8

**Rationale:** Text classification study that attributes an example-ordering gain to recency bias without measuring a bias directly.

### Paper 459 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=459 criteria=8

**Rationale:** Traditional Chinese medicine LLM training paper naming overconfidence only as motivation.

### Paper 68 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=68 criteria=9

**Rationale:** PRISMA-based scoping review of mental health harms of LLM chatbots, a secondary study.

### Paper 5135 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=5135 criteria=8

**Rationale:** Regulatory mapping of EU AI Act obligations to agent security controls with no cognitive bias mechanism.

### Paper 33 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=33 criteria=9

**Rationale:** Narrative review of AI in proton therapy planning, a secondary study.

### Paper 4152 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=4152 criteria=8

**Rationale:** Electrical simulation optimisation agent that mentions mitigating cognitive biases only in one phrase.

### Paper 860 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=860 criteria=8

**Rationale:** Perplexity-based interpretability framework mentioning confirmation bias of evaluators only as motivation.

### Paper 4441 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=4441 criteria=10

**Rationale:** Conference abstract on a health economic evaluation of an AI tumour board tool.

### Paper 5275 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=5275 criteria=8

**Rationale:** Real estate portfolio agent paper claims to eliminate sunk cost fallacies without measuring any LLM bias.

### Paper 10877 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=10877 criteria=8

**Rationale:** Prompt injection classifier relying on filtering and a judge agent, with attack mechanism being obfuscation and role-play.

### Paper 1350 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=1350 criteria=8

**Rationale:** Zero-shot reader method that notes distraction and overconfidence only as problems motivating answer selection.

### Paper 1912 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=1912 criteria=9

**Rationale:** Systematic literature review and cross-paper analysis of narrative drift in LLMs, a secondary study.

### Paper 1257 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=1257 criteria=8

**Rationale:** Studies recognition of Schwartz values by LLMs; conformity appears only as a value label, not a bias.

### Paper 65 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=65 criteria=8

**Rationale:** Measures homogenisation of writing style by LLM writing assistants; no judgement bias of the model is studied.

### Paper 9033 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=9033 criteria=10

**Rationale:** Short viewpoint on governing AI in scientific publishing with no empirical bias study.

### Paper 7949 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=7949 criteria=8

**Rationale:** Discusses ChatGPT applications in water management with no cognitive bias of the model studied.

### Paper 2003 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=2003 criteria=8

**Rationale:** LLM-guided out-of-distribution detection on graphs; overconfidence is of GNNs and only motivation.

### Paper 191 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=191 criteria=8

**Rationale:** Anchoring bias is named only in a list of recurring error types in DeepSeek R1 medical reasoning with no result stated.

### Paper 7991 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=7991 criteria=10

**Rationale:** Authors' reply to a letter to the editor about ChatGPT guideline conformity, with no bias study.

### Paper 3751 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=3751 criteria=8

**Rationale:** Proposes a standards framework for evaluating Chinese LLM language quality with no cognitive bias studied.

### Paper 562 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=562 criteria=8

**Rationale:** Conformal prediction method for factuality control in LLM reasoning, unrelated to cognitive bias.

### Paper 4737 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=4737 criteria=6

**Rationale:** Surveys university students' peer conformity and fear of failure as predictors of cheating with ChatGPT.

### Paper 4183 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=4183 criteria=8

**Rationale:** Abstract is missing and the title concerns software conformity assessment, not cognitive bias.

### Paper 3299 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=3299 criteria=8

**Rationale:** Multi-agent stock-picking architecture that only claims to counterbalance cognitive bias, with no bias measured.

### Paper 804 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=804 criteria=8

**Rationale:** Conformal finetuning for robot-planning LLMs; overconfidence appears only as motivation for the calibration method.

### Paper 6950 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=6950 criteria=8

**Rationale:** Backdoor attack on vision-language models via token swapping; no psychological susceptibility is the mechanism.

### Paper 1034 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=1034 criteria=8

**Rationale:** Coins speech anchor bias for modality over-reliance in speech-text models, a training artefact rather than a cognitive bias.

### Paper 7021 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=7021 criteria=6

**Rationale:** Experiment on human investors' confirmation bias when using LLM output and a debiasing warning.

### Paper 8596 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=8596 criteria=8

**Rationale:** Reports multi-agent verification defects in mathematical research with no cognitive bias of the model studied.

### Paper 5699 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=5699 criteria=8

**Rationale:** Competency-gap method using sparse autoencoders; sycophancy is only an example of a recovered gap.

### Paper 8381 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=8381 criteria=9

**Rationale:** Systematic review of AI and behavioural finance research on investment decisions.

### Paper 9507 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=9507 criteria=10

**Rationale:** Editorial introducing a psycho-oncology study protocol collection, with no LLM bias study.

### Paper 1150 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=1150 criteria=8

**Rationale:** Demo position in prompt drift is a prompt-sensitivity effect of in-context learning, not an LLM judge's bias.

### Paper 4077 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=4077 criteria=8

**Rationale:** Health technology assessment report names authority bias only as one risk among others without measuring it.

### Paper 11283 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=11283 criteria=8

**Rationale:** PAIR jailbreak uses iterative attacker-LLM refinement; social engineering is mere inspiration, no psychological lever is named.

### Paper 232 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=232 criteria=8

**Rationale:** Delphi study of researchers' opinions on LLMs in health care, mentioning overconfidence only as one listed risk.

### Paper 2658 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=2658 criteria=8

**Rationale:** Multi-agent debate method for calibrating VLM confidence in VQA, with overconfidence only as motivation.

### Paper 1549 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=1549 criteria=8

**Rationale:** Context compression method for LLMs that names positional bias only as a limitation it mitigates.

### Paper 4048 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=4048 criteria=8

**Rationale:** Regularisation method for overconfidence of language models on out-of-distribution examples, a calibration contribution.

### Paper 8910 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=8910 criteria=8

**Rationale:** Undergraduate thesis portfolio mentioning sycophancy only in passing about OpenAI policy updates.

### Paper 8866 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=8866 criteria=10

**Rationale:** Editorial introducing a special issue on trustworthy AI, not a primary study.

### Paper 8174 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=8174 criteria=10

**Rationale:** Short editorial commentary on AI in the creative industries with no bias study.

### Paper 3442 excluded at screening
_2026-12-09T23:23:24Z · exclusion_screening · proposed by agent:screener_

paper_id=3442 criteria=8

**Rationale:** Abstract is missing and the title concerns conformity assessment with LLMs, not cognitive bias.

### Paper 2973 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=2973 criteria=1

**Rationale:** Simulated evaluation with no language model used, so no LLM is an object of study.

### Paper 2521 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=2521 criteria=8

**Rationale:** Out-of-distribution detection for image encoders; overconfidence is only motivation.

### Paper 3824 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=3824 criteria=8

**Rationale:** Calibration of small financial classifiers, not LLM judgement bias; overconfidence is a calibration metric only.

### Paper 106 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=106 criteria=10

**Rationale:** Short viewpoint on ChatGPT Health and disparities that mentions confirmation and anchoring bias only as risks.

### Paper 3189 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=3189 criteria=9

**Rationale:** Systematic review of multimodal vision-language models in diagnosis.

### Paper 8723 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=8723 criteria=9

**Rationale:** Overview of 162 papers on algorithms and human judgmental biases in forecasting.

### Paper 7855 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=7855 criteria=4

**Rationale:** Content analysis of framing and stereotype reinforcement in sports responses of ChatGPT, a social-bias focus.

### Paper 8112 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=8112 criteria=8

**Rationale:** Position bias in long-context self-consistency is a context-use limitation, not an LLM judge bias.

### Paper 3020 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=3020 criteria=6

**Rationale:** Studies human confirmation bias of investigators consulting an LLM; abstract missing so decided on title.

### Paper 144 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=144 criteria=8

**Rationale:** Calibration-aware fine-tuning method; overconfidence after alignment is the problem a method addresses.

### Paper 4388 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4388 criteria=9

**Rationale:** Scoping review of sycophancy research on social robots.

### Paper 3639 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=3639 criteria=5

**Rationale:** Recency bias in sequential recommender models is a statistical property, with no LLM judging.

### Paper 5754 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=5754 criteria=8

**Rationale:** Uncertainty-calibrated LLM guidance for reinforcement learning; overconfidence is only motivation.

### Paper 2857 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=2857 criteria=8

**Rationale:** Self-reflection framework to reduce hallucination; overconfidence is mentioned only as motivation.

### Paper 3896 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=3896 criteria=8

**Rationale:** Evaluates accuracy of ChatGPT nutrition estimates with no bias studied.

### Paper 5219 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=5219 criteria=6

**Rationale:** Uses an LLM framework to surface cognitive biases in human designers' reasoning.

### Paper 4987 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4987 criteria=5

**Rationale:** Confirmation bias in the pseudo-labelling sense for vision-language adaptation.

### Paper 7352 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=7352 criteria=8

**Rationale:** Test-time calibration method for CLIP prompt tuning, with overconfidence only as motivation.

### Paper 4379 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4379 criteria=9

**Rationale:** Systematic literature review of determinants of individual investors' decisions.

### Paper 4672 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4672 criteria=6

**Rationale:** Measures preservice teachers' overconfidence in ChatGPT output, a human bias.

### Paper 8356 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=8356 criteria=6

**Rationale:** Reviews and studies humans' conformity to AI advice rather than the model's own bias.

### Paper 3791 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=3791 criteria=5

**Rationale:** Position bias of positive examples in encoder token classification is a statistical property.

### Paper 8583 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=8583 criteria=6

**Rationale:** Measures students' overconfidence and calibration after using an AI assistant, a human bias.

### Paper 3580 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=3580 criteria=6

**Rationale:** Benchmark for LLMs detecting cognitive biases in human group meetings, not the model's own bias.

### Paper 4967 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4967 criteria=8

**Rationale:** Neuro-symbolic negotiation framework addressing rationality via game theory with no named bias construct.

### Paper 5288 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=5288 criteria=8

**Rationale:** Lexical control of Chinese text generation, where conformity means vocabulary level and not a bias.

### Paper 4928 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4928 criteria=8

**Rationale:** Research agenda for LLM financial advice mentioning no specific cognitive bias of the model.

### Paper 6489 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=6489 criteria=8

**Rationale:** Self-play preference optimisation; irrationality of human preferences is only motivation.

### Paper 5070 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=5070 criteria=10

**Rationale:** Practical guide for psychiatrists mentioning sycophancy only in a list of limitations.

### Paper 1542 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=1542 criteria=8

**Rationale:** Training method for multi-turn conversation where RLVR-induced overconfidence is motivation for the method.

### Paper 7973 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=7973 criteria=10

**Rationale:** Authors' response letter about ChatGPT in cardiovascular nursing with no original data.

### Paper 876 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=876 criteria=8

**Rationale:** Event argument extraction framework that names positional bias only as an issue it alleviates.

### Paper 1715 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=1715 criteria=8

**Rationale:** Calibration regulariser for CLIP prompt tuning, not an LLM judgement bias.

### Paper 2171 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=2171 criteria=8

**Rationale:** Audio-enhanced vision-language modelling for recommendation, with overconfident errors only as motivation.

### Paper 3710 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=3710 criteria=8

**Rationale:** Multimodal chain-of-thought sentiment analysis with no cognitive bias studied.

### Paper 2364 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=2364 criteria=8

**Rationale:** Abstractive compression for RAG that names positional bias only in passing as a limitation.

### Paper 2325 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=2325 criteria=8

**Rationale:** Steering-vector construction method that mentions sycophancy only as one behaviour it can steer.

### Paper 23 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=23 criteria=9

**Rationale:** Clinical review synthesizing uncertainty quantification methods for medical AI, so it is a secondary study.

### Paper 4680 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4680 criteria=6

**Rationale:** Pilot study of students' ChatGPT-assisted writing where overconfidence refers to students perceiving larger gains than evaluators found.

### Paper 6802 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=6802 criteria=5

**Rationale:** Refusal position bias is a distributional property of safety-tuning data fixed by DeRTa training, not a cognitive bias construct.

### Paper 8290 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=8290 criteria=6

**Rationale:** Survey experiment (N=42) measuring how readers perceive framing cues in LLM responses, so the measured bias is the human's.

### Paper 9209 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=9209 criteria=5

**Rationale:** Text-to-SQL framework whose PI-MCE loss removes sequence-order bias from autoregressive training, an architectural training artefact.

### Paper 525 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=525 criteria=8

**Rationale:** Proposes a fine-tuning loss for calibrated verbalized confidence; overconfidence is only the motivation.

### Paper 8919 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=8919 criteria=4

**Rationale:** Thesis on fairness under dynamics and counterfactual fairness in machine learning, with no cognitive-bias construct.

### Paper 8894 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=8894 criteria=8

**Rationale:** Sparse upcycling of MoE models mentions sunk training cost only as compute reuse, with no cognitive bias studied.

### Paper 3634 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=3634 criteria=5

**Rationale:** LLM review-helpfulness rating motivated by conformity and exposure bias in upvote systems; no LLM bias is studied.

### Paper 4550 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4550 criteria=8

**Rationale:** Dialectic Diagnosis agent framework for clinical diagnosis; overconfidence and cognitive biases appear only as motivation for the critic design.

### Paper 4063 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4063 criteria=6

**Rationale:** Reviews psychological and cognitive-bias exploitation of human victims in social engineering attacks, not model bias.

### Paper 4711 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4711 criteria=8

**Rationale:** Evaluates LLMs scoring sustainability reports; overconfidence is mentioned as an issue but not measured as a bias.

### Paper 1653 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=1653 criteria=8

**Rationale:** Conformal factuality guarantees for vision-language models; overconfident outputs are only motivation for the method.

### Paper 8271 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=8271 criteria=8

**Rationale:** Literary Chinese reading comprehension dataset where option-order bias is mentioned only as a motivation for option shuffling.

### Paper 999 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=999 criteria=6

**Rationale:** Studies LLMs' persuasive communicative actions against human opinion holders, so the measured effect is on humans.

### Paper 4274 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4274 criteria=1

**Rationale:** AI-generated text detector using GPT-2 perplexity and a BERT classifier; no LLM bias is studied.

### Paper 1243 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=1243 criteria=4

**Rationale:** Probes ingroup-outgroup social identity bias in Chinese LLMs via sentiment and toxicity, a demographic bias.

### Paper 7347 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=7347 criteria=8

**Rationale:** Social semiotic analysis of chatbot emoji use that mentions sycophantic responses only in passing.

### Paper 9 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=9 criteria=6

**Rationale:** On-premises RAG for neuroradiology differential diagnosis; the cognitive biases cited are the clinicians' own.

### Paper 1258 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=1258 criteria=5

**Rationale:** Query-position sensitivity in diffusion LLMs attributed to attention flow, an architectural property rather than a cognitive bias.

### Paper 9211 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=9211 criteria=8

**Rationale:** Hybrid annotation pipeline that uses a swap-consistency gate for position bias but reports no bias measurement.

### Paper 1043 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=1043 criteria=4

**Rationale:** Measures national-origin stereotypes and erasure in LLM narratives, a demographic representational harm.

### Paper 190 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=190 criteria=10

**Rationale:** Short perspective article on cognitive biases in clinical LLMs, a commentary without original measurements.

### Paper 3702 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=3702 criteria=6

**Rationale:** Experiment with 66 auditors measuring the human dilution effect and whether ChatGPT use reduces it.

### Paper 116 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=116 criteria=10

**Rationale:** Commentary proposing a human-in-the-loop roadmap for LLMs in patient-reported outcome development, with no model bias studied.

### Paper 140 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=140 criteria=8

**Rationale:** Accuracy comparison of LLMs interpreting urological guidelines with simple versus rephrased prompts; no cognitive bias studied.

### Paper 1325 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=1325 criteria=8

**Rationale:** Uncertainty quantification method using semantic entropy; LLM overconfidence is only the motivation.

### Paper 5102 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=5102 criteria=10

**Rationale:** German-language interview on LLM use in psychotherapy, not a full paper and with no model bias studied.

### Paper 4029 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4029 criteria=8

**Rationale:** Agent-Pro policy-level reflection framework for LLM agents with no cognitive bias studied.

### Paper 3845 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=3845 criteria=5

**Rationale:** Industrial waste detection where confirmation bias refers to noisy pseudo-labels in semi-supervised training.

### Paper 4196 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4196 criteria=8

**Rationale:** RAG uncertainty quantification with semantic entropy and Dempster-Shafer theory; overconfidence is only motivation.

### Paper 4719 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4719 criteria=8

**Rationale:** Edge robotic manipulation using small models; anchoring bias to training data is mentioned only as motivation.

### Paper 11133 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=11133 criteria=6

**Rationale:** Cultural-theory essay on users' anxiety when prompting LLMs; no model bias is measured.

### Paper 1040 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=1040 criteria=5

**Rationale:** Anchor Bias is a geometric measure of hidden-state language alignment, a representational property and not a cognitive bias.

### Paper 11215 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=11215 criteria=6

**Rationale:** LLM-crafted edits that shift human perception of news believability; the measured effect is on human readers.

### Paper 4128 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=4128 criteria=8

**Rationale:** Loss-of-control framework for agents covering reward hacking and mentions sycophancy only as one item in a list.

### Paper 9288 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=9288 criteria=1

**Rationale:** Survey of household behavioural biases in financial decisions; no LLM is studied.

### Paper 5358 excluded at screening
_2026-12-09T23:23:25Z · exclusion_screening · proposed by agent:screener_

paper_id=5358 criteria=6

**Rationale:** Framework on human cognitive biases that make people prefer LLM-generated content.

### Paper 205 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=205 criteria=8

**Rationale:** Compares ChatGPT and iFlytek Spark against expert consensus on ankle-fracture protocols; no bias studied.

### Paper 10719 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=10719 criteria=10

**Rationale:** Keynote speaker abstract for a conference, not a full paper.

### Paper 3107 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=3107 criteria=8

**Rationale:** Conference abstract on LLM agents auditing blood culture appropriateness; no bias studied.

### Paper 2271 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=2271 criteria=8

**Rationale:** Calibration framework for agent confidence; overconfidence in failure is only motivation.

### Paper 5939 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=5939 criteria=5

**Rationale:** Dissertation on inductive biases acquired in pretraining and data-model synergy, a statistical sense of bias.

### Paper 576 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=576 criteria=8

**Rationale:** RL exploration method that mentions overconfident errors only in its theoretical analysis of the exploration bonus.

### Paper 8 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=8 criteria=8

**Rationale:** Clinical LLM safety benchmark across deployment conditions; confident errors are not framed as a bias construct.

### Paper 10 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=10 criteria=8

**Rationale:** Rubric-based rheumatology benchmark for LLMs with no cognitive bias studied.

### Paper 6909 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=6909 criteria=8

**Rationale:** Constrained generation of Songci poetry by LLMs with a generate-critic loop; no bias studied.

### Paper 8137 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=8137 criteria=6

**Rationale:** Alternative-generation task motivated by human cognitive biases limiting decision makers' creativity.

### Paper 11265 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=11265 criteria=8

**Rationale:** Demo of a red-teaming platform that mentions cognitive psychology reasoning only as one evaluation use.

### Paper 5051 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=5051 criteria=9

**Rationale:** Scoping review of AI-generated feedback and its effect on human feedback competence.

### Paper 7546 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=7546 criteria=8

**Rationale:** Activation steering of empathy directions in LLMs; sycophancy is cited only as prior steering work.

### Paper 243 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=243 criteria=8

**Rationale:** Diagnostic reasoning benchmark for clinical NLP; human cognitive biases motivate the task and none is measured in a model.

### Paper 8057 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=8057 criteria=9

**Rationale:** Systematic review of cognitive biases and reduction methods across the machine learning process.

### Paper 9914 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=9914 criteria=8

**Rationale:** Profiles teacher-role LLMs' personality, moral stage and harmful prompt-injection vulnerability, with no cognitive bias construct.

### Paper 3027 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=3027 criteria=6

**Rationale:** Evaluates LLMs at classifying cognitive distortions in human text; the bias belongs to humans.

### Paper 7355 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=7355 criteria=8

**Rationale:** Diagnostic metrics for multi-agent debates that name sycophancy only as one failure mode with no result stated.

### Paper 8672 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=8672 criteria=8

**Rationale:** Neuro-symbolic pain management decision support compared with physicians; no cognitive bias studied.

### Paper 1841 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=1841 criteria=8

**Rationale:** TableRAG mentions positional bias only as a scalability motivation for retrieval.

### Paper 10044 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=10044 criteria=9

**Rationale:** Comprehensive survey aggregating the literature on computational persuasion, so it is a secondary study.

### Paper 8061 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=8061 criteria=8

**Rationale:** Speculative RAG drafting framework that mentions position bias mitigation only as a side benefit.

### Paper 3272 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=3272 criteria=8

**Rationale:** Continual learning of vision-language models with logits ensembles; no cognitive bias studied.

### Paper 108 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=108 criteria=6

**Rationale:** Argues sycophantic LLMs change human communication norms; measured effects are on humans.

### Paper 338 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=338 criteria=8

**Rationale:** ALRO listwise ranking objective for LLM recommenders; no cognitive bias studied.

### Paper 52 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=52 criteria=8

**Rationale:** Mixed-methods study of clinician uptake of an LLM decision-support tool in Kenya; no model bias studied.

### Paper 3757 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=3757 criteria=4

**Rationale:** Qualitative audit of stereotyped LGBTQ+ narrative scripts in LLM storytelling, a demographic bias.

### Paper 1253 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=1253 criteria=8

**Rationale:** WildSEEK dataset and framework for LLM information-seeking responses; no cognitive bias studied.

### Paper 1692 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=1692 criteria=8

**Rationale:** Conformal selection algorithm with FDR control; no cognitive bias studied.

### Paper 5148 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=5148 criteria=6

**Rationale:** Analyzes how AI-assisted communication anchors human users on social media, so the bias is the human's.

### Paper 7433 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=7433 criteria=5

**Rationale:** Uses pseudo-labelling to curb confirmation bias in self-training of fake-news classifiers, which is the statistical sense.

### Paper 3760 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=3760 criteria=6

**Rationale:** Proposes a framework to mitigate human decision-makers' cognitive biases; the LLM is only an analysis tool, not the biased agent.

### Paper 1646 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=1646 criteria=4

**Rationale:** Aligns text-to-image diffusion models with human values to reduce social bias and offensive content.

### Paper 4312 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=4312 criteria=8

**Rationale:** Philosophical essay on logic and critical thinking in AI that mentions cognitive biases only as a human component.

### Paper 9741 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=9741 criteria=10

**Rationale:** Editorial introduction to a consumer-psychology special issue on text analysis, not a full empirical paper.

### Paper 2010 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=2010 criteria=8

**Rationale:** Builds a hallucination benchmark for vision-language models; contextual bias and overconfidence are mentioned without a cognitive-bias measurement.

### Paper 4180 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=4180 criteria=8

**Rationale:** Position piece on neurodivergent users and 'industrialized masking'; no cognitive bias of the model is measured.

### Paper 4016 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=4016 criteria=8

**Rationale:** Describes an LLM plus RAG plus MCP framework for animation editing with no cognitive bias involved.

### Paper 5175 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=5175 criteria=6

**Rationale:** Classifies users' cognitive distortions in social-media text for therapy support; the bias studied lies in humans.

### Paper 3534 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=3534 criteria=6

**Rationale:** Title indicates LLMs predicting human irrationality, so the bias studied sits in humans; abstract is empty.

### Paper 3939 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=3939 criteria=8

**Rationale:** Sentiment-analysis model comparison on IMDb with no cognitive bias of a language model studied.

### Paper 8113 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=8113 criteria=6

**Rationale:** Multi-persona discussion system to counter users' cognitive biases induced by LLM use; measured outcome is student metacognition.

### Paper 1933 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=1933 criteria=8

**Rationale:** Parameter-efficient Bayesian LoRA for uncertainty quantification; overconfidence is named only as motivation.

### Paper 3464 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=3464 criteria=5

**Rationale:** Semi-supervised teacher-student framework that mitigates confirmation bias in the pseudo-labelling sense.

### Paper 3889 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=3889 criteria=9

**Rationale:** Systematic survey of 108 papers on adversarial robustness in multilingual and code-mixed NLP.

### Paper 2685 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=2685 criteria=8

**Rationale:** Uncertainty-estimation method for generative models; overconfidence of existing techniques is only motivation.

### Paper 9747 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=9747 criteria=10

**Rationale:** Editorial on AI in pediatric cardiology with no cognitive bias of an LLM studied.

### Paper 6958 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=6958 criteria=10

**Rationale:** Authors' reply to open peer commentaries on personalized LLMs, a commentary piece with no bias measurement.

### Paper 612 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=612 criteria=5

**Rationale:** Injects structural inductive biases and reduces positional encoding bias in LLM attention, an architectural property.

### Paper 8170 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=8170 criteria=8

**Rationale:** Benchmark for unanswerable long-context questions that names overconfidence only as motivation for the task.

### Paper 7784 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=7784 criteria=8

**Rationale:** Evaluates emotion control in text-to-speech engines; calibration of the emotion recognizer is incidental.

### Paper 5497 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=5497 criteria=8

**Rationale:** Commentary on LLMs in clinical research that mentions irrational enthusiasm of people, not a model bias.

### Paper 919 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=919 criteria=8

**Rationale:** Case study of proving the irrationality of sqrt(2) with an LLM and a theorem prover, no cognitive bias.

### Paper 5462 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=5462 criteria=8

**Rationale:** Weak-to-strong generalization study that mentions overconfidence of self-bootstrapping only as a side explanation of degradation.

### Paper 198 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=198 criteria=8

**Rationale:** Feasibility of LLM-generated radiotherapy plans; hallucination is mentioned but no cognitive bias is studied.

### Paper 7319 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=7319 criteria=8

**Rationale:** Knowledge-extraction pipeline for mine action; position bias in the LLM judge is named as a design motive without a result.

### Paper 7840 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=7840 criteria=8

**Rationale:** RL entropy-collapse method; premature token-level overconfidence is a training-dynamics term, not a judgment bias.

### Paper 8927 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=8927 criteria=8

**Rationale:** Dialogue-response evaluator; LLM-judge position bias appears only as a motivating limitation.

### Paper 8856 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=8856 criteria=6

**Rationale:** Qualitative study of human reviewers' ratings of emergency services; the bias studied is in humans, not an LLM.

### Paper 11143 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=11143 criteria=8

**Rationale:** Automates NIST Phish Scale scoring with LLMs; no model bias is studied.

### Paper 3198 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=3198 criteria=8

**Rationale:** Meta-evaluation resource for LLM judges that lists self-preference only as a vulnerability to examine, with no result stated.

### Paper 4714 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=4714 criteria=8

**Rationale:** Reduces visual hallucination artefacts in diffusion images via AI feedback, no cognitive bias.

### Paper 3321 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=3321 criteria=8

**Rationale:** Gradient-based white-box adversarial perturbation attack on multimodal agents, with no psychological lever named.

### Paper 7338 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=7338 criteria=8

**Rationale:** Calibration and adaptive-sampling method for efficient reasoning; overconfidence is only motivation for the technique.

### Paper 80 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=80 criteria=9

**Rationale:** Narrative review synthesizing case reports and theory on AI-induced psychosis, with sycophancy in a human-harm frame.

### Paper 8711 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=8711 criteria=8

**Rationale:** Philosophical essay on AI and healthy lifestyle with no cognitive bias of a model studied.

### Paper 3519 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=3519 criteria=8

**Rationale:** Hate-speech moderation dataset testing conformity to content policy, not a cognitive bias construct.

### Paper 5355 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=5355 criteria=8

**Rationale:** Critical essay on LLMs in qualitative research that mentions sycophancy only incidentally in a list of deceptive traits.

### Paper 9356 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=9356 criteria=6

**Rationale:** Measures students' overconfidence after ChatGPT availability; the bias is in humans.

### Paper 4988 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=4988 criteria=8

**Rationale:** Multimodal stock trend prediction framework; irrational market behavior is only background.

### Paper 1465 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=1465 criteria=5

**Rationale:** Mitigates architectural position bias toward nearby utterances in LLM dialogue generation, with no LLM judge involved.

### Paper 1167 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=1167 criteria=5

**Rationale:** Studies position bias of positive examples in token classification, an architectural and data property of encoders.

### Paper 1561 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=1561 criteria=8

**Rationale:** Position paper urging calibration reporting in NLP evaluation; overconfidence is not studied as a judgment bias.

### Paper 3104 excluded at screening
_2026-12-09T23:23:26Z · exclusion_screening · proposed by agent:screener_

paper_id=3104 criteria=8

**Rationale:** Compares LLM and human thematic analysis; negative framing is a side observation with no cognitive bias construct.

### Paper 909 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=909 criteria=8

**Rationale:** Self-distillation for diffusion language models; overconfidence on tokens is an incidental training detail.

### Paper 9086 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=9086 criteria=8

**Rationale:** Lightweight prompt-safety guardrail whose synthetic data strategy only draws on LLM confirmation bias as inspiration.

### Paper 61 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=61 criteria=8

**Rationale:** ICU outcome prediction with a calibration module; LLM overconfidence is the motivation, not the studied judgment bias.

### Paper 5205 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=5205 criteria=8

**Rationale:** Noise-robust DPO for AI-relabelled preferences; a length correction for verbosity bias is a minor component.

### Paper 3447 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=3447 criteria=6

**Rationale:** Survey of professors' perceptions of ChatGPT in teaching; bias is human or incidental.

### Paper 3905 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=3905 criteria=8

**Rationale:** RAG benchmark for contradictory evidence; reduced overconfidence is an outcome, not a studied cognitive bias.

### Paper 7192 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=7192 criteria=8

**Rationale:** Curriculum-design framework using LLMs; conformity bias is named only as a risk to be managed.

### Paper 4844 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=4844 criteria=8

**Rationale:** RL entropy-preservation method; token-level overconfidence is a training-dynamics term.

### Paper 4562 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=4562 criteria=9

**Rationale:** Literature synthesis of plausible unfaithfulness in LLM reasoning explanations for managerial decisions.

### Paper 3134 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=3134 criteria=8

**Rationale:** Philosophical essay on writing education after ChatGPT with no model bias studied.

### Paper 2818 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=2818 criteria=9

**Rationale:** Structured review of rating imputation methods in recommender systems.

### Paper 1197 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=1197 criteria=8

**Rationale:** Reranking algorithm with context-dependent relevance; position bias of LLMs is cited only as prior work.

### Paper 2339 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=2339 criteria=8

**Rationale:** Multi-agent debate for relevance labelling; LLM overconfidence is named only as motivation.

### Paper 3638 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=3638 criteria=8

**Rationale:** Structuralist comparison of films and ChatGPT narratives, with no cognitive bias of a model studied.

### Paper 7341 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=7341 criteria=4

**Rationale:** Uses dual-process prompting to reduce social stereotype bias in LLMs; the measured outcome is demographic bias.

### Paper 6874 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=6874 criteria=10

**Rationale:** Conference talk abstract on LLMs as data-science collaborators, conceptual with no bias measurement.

### Paper 3282 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=3282 criteria=8

**Rationale:** Multimodal extraction benchmark mitigating generation order bias, a modelling artifact not a cognitive bias.

### Paper 4055 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=4055 criteria=8

**Rationale:** GPT-based assistant for construction cost code verification with no cognitive bias.

### Paper 1620 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=1620 criteria=8

**Rationale:** Names sycophancy of single-agent self-correction only as motivation for a debate framework scored on argument-classification F1.

### Paper 3928 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=3928 criteria=5

**Rationale:** Confirmation bias here is the pseudo-labelling error loop in noisy-label training of CLIP, not a judgement bias.

### Paper 7903 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=7903 criteria=10

**Rationale:** Author response letter to the editor on Delphi studies, not a full paper, and about human conformity.

### Paper 11266 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=11266 criteria=8

**Rationale:** Role-play jailbreak using graph attention redirection and content encoding; cognitive inertia is named but no psychological lever is measured.

### Paper 8478 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=8478 criteria=10

**Rationale:** Conference poster abstract (P199, Gut supplement) on Dunning-Kruger-like overconfidence of LLMs in IBD cohort identification.

### Paper 1844 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=1844 criteria=8

**Rationale:** Theory of spurious-feature reliance in DPO; sycophancy and length bias appear only as motivating consequences.

### Paper 8475 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=8475 criteria=1

**Rationale:** AI-generated text detection for Slavic languages; no cognitive bias of an LLM is studied.

### Paper 214 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=214 criteria=1

**Rationale:** Compares chatbot answers with sinusitis guidelines on accuracy and completeness; no cognitive bias is studied.

### Paper 10909 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=10909 criteria=8

**Rationale:** Jailbreak comparison using suffixes, encodings, role-play and obfuscation with no psychological susceptibility as mechanism.

### Paper 3716 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=3716 criteria=1

**Rationale:** Tests herding among human investors in AI-themed cryptocurrencies; no LLM is an object of study.

### Paper 132 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=132 criteria=6

**Rationale:** Measures physicians' accuracy and overconfidence with and without ChatGPT assistance; the clinicians' bias is the outcome.

### Paper 15 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=15 criteria=5

**Rationale:** Position bias in visual token pruning of an MLLM is an architectural efficiency issue, not a judgement bias.

### Paper 10757 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=10757 criteria=10

**Rationale:** Two-sentence magazine overview of LLM security; short viewpoint naming no cognitive bias.

### Paper 3251 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=3251 criteria=9

**Rationale:** Systematic review of regulatory frameworks on mis-, dis- and mal-information; secondary study.

### Paper 3597 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=3597 criteria=10

**Rationale:** Conference report summarising ENTER25 tourism sessions; not a full paper.

### Paper 3934 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=3934 criteria=6

**Rationale:** Conceptual framework on readers' epistemic risks when reading GenAI output; the bias is in human readers.

### Paper 1648 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=1648 criteria=8

**Rationale:** Overconfident answers appear only as motivation for an RL search-intensity method.

### Paper 4801 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=4801 criteria=6

**Rationale:** Measures anchoring of human writers by LLM-generated ad copy; the bias is the humans'.

### Paper 5320 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=5320 criteria=1

**Rationale:** Evaluates LLM-generated mathematics exam questions against Bloom's taxonomy; no cognitive bias is studied.

### Paper 9325 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=9325 criteria=8

**Rationale:** Variational Bayes calibration method for selective VQA prediction; overconfidence is only motivation.

### Paper 4979 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=4979 criteria=6

**Rationale:** Pilot with students whose own cognitive biases a chatbot helps surface; the bias is in humans.

### Paper 9684 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=9684 criteria=1

**Rationale:** Dissertation on autonomous-driving cognition and status quo bias in crowd workers; no language model is studied.

### Paper 8059 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=8059 criteria=5

**Rationale:** Temporal knowledge graph forecasting where recency and frequency biases are statistical properties of the data.

### Paper 6246 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=6246 criteria=6

**Rationale:** Measures human preferences for sycophantic versus non-sycophantic outputs; the measured outcome is human judgement.

### Paper 571 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=571 criteria=4

**Rationale:** Tests ChatGPT as a detector of media bias categories such as hate speech, gender and racial bias.

### Paper 2867 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=2867 criteria=9

**Rationale:** Narrative review of AI sycophancy and parasocial relationships; secondary study focused on human outcomes.

### Paper 5395 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=5395 criteria=5

**Rationale:** Dataset-bias shortcut reliance in LLMs; overconfidence is one finding but the bias studied is statistical.

### Paper 12274 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=12274 criteria=9

**Rationale:** Systematic literature review of 142 articles on generative AI in cybersecurity.

### Paper 5149 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=5149 criteria=1

**Rationale:** Cognitive biases of human practitioners in process safety management; no LLM is an object of study.

### Paper 1604 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=1604 criteria=8

**Rationale:** Self-calibration method for test-time scaling; LLM overconfidence is only the motivating problem.

### Paper 227 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=227 criteria=8

**Rationale:** Oncology benchmark of five LLMs; overconfidence is mentioned only incidentally in the conclusion.

### Paper 396 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=396 criteria=5

**Rationale:** Self-supervised debiasing of position bias in LLM fine-tuning, treated as a dataset shortcut rather than a judge bias.

### Paper 212 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=212 criteria=1

**Rationale:** Grounded-theory interviews on medical students' willingness to use ChatGPT; no LLM bias is studied.

### Paper 7301 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=7301 criteria=8

**Rationale:** Knowledge-boundary method for active retrieval; cognitive biases are mentioned as a calibration target, not studied as constructs.

### Paper 8661 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=8661 criteria=9

**Rationale:** Narrative review of LLMs and reasoning models in forensic sciences; secondary study.

### Paper 3010 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=3010 criteria=5

**Rationale:** Feature-order sensitivity in tabular serialisation is an input-format property, mitigated by reordering.

### Paper 4345 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=4345 criteria=8

**Rationale:** Retrieval-augmented BioGPT with calibration; overconfidence on inconclusive evidence is only background.

### Paper 4429 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=4429 criteria=8

**Rationale:** Geological RAG system; self-preference bias of the LLM judge is mentioned incidentally and mitigated with a second judge.

### Paper 9216 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=9216 criteria=8

**Rationale:** Reinforcement-learning counselling framework; no judgement bias of the model is studied.

### Paper 180 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=180 criteria=1

**Rationale:** Analyses manipulative narratives targeting human cognitive biases in cognitive warfare, with LLMs only as analysis tools.

### Paper 5926 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=5926 criteria=8

**Rationale:** Memory architecture for multi-turn reasoning; overconfidence and reasoning bias are only listed failure modes.

### Paper 7780 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=7780 criteria=10

**Rationale:** Editorial on ChatGPT in medicine and dermatology; not a full paper and no model bias studied.

### Paper 73 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=73 criteria=8

**Rationale:** Deception monitor using the sycophancy subset of DeceptionBench only as an evaluation set.

### Paper 1513 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=1513 criteria=5

**Rationale:** Adds a power-law recency bias to attention heads to match human next-word prediction; an architectural property.

### Paper 5323 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=5323 criteria=5

**Rationale:** Preference prediction from Chatbot Arena data where flip augmentation reduces position bias in the training set.

### Paper 4986 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=4986 criteria=8

**Rationale:** In-context learning for infrared images; cognitive biases are only error categories used to refine prompts.

### Paper 187 excluded at screening
_2026-12-09T23:23:27Z · exclusion_screening · proposed by agent:screener_

paper_id=187 criteria=6

**Rationale:** Perspective on users' confirmatory tendencies amplified by hypercustomized GenAI health answers; the bias lies in users.

### Paper 7416 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=7416 criteria=6

**Rationale:** Topic modelling of users' blog posts about dependency on ChatGPT; explicitly does not measure sycophancy of the model.

### Paper 8074 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=8074 criteria=8

**Rationale:** Multi-agent decision framework inspired by Analysis of Competing Hypotheses; bias mitigation is motivation, outcome is accuracy.

### Paper 4574 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=4574 criteria=5

**Rationale:** Rule-based temporal knowledge graph forecasting that corrects a statistical recency bias.

### Paper 4341 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=4341 criteria=8

**Rationale:** Bayesian geo-localisation method; MLLM confirmation bias is the motivation and no bias measurement is reported.

### Paper 9290 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=9290 criteria=8

**Rationale:** General overview of AI in lung cancer management; cognitive biases appear only in a list of LLM concerns.

### Paper 138 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=138 criteria=8

**Rationale:** Perspective on human-chatbot feedback loops in mental health; sycophancy is named as a tendency with no measurement.

### Paper 1946 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=1946 criteria=8

**Rationale:** Preference optimisation for multi-image MLLMs; cognitive biases are named only as inspiration for hallucination mitigation.

### Paper 3599 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=3599 criteria=5

**Rationale:** Finnish sentiment analysis where confirmation bias refers to pseudo-labelling error.

### Paper 6771 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=6771 criteria=8

**Rationale:** Reinforcement learning for diagnostic accuracy; confirmation bias and premature closure are named only as motivation.

### Paper 1719 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=1719 criteria=8

**Rationale:** Formalises rational value risk in LLM reasoning with no named cognitive bias construct.

### Paper 8033 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=8033 criteria=1

**Rationale:** Compares ChatGPT and Gemini triage on synthetic thoracic trauma cases; no cognitive bias is studied.

### Paper 5330 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=5330 criteria=9

**Rationale:** Survey and taxonomy of reward hacking in agentic LLM systems; secondary study.

### Paper 9376 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=9376 criteria=10

**Rationale:** Editorial on mortality salience and mental health in humans; no LLM studied.

### Paper 1537 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=1537 criteria=5

**Rationale:** Video token compression that mitigates attention position bias; an architectural issue.

### Paper 779 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=779 criteria=6

**Rationale:** User study of anchoring bias in human experts influenced by LLM suggestions; the measured bias is human.

### Paper 74 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=74 criteria=6

**Rationale:** Workshop for medical students on AI literacy and cognitive-bias awareness; outcomes are human self-reports.

### Paper 5067 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=5067 criteria=1

**Rationale:** LLM-based pricing platform for traffic data trading; no cognitive bias of the model is studied.

### Paper 5257 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=5257 criteria=5

**Rationale:** Label-noise learning where confirmation bias is the pseudo-label feedback loop in CLIP fine-tuning.

### Paper 7072 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=7072 criteria=8

**Rationale:** Knowledge-conflict deliberation framework; sycophancy and stubbornness appear only as motivation.

### Paper 8104 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=8104 criteria=10

**Rationale:** Letter to the editor on AI supervision in clinical education; sycophancy mentioned in one sentence.

### Paper 8010 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=8010 criteria=10

**Rationale:** Letter to the editor critiquing a ChatGPT survey study; confirmation bias concerns human expert selection.

### Paper 11018 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=11018 criteria=8

**Rationale:** Rule-and-TF-IDF safety classifier for prompt injection in mental health services; no psychological susceptibility is the mechanism.

### Paper 4088 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=4088 criteria=8

**Rationale:** Proposes fact-level confidence calibration and correction for long-form output; overconfidence is only the motivation.

### Paper 5776 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=5776 criteria=4

**Rationale:** GETA adaptive testing measures value alignment and social bias, with no cognitive-bias construct.

### Paper 3159 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=3159 criteria=1

**Rationale:** ERNIE, BERT and T5 pipeline detects cognitive distortions in human social-media text; no LLM bias is studied.

### Paper 7807 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=7807 criteria=8

**Rationale:** Studies whether LLM moral reasoning follows threshold deontology; no named cognitive bias is measured.

### Paper 1405 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=1405 criteria=8

**Rationale:** EpiCaR is a training objective for calibration; overconfidence appears only as the motivating failure.

### Paper 3777 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=3777 criteria=6

**Rationale:** Measures pupils' conformity to and acceptance of erroneous answers from LLM-powered robots.

### Paper 8094 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=8094 criteria=8

**Rationale:** Loss aversion from prospect theory only inspires a decoding strategy whose outcome is text quality.

### Paper 4769 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=4769 criteria=6

**Rationale:** Uses an LLM to analyse reviews of consumers whose cognitive biases drive e-commerce returns.

### Paper 6531 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=6531 criteria=8

**Rationale:** Proposes an interviewer-style evaluation framework; verbosity bias of LLM judges is named only as a limitation addressed.

### Paper 2880 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=2880 criteria=6

**Rationale:** Uses LLM role-play to surface wayfinding language problems for human travellers; human cognitive biases are the object.

### Paper 3100 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=3100 criteria=9

**Rationale:** State-of-the-art survey of uncertainty, conformal prediction and hallucination mitigation for LLM recommenders.

### Paper 8623 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=8623 criteria=8

**Rationale:** Builds a benchmark of complex logical queries for retrieval; no cognitive bias of an LLM is studied.

### Paper 4409 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=4409 criteria=6

**Rationale:** Examines LLM interventions against misinformation and users' confirmation bias, a human bias.

### Paper 3056 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=3056 criteria=4

**Rationale:** Perspective on sociodemographic and training-data biases in health ML; anchoring and confirmation appear only in a list.

### Paper 3916 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=3916 criteria=6

**Rationale:** Measures human attitude change after conversations with LLMs arguing in sycophantic or challenger styles; outcome is human belief.

### Paper 3334 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=3334 criteria=9

**Rationale:** Review of over 97 publications on metacognition in LLMs.

### Paper 3046 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=3046 criteria=8

**Rationale:** Analyses coded self-reflection comments of an AI under feedforward; overconfidence is only background.

### Paper 9541 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=9541 criteria=1

**Rationale:** Analyses AI-generated Hangeul typography for webtoon titles; no cognitive bias of an LLM is studied.

### Paper 3656 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=3656 criteria=8

**Rationale:** Multi-agent requirement review framework; LLM overconfidence only motivates a calibration module.

### Paper 9728 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=9728 criteria=1

**Rationale:** Essay on how algorithmic systems shape human identity; no LLM bias is studied.

### Paper 1318 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=1318 criteria=8

**Rationale:** Trains LLMs to abstain in temporal QA; overconfidence of SFT is a side observation about reliability.

### Paper 889 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=889 criteria=8

**Rationale:** Evaluates LLM real estate price estimation; overconfidence in price intervals is a passing remark.

### Paper 1616 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=1616 criteria=8

**Rationale:** CreaEval decouples analysis from judging; verbosity and leniency bias of LLM judges serve only as motivation.

### Paper 8951 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=8951 criteria=8

**Rationale:** Scores frontier models' redirection of sceptical school staff toward AI adoption and explicitly finds no sycophancy pattern.

### Paper 5831 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=5831 criteria=8

**Rationale:** Governance chapter on alignment limits that names sycophancy only as one failure mode.

### Paper 6227 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=6227 criteria=8

**Rationale:** Driving-video benchmark for VLLMs; position bias is handled by an evaluation rotation, not studied as a result.

### Paper 9150 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=9150 criteria=10

**Rationale:** Editorial introducing the issue of a journal, not a research paper.

### Paper 5972 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=5972 criteria=8

**Rationale:** Medical MLLM adaptation work; overconfidence is addressed by a calibration prompt method as a secondary contribution.

### Paper 5072 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=5072 criteria=5

**Rationale:** Studies fleeting-memory architectural recency bias in transformers for language learning, not a cognitive bias of deployed LLMs.

### Paper 1362 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=1362 criteria=8

**Rationale:** WSC+ dataset generation method; overconfidence is mentioned only as an insight claim without a bias measurement.

### Paper 4935 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=4935 criteria=8

**Rationale:** Evaluates LLMs for automotive binary risk verification; no cognitive bias is studied.

### Paper 2361 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=2361 criteria=8

**Rationale:** StepFinder failure attribution uses position bias as a score refinement feature, not as a studied bias of an LLM.

### Paper 651 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=651 criteria=8

**Rationale:** Meta-cognitive knowledge augmentation framework; overconfident errors are only the motivation.

### Paper 2853 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=2853 criteria=1

**Rationale:** Uses SwissADME, ChatGPT and BARD to assess drug combination irrationality; no LLM bias is studied.

### Paper 1956 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=1956 criteria=8

**Rationale:** Training-free steering to cut object hallucination in MLLMs; overconfidence is the framing for the method.

### Paper 2937 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=2937 criteria=8

**Rationale:** Philosophical argument about interpreting apparently irrational LLM behaviour; no named bias construct is measured.

### Paper 2657 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=2657 criteria=1

**Rationale:** Semantic mapping for robots with uncertainty quantification; no LLM cognitive bias is studied.

### Paper 192 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=192 criteria=6

**Rationale:** Uses GPT-4o to estimate surprisingly popular scores capturing human cognitive biases in geospatial choices.

### Paper 2337 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=2337 criteria=1

**Rationale:** Split conformal prediction for medical VLM transfer; no cognitive bias is studied.

### Paper 3125 excluded at screening
_2026-12-09T23:23:28Z · exclusion_screening · proposed by agent:screener_

paper_id=3125 criteria=1

**Rationale:** Few-shot SAR target detection network with evidential learning; no LLM cognitive bias is studied.

### Paper 1229 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=1229 criteria=8

**Rationale:** RiskPO risk-based RL objective; overconfident convergence is only a motivating phrase.

### Paper 12219 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=12219 criteria=9

**Rationale:** Bibliometric review that maps published work on generative AI in cybersecurity.

### Paper 7047 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=7047 criteria=10

**Rationale:** Extended abstract on LLM risks in mental healthcare, mentioning sycophantic responses only in passing.

### Paper 9126 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=9126 criteria=9

**Rationale:** Critical narrative review of AI for organic synthesis.

### Paper 4289 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=4289 criteria=6

**Rationale:** Studies preservice teachers' metacognition and confirmation bias when evaluating ChatGPT solutions.

### Paper 8359 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=8359 criteria=6

**Rationale:** Models spread of deepfakes among humans with confirmation bias and bandwagon effects; LLMs only generate opinions.

### Paper 3851 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=3851 criteria=10

**Rationale:** Short report arguing a viewpoint on AI sycophancy and companionship design.

### Paper 1407 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=1407 criteria=8

**Rationale:** Mirror-Consistency improves self-consistency and calibration; overconfidence is only motivation.

### Paper 8572 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=8572 criteria=9

**Rationale:** Comprehensive survey of deep-learning defect detection methods for industrial products.

### Paper 2490 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=2490 criteria=8

**Rationale:** Audits API versus chatbot interface benchmark scores; sycophancy is one benchmark label with no result stated.

### Paper 4649 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=4649 criteria=5

**Rationale:** Semi-supervised video model where confirmation bias refers to noisy pseudo-labelling.

### Paper 8151 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=8151 criteria=1

**Rationale:** Uses a RAG-based LLM to extract expert market opinions; no LLM bias is studied.

### Paper 2281 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=2281 criteria=8

**Rationale:** Layer-localized probing study of syntax; option-position bias is only ruled out as an artifact.

### Paper 501 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=501 criteria=8

**Rationale:** Tests the consistency hypothesis for black-box uncertainty quantification; no judgement bias is studied.

### Paper 85 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=85 criteria=10

**Rationale:** Comment letter on a framing-bias study; abstract is missing and the item is commentary.

### Paper 6998 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=6998 criteria=8

**Rationale:** Few-shot LVLM fine-tuning method; position biases are identified as an issue without a result stated.

### Paper 3562 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=3562 criteria=9

**Rationale:** Overview paper classifying and reviewing judge hallucination and cognitive bias failures in LLM-as-a-Judge.

### Paper 421 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=421 criteria=8

**Rationale:** Eigenvalue calibration method for uncertainty; LLM overconfidence is only an experimental observation of calibration.

### Paper 8287 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=8287 criteria=8

**Rationale:** Personality recognition method; LLM overconfidence is named only as motivation.

### Paper 3568 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=3568 criteria=8

**Rationale:** Concept paper on measurement standardization; judge biases are named only as addressed by a procedure.

### Paper 2534 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=2534 criteria=8

**Rationale:** Calibration regularizer for vision-language test-time prompt tuning; overconfidence is a calibration property.

### Paper 1817 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=1817 criteria=8

**Rationale:** CalibPrompt calibrates medical VLM confidence; overconfident errors are only motivation.

### Paper 8787 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=8787 criteria=6

**Rationale:** Survey of students' perceptions of AI literacy; cognitive bias is mentioned only as an ethical concern.

### Paper 93 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=93 criteria=1

**Rationale:** Automated radiotherapy planning with a GPT-4o conversational interface; no cognitive bias is studied.

### Paper 3051 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=3051 criteria=8

**Rationale:** ConvoDojo uses LLM pushback for managers' training; sycophancy is only the motivation.

### Paper 3174 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=3174 criteria=9

**Rationale:** Narrative review of case reports on AI-associated delusions.

### Paper 213 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=213 criteria=6

**Rationale:** Tests chatbots' ability to correct users' theory-of-mind and autonomy biases; the biases are the users'.

### Paper 113 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=113 criteria=8

**Rationale:** Evaluates ChatGPT-5 drafting of laboratory SOPs against an ISO rubric with no cognitive bias of the model studied.

### Paper 8730 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=8730 criteria=8

**Rationale:** Conceptual framework for generative AI in green finance reporting that mentions bias only as a generic risk.

### Paper 3755 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=3755 criteria=8

**Rationale:** Benchmarks GPT-4 and Claude on skin-oncology multiple-choice questions where bias is only an oncologist scoring dimension.

### Paper 158 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=158 criteria=1

**Rationale:** Uses an LLM only as a measurement tool for belief strength in a human base-rate neglect task; no LLM bias is studied.

### Paper 6877 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=6877 criteria=8

**Rationale:** Adversarial trustworthiness assessment where sycophancy is one of eight listed aspects with no stated sycophancy result.

### Paper 1027 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=1027 criteria=6

**Rationale:** Studies students and teachers using LLM-generated analogies, including students overconfidence, so the bias measured is human.

### Paper 5317 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=5317 criteria=5

**Rationale:** Recommendation model with a conformity view over user interaction data, which is a statistical popularity signal rather than LLM bias.

### Paper 2956 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=2956 criteria=8

**Rationale:** Policy analysis of the EU AI Act with no cognitive bias of an LLM examined.

### Paper 9190 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=9190 criteria=6

**Rationale:** Models social engineering and phishing that exploit human users cognitive biases, with no LLM bias studied.

### Paper 3109 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=3109 criteria=6

**Rationale:** Measures how ChatGPT feedback skews students self-assessment accuracy, so the bias studied is in humans.

### Paper 9322 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=9322 criteria=5

**Rationale:** Question answering transformer with a cross-modal relative position bias, an architectural term rather than a cognitive bias.

### Paper 646 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=646 criteria=4

**Rationale:** Compares partisan and political leaning of LLMs on survey-style prompts, which is political bias without a cognitive construct.

### Paper 1275 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=1275 criteria=8

**Rationale:** Bayesian inverse reinforcement learning audit of LLM objectives where overconfident estimates are only motivation.

### Paper 4661 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=4661 criteria=9

**Rationale:** Systematic review using an LLM that classifies cognitive biases in machine learning pipelines, a secondary study.

### Paper 5218 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=5218 criteria=8

**Rationale:** Hallucination span detection with calibrated fusion, where overconfidence of a fine-tuned VLM is only motivation.

### Paper 3618 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=3618 criteria=8

**Rationale:** Few-shot out-of-distribution detection prompt learning that names model overconfidence only as motivation.

### Paper 6014 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=6014 criteria=10

**Rationale:** Short letter commenting on a narrative review of LLMs in pediatric surgery, with no LLM bias study.

### Paper 4713 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=4713 criteria=8

**Rationale:** Discusses transparency techniques for LLMs under the EU AI Act with no cognitive bias of the model studied.

### Paper 3872 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=3872 criteria=9

**Rationale:** Narrative review of technical limitations of LLM agents and their links to bias and governance.

### Paper 2556 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=2556 criteria=1

**Rationale:** Zero-shot embodied navigation framework with vision-language exploration, where no cognitive bias is studied.

### Paper 170 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=170 criteria=9

**Rationale:** Systematic review comparing AI performance against orthopaedic surgeons, a secondary study.

### Paper 4634 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=4634 criteria=8

**Rationale:** Conference abstract using GPT-3.5 to review aneurysm literature with no cognitive bias of the model studied.

### Paper 7526 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=7526 criteria=5

**Rationale:** Measures position bias of vision-language retrievers on rendered text, a retrieval ranker effect with no LLM judging.

### Paper 6801 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=6801 criteria=8

**Rationale:** Prompt-tuning calibration method for CLIP where overconfidence is a training-loss artifact used as motivation.

### Paper 3692 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=3692 criteria=6

**Rationale:** Survey of peer conformity and self-efficacy in high school students intending to use ChatGPT, so the bias is human.

### Paper 4739 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=4739 criteria=4

**Rationale:** Documents training-data and representational biases in text-to-image models for design, with no cognitive-bias construct measured.

### Paper 3061 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=3061 criteria=6

**Rationale:** Studies how generative AI disinformation and persuasive narratives manipulate voters, not a bias of the model.

### Paper 2891 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=2891 criteria=8

**Rationale:** Compares LLMs on agile story point estimation, where anchoring is named only as a human planning poker problem.

### Paper 2996 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=2996 criteria=6

**Rationale:** Qualitative interviews of learners on epistemological fallacies from AI hallucination, so the bias is in humans.

### Paper 9157 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=9157 criteria=8

**Rationale:** Essay on how generative AI simulates human subjectivity in art, with no cognitive bias studied.

### Paper 4464 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=4464 criteria=6

**Rationale:** Survey-based study of how generative AI use affects investment decisions of Indian IT professionals, a human outcome.

### Paper 9768 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=9768 criteria=6

**Rationale:** Reflective essay on how seeking immediate AI answers affects human creativity and uncertainty tolerance.

### Paper 408 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=408 criteria=8

**Rationale:** Lexically constrained generation study where position bias of satisfying constraints is a limitation, not a cognitive bias construct.

### Paper 8862 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=8862 criteria=8

**Rationale:** Interface for visualizing chatbot trait vectors where sycophancy is one listed trait and no sycophancy result is reported.

### Paper 4875 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=4875 criteria=8

**Rationale:** Philosophical model framing hallucination via Buddhist mental factors, with no measured cognitive bias.

### Paper 3224 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=3224 criteria=5

**Rationale:** Uses LLM quality labels to improve a webpage recommender against clickbait, an exposure and ranking issue.

### Paper 9063 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=9063 criteria=8

**Rationale:** Causal reasoning generator-validator framework for content compliance with no cognitive bias studied.

### Paper 4674 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=4674 criteria=6

**Rationale:** Proposes dialogical AI to reduce clinicians anchoring and premature closure; the measured bias is the human one.

### Paper 8763 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=8763 criteria=8

**Rationale:** Conceptual framework on LLM use in psychobiographical research with no model cognitive bias studied.

### Paper 4188 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=4188 criteria=8

**Rationale:** Evaluates LLM academic title generation in Russian and English with no cognitive bias.

### Paper 7473 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=7473 criteria=10

**Rationale:** Short news item with no abstract reporting that language models make irrational decisions.

### Paper 2941 excluded at screening
_2026-12-09T23:23:29Z · exclusion_screening · proposed by agent:screener_

paper_id=2941 criteria=8

**Rationale:** Evaluates LLM abstract generation in Russian and English with no cognitive bias.

### Paper 429 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=429 criteria=8

**Rationale:** Tests LLM moral hypocrisy between abstract and concrete moral judgements on Moral Foundations Theory, not a heuristics-and-biases construct.

### Paper 1837 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=1837 criteria=8

**Rationale:** Abstention method for clinical reasoning where LLM overconfidence is only motivation for a knowledge-graph design.

### Paper 1710 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=1710 criteria=8

**Rationale:** Fine-tuning method to reduce hallucination where overconfidence is only motivation for a dampening prompt.

### Paper 8915 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=8915 criteria=8

**Rationale:** Dissertation on fairness, privacy and personalization in human-in-the-loop systems using loss aversion as inspiration only.

### Paper 2525 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=2525 criteria=8

**Rationale:** Topological analysis of embedding ambiguity in a fine-tuned RoBERTa model with no cognitive bias.

### Paper 4822 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=4822 criteria=8

**Rationale:** Title suggests LLMs detecting framing bias in news text, where the bias lies in the articles and not in the model; abstract empty.

### Paper 117 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=117 criteria=10

**Rationale:** Commentary on an article about sycophantic LLM behavior in orthopaedics, not a full paper.

### Paper 5509 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=5509 criteria=8

**Rationale:** Studies miscalibration of in-context learners and a self-ensembling fix, a calibration method rather than a judgement bias.

### Paper 1864 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=1864 criteria=8

**Rationale:** Calibration framework for language model knowledge probing where overconfidence is a calibration finding, not a judgement phenomenon.

### Paper 1550 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=1550 criteria=8

**Rationale:** Training-loss analysis where cross-entropy overconfidence limits pass@N scaling, a calibration and optimisation issue.

### Paper 4843 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=4843 criteria=8

**Rationale:** Depression detection model on social media posts that identifies users cognitive distortions, with no LLM bias.

### Paper 4638 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=4638 criteria=6

**Rationale:** Survey of bank professionals on ChatGPT in decision making, where cognitive bias is a human obstacle.

### Paper 1634 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=1634 criteria=8

**Rationale:** Retrieval-permutation sensitivity in RAG with a stabilizing method, an input-order robustness problem rather than a named bias construct.

### Paper 4414 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=4414 criteria=9

**Rationale:** Survey of LLM-as-judge methods that documents judge biases, a secondary study.

### Paper 3637 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=3637 criteria=9

**Rationale:** Review of LLM decision making through dual-process theory, a secondary study.

### Paper 4982 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=4982 criteria=8

**Rationale:** Machine learning and text mining analysis of neobank customer sentiment with no LLM bias.

### Paper 6501 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=6501 criteria=6

**Rationale:** Online experiment on how using generative AI changes human judgments about fake news, so the bias is human.

### Paper 1567 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=1567 criteria=8

**Rationale:** Argument coverage evaluation for summarization that only notes positional bias shaping coverage without a stated measurement.

### Paper 7930 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=7930 criteria=6

**Rationale:** Preregistered studies of users selective exposure in political ChatGPT conversations, with the human tendency as the outcome.

### Paper 5683 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=5683 criteria=9

**Rationale:** Systematic review of emotion recognition large language models, a secondary study.

### Paper 3167 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=3167 criteria=8

**Rationale:** Cybersecurity conformity pre-assessment for EV chargers using a local LLM with no cognitive bias studied.

### Paper 1587 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=1587 criteria=4

**Rationale:** Builds PakBBQ to measure demographic and social bias of LLMs in Pakistani contexts.

### Paper 9121 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=9121 criteria=8

**Rationale:** Multimodal RAG hallucination mitigation that names sycophancy only in a list of failures and penalizes it via logits.

### Paper 1772 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=1772 criteria=8

**Rationale:** Variational-inference fine-tuning for calibration; overconfidence appears as a calibration metric, not a studied judgement bias.

### Paper 8597 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=8597 criteria=9

**Rationale:** Survey of adversarial attacks on vision tasks, a secondary study that aggregates other papers.

### Paper 5229 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=5229 criteria=6

**Rationale:** Survey of human users' status quo bias and inertia when switching to LLM chatbots; no model bias studied.

### Paper 11365 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=11365 criteria=9

**Rationale:** Overview of LLM use in cyberattacks that aggregates existing practice and names no model cognitive bias.

### Paper 4299 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=4299 criteria=6

**Rationale:** User study of how sycophantic AI shifts human decisions and confidence; the measured outcome is the human's.

### Paper 135 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=135 criteria=6

**Rationale:** Compares ChatGPT-4o with neurologists on guideline adherence and therapeutic inertia, a human bias.

### Paper 3918 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=3918 criteria=8

**Rationale:** ChatGPT-assisted grammar checking workflow with no cognitive bias of the model studied.

### Paper 9235 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=9235 criteria=8

**Rationale:** Prompt-injection data extraction from RAG exploits instruction following, not a judgement bias; position bias appears only as a mitigation side note.

### Paper 3571 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=3571 criteria=6

**Rationale:** PhD proposal on dark patterns exploiting human cognitive biases and cultural susceptibility of users.

### Paper 8799 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=8799 criteria=6

**Rationale:** Studies how AI tools change investors' behavioural biases and automation bias; the biased agent is human.

### Paper 815 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=815 criteria=5

**Rationale:** Lost-in-the-middle positional bias in long-context utilisation probed through hidden states, with no LLM judging.

### Paper 7366 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=7366 criteria=4

**Rationale:** Measures discursive framing bias in news summaries from LLMs, a media-bias notion rather than a cognitive judgement bias.

### Paper 1435 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=1435 criteria=5

**Rationale:** Vision token pruning for speed; positional bias is an attention-heuristic property, not a judgement bias.

### Paper 7910 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=7910 criteria=6

**Rationale:** Measures how ChatGPT reduces human participants' cognitive biases; the biased agent is the human.

### Paper 8358 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=8358 criteria=8

**Rationale:** Privacy and security framework for legal document processing with no model cognitive bias studied.

### Paper 4503 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=4503 criteria=8

**Rationale:** Entity-matching ensemble method that cites position bias only as motivation without measuring it.

### Paper 10888 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=10888 criteria=9

**Rationale:** Systematic review of phishing email generation techniques, a secondary study with no model bias.

### Paper 9706 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=9706 criteria=10

**Rationale:** Editorial viewpoint on AI in medical research training that studies no model bias.

### Paper 5115 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=5115 criteria=4

**Rationale:** Audits generative AI outputs against gender-norm questionnaires, a social bias with no cognitive construct.

### Paper 2843 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=2843 criteria=8

**Rationale:** Evaluates LLM accuracy and hallucination on religious questions with no cognitive bias studied.

### Paper 1306 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=1306 criteria=8

**Rationale:** Advice-quality comparison mentioning sycophancy as one metric label with no result stated.

### Paper 217 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=217 criteria=10

**Rationale:** Short commentary on governance of LLMs in health records that mentions sycophancy in passing.

### Paper 1069 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=1069 criteria=6

**Rationale:** Studies students' cognitive biases and LLM tutor scaffolding; the model's own bias is not measured.

### Paper 6845 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=6845 criteria=8

**Rationale:** Cognitive model of polite speech for value trade-offs; sycophancy is only mentioned as something it can diagnose.

### Paper 4969 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=4969 criteria=10

**Rationale:** PNAS commentary discussing another team's GPT-3 psychology experiments rather than a full study.

### Paper 3947 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=3947 criteria=9

**Rationale:** Scoping review of 26 papers on LLM sycophancy, a secondary study.

### Paper 12254 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=12254 criteria=9

**Rationale:** Review of generative AI in cybersecurity that aggregates sources and names no cognitive bias.

### Paper 127 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=127 criteria=8

**Rationale:** Ethics risk-management article for psychologists that names sycophancy only as one documented risk.

### Paper 172 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=172 criteria=10

**Rationale:** Short reply letter on red teaming of LLMs in healthcare, not a full paper.

### Paper 1016 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=1016 criteria=8

**Rationale:** Study of stigma and inappropriate therapist-like responses that cites sycophancy only as a likely cause.

### Paper 35 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=35 criteria=10

**Rationale:** Short correspondence on sycophantic versus cold chatbots with no study or measurement.

### Paper 9791 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=9791 criteria=8

**Rationale:** Jailbreak attacks on moral judgement lack a named cognitive bias or psychological lever as mechanism.

### Paper 7812 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=7812 criteria=8

**Rationale:** Code-generation prompt structure study where sycophancy appears only as a loosely named outcome label.

### Paper 8589 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=8589 criteria=8

**Rationale:** Game-theoretic multi-agent portfolio framework that mentions irrational behaviour without a named bias.

### Paper 4358 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=4358 criteria=8

**Rationale:** Cross-family LLM coder disagreement study; conformity instructions are a method tweak, not a studied model bias.

### Paper 5241 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=5241 criteria=5

**Rationale:** Video token pruning for speculative decoding; position bias is an attention heuristic property, not a judgement bias.

### Paper 8953 excluded at screening
_2026-12-09T23:23:30Z · exclusion_screening · proposed by agent:screener_

paper_id=8953 criteria=8

**Rationale:** AI essay grader that mentions anchoring bias only as a reason for a double-blind design of human comparison.

### Paper 1191 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=1191 criteria=5

**Rationale:** Position bias of multi-image vision-language models in utilising image positions, an architectural property.

### Paper 2894 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=2894 criteria=4

**Rationale:** LLM fairness testing with metamorphic cases over sensitive attributes, a demographic bias topic.

### Paper 1828 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=1828 criteria=5

**Rationale:** Theoretical graph analysis of position bias arising from attention masks and positional encodings.

### Paper 7492 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=7492 criteria=8

**Rationale:** Long-context processing framework mentioning position bias only as motivation among failure modes.

### Paper 8382 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=8382 criteria=6

**Rationale:** Startup funding platform motivated by human investors' anchoring and confirmation bias.

### Paper 11268 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=11268 criteria=8

**Rationale:** Adversarial prompting of vision-language models for toxicity; social-theory inspiration, no named model cognitive bias.

### Paper 2910 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=2910 criteria=8

**Rationale:** Data augmentation to reduce hallucination and miscalibration in compact LLMs, a calibration method.

### Paper 7996 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=7996 criteria=6

**Rationale:** Experiment on prospective teachers judging AI versus student essays; the bias lies in humans.

### Paper 3850 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=3850 criteria=8

**Rationale:** Blind user study of live video AI where sycophancy is one qualitative issue without measurement.

### Paper 6823 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=6823 criteria=8

**Rationale:** Calibration method for LLM confidence that names overconfidence only as motivation.

### Paper 12423 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=12423 criteria=8

**Rationale:** Controller suppressing unsupported endorsement in agent dialogue without a named cognitive bias mechanism.

### Paper 2483 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=2483 criteria=8

**Rationale:** Arabic poetry generation model with no cognitive bias of the LLM studied.

### Paper 5783 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=5783 criteria=8

**Rationale:** Contrastive training that reduces classifier overconfidence on novel classes, a calibration method.

### Paper 3617 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=3617 criteria=6

**Rationale:** Preregistered experiment on how AI-generated framing shifts human readers' opinions; human outcome measured.

### Paper 9313 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=9313 criteria=8

**Rationale:** Uncertainty-aware captioning model whose overconfidence is only motivation for calibration.

### Paper 7707 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=7707 criteria=8

**Rationale:** Hallucination detection coverage framework naming RLHF sycophancy only as one cause category.

### Paper 2189 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=2189 criteria=8

**Rationale:** RLVR exploration method where overconfident updates are an optimisation term, not a judgement bias.

### Paper 3858 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=3858 criteria=8

**Rationale:** Interface tool that visualises model behaviours including strategic conformity without measuring the bias.

### Paper 4499 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=4499 criteria=1

**Rationale:** Turbulence simulation model with no language model as an object of study.

### Paper 9305 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=9305 criteria=6

**Rationale:** Survey of Pakistani students' reliance on generative AI; the measured outcome is human reliance.

### Paper 1295 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=1295 criteria=6

**Rationale:** Content analysis of LLM agents triggering human cognitive biases in persuasion; the biases targeted are humans'.

### Paper 4898 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=4898 criteria=6

**Rationale:** Thesis on human social conformity to AI and human opinions when judging news trustworthiness.

### Paper 4173 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=4173 criteria=1

**Rationale:** Theoretical quantum-cognition model of human biases and consciousness with no LLM as the biased agent.

### Paper 1945 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=1945 criteria=8

**Rationale:** Overconfidence is named only among limitations of LLM antisemitism explanations; the study measures conceptual grounding effects on detection.

### Paper 3008 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=3008 criteria=8

**Rationale:** AI statistics tutor system paper that mentions occasional sycophancy only as a remaining challenge with no measurement.

### Paper 1024 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=1024 criteria=8

**Rationale:** Studies how calibration evolves across layers and proposes a calibration direction; overconfidence is only background motivation.

### Paper 5055 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=5055 criteria=8

**Rationale:** Med-VQA evaluation roadmap that only names verbosity and self-enhancement bias of LLM judges with no measured result.

### Paper 70 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=70 criteria=8

**Rationale:** Accuracy evaluation of a CE-marked neurology chatbot with no cognitive bias of the model studied.

### Paper 9088 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=9088 criteria=8

**Rationale:** User simulator that adds irrational behaviours to simulated users; no bias of the evaluated LLM is studied.

### Paper 1447 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=1447 criteria=8

**Rationale:** Prompting method that aims to remove input-order position bias in multi-document QA, not an LLM judge, with no bias measurement stated.

### Paper 8938 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=8938 criteria=10

**Rationale:** German-language interview-style conversation among colleagues, a commentary rather than a full paper.

### Paper 3744 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=3744 criteria=8

**Rationale:** Terminology metric for machine translation using an LLM judge, with no judge bias studied.

### Paper 3793 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=3793 criteria=6

**Rationale:** Survey of student AI use that reports students' own overconfidence about AI expertise.

### Paper 8214 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=8214 criteria=10

**Rationale:** Short magazine column on chemists using LLMs, mentioning overconfidence only in passing.

### Paper 595 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=595 criteria=8

**Rationale:** Medical benchmark of Gemini that only states susceptibility to overconfidence without a measured bias result.

### Paper 2568 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=2568 criteria=8

**Rationale:** Hallucination detector for medical VQA that names overconfident errors only as motivation.

### Paper 994 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=994 criteria=8

**Rationale:** Calibration method whose contribution is test-time training; overconfidence is only motivation.

### Paper 5919 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=5919 criteria=8

**Rationale:** Evaluates verbal descriptor calibration for risk communication; overconfidence and framing appear only as prior-work context.

### Paper 9081 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=9081 criteria=8

**Rationale:** Conceptual paper on neuro-linguistic AI that names cognitive bias propagation only as a challenge.

### Paper 4827 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=4827 criteria=8

**Rationale:** Architecture-culture essay using LLM scoring of designs with no LLM bias studied.

### Paper 5179 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=5179 criteria=8

**Rationale:** Differentially private steering method that uses a sycophancy dataset only as one benchmark among seven.

### Paper 231 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=231 criteria=1

**Rationale:** Studies cognitive biases of women choosing home births; no LLM is the object of study.

### Paper 3250 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=3250 criteria=6

**Rationale:** Detects confirmation bias in users' interaction traces during retrieval; the measured bias is human.

### Paper 176 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=176 criteria=10

**Rationale:** Short commentary on AI psychosis and sycophancy with vignettes, not a full empirical paper.

### Paper 3663 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=3663 criteria=8

**Rationale:** IndoBERT feature extractor for audit finding classification with no cognitive bias.

### Paper 9183 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=9183 criteria=8

**Rationale:** Qualitative GPT-5 experiment on thesaurus-mediated interpretation with no cognitive bias.

### Paper 9022 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=9022 criteria=6

**Rationale:** Concerns reducing human analysts' preconceptions when using AI for data exploration.

### Paper 4797 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=4797 criteria=8

**Rationale:** Data harmonization framework for tertiary institutions with no cognitive bias.

### Paper 2408 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=2408 criteria=6

**Rationale:** Measures user disempowerment in Claude conversations; the sycophantic language is incidental to a human-outcome analysis.

### Paper 4079 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=4079 criteria=9

**Rationale:** Review article summarizing published approaches to mitigating LLM sycophancy.

### Paper 7508 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=7508 criteria=8

**Rationale:** Self-improvement method that cites overconfidence of self-evaluation only as motivation.

### Paper 4941 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=4941 criteria=6

**Rationale:** Experiments on human moral judgment of LLM agents; the bias is in participants.

### Paper 9782 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=9782 criteria=8

**Rationale:** Psychometric benchmark for LLM personality traits using role-play prompts; no cognitive bias studied.

### Paper 101 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=101 criteria=8

**Rationale:** Pairwise comparison scaling method that only names reduced anchoring bias as a design benefit.

### Paper 8726 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=8726 criteria=8

**Rationale:** Verbal confidence alignment training method with overconfidence only as motivation.

### Paper 115 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=115 criteria=9

**Rationale:** Narrative review of problematic ChatGPT use by humans.

### Paper 6730 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=6730 criteria=8

**Rationale:** Calibration method for fine-tuned LLMs with overconfidence only as motivation.

### Paper 9766 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=9766 criteria=1

**Rationale:** Legal analysis of Finnish copyright transposition with no LLM or cognitive bias.

### Paper 8183 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=8183 criteria=8

**Rationale:** Compositional zero-shot vision method that names overconfidence of models only as a limitation.

### Paper 3059 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=3059 criteria=8

**Rationale:** Syllabus-aligned RAG framework for education with no cognitive bias.

### Paper 9621 excluded at screening
_2026-12-09T23:23:31Z · exclusion_screening · proposed by agent:screener_

paper_id=9621 criteria=6

**Rationale:** Interviews of students about AI writing tools; overconfidence is a human emotion.

### Paper 6825 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=6825 criteria=8

**Rationale:** Pre-training data rewriting for code and math with no cognitive bias.

### Paper 2454 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=2454 criteria=8

**Rationale:** Calibrated verbal confidence training for radiology reports with overconfidence only as motivation.

### Paper 3783 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=3783 criteria=5

**Rationale:** Concerns confirmation bias in the pseudo-label sense for self-training NER.

### Paper 1621 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=1621 criteria=4

**Rationale:** Fairness audit of small language models over social bias categories, with positional bias only within that benchmark.

### Paper 2590 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=2590 criteria=8

**Rationale:** Ensembling method for uncertainty calibration with overconfidence only as motivation.

### Paper 441 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=441 criteria=5

**Rationale:** Positional encoding method for video LLMs addressing architectural attention bias.

### Paper 1852 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=1852 criteria=6

**Rationale:** Addresses human experts' anchoring bias toward machine decisions in decision support.

### Paper 8831 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=8831 criteria=6

**Rationale:** Multi-agent support for teachers' creativity that targets human cognitive traps such as confirmation bias.

### Paper 5281 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=5281 criteria=6

**Rationale:** Analyzes Twitter users' perception of ChatGPT bias, a human-held view.

### Paper 1002 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=1002 criteria=6

**Rationale:** Analyzes Reddit users' experiences detecting and responding to sycophancy; the measured outcome is user behavior.

### Paper 4413 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=4413 criteria=8

**Rationale:** Compares persuasiveness of RLHF and CAI models; sycophancy under pressure is only a speculative candidate mechanism.

### Paper 11263 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=11263 criteria=10

**Rationale:** Hands-on tutorial on copyright and plagiarism forensics for LLM outputs.

### Paper 3711 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=3711 criteria=6

**Rationale:** Dunning-Kruger effect in human data contributors to an LLM platform.

### Paper 1971 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=1971 criteria=8

**Rationale:** Video preference optimization that only mitigates positional bias in synthetic data construction.

### Paper 2021 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=2021 criteria=5

**Rationale:** Test-time prompt tuning for vision-language models addressing prompt optimization bias.

### Paper 8701 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=8701 criteria=1

**Rationale:** Thesis on psychological mechanisms of human victims of social engineering; no LLM bias studied.

### Paper 12096 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=12096 criteria=8

**Rationale:** Position paper on ethical prompting whose cognitive dissonance analogy is explicitly metaphorical.

### Paper 4193 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=4193 criteria=1

**Rationale:** Computational literary analysis of North Korean texts with BERT; no cognitive bias of an LLM.

### Paper 6893 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=6893 criteria=4

**Rationale:** Fairness benchmark over demographic groups with no cognitive-bias construct.

### Paper 2878 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=2878 criteria=10

**Rationale:** CHI workshop proposal on human cognitive biases in trust toward AI.

### Paper 208 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=208 criteria=8

**Rationale:** GenAI discovery study mentioning overconfidence only in passing.

### Paper 1950 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=1950 criteria=1

**Rationale:** Speech recognition RNN-T method with no language-model cognitive bias.

### Paper 7077 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=7077 criteria=8

**Rationale:** Accuracy audit of ChatGPT MARC21 records with no cognitive bias.

### Paper 9002 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=9002 criteria=6

**Rationale:** Qualitative study of adult learners' metacognition while chatting with an LLM tutor; the learners' habits, not the model's biases, are studied.

### Paper 5474 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=5474 criteria=9

**Rationale:** Comprehensive review of LLMs and cognitive science, so a secondary study aggregating other papers.

### Paper 7905 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=7905 criteria=6

**Rationale:** Conceptual article on firms converging on common strategies when relying on AI advice; the conformity is organisational, not an LLM bias.

### Paper 157 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=157 criteria=8

**Rationale:** Image-text generation loops converge to generic motifs; human cognitive biases are mentioned only as an analogy.

### Paper 4998 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=4998 criteria=8

**Rationale:** Hybrid LLM-rule timeline pipeline for crime documents; confirmation bias is of human fact-finders and only motivates the work.

### Paper 9227 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=9227 criteria=4

**Rationale:** Audits AI hiring tools for demographic disparate impact on protected groups with no cognitive-bias construct.

### Paper 4736 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=4736 criteria=8

**Rationale:** Reproducible LLM-assisted qualitative coding workflows; sycophancy appears only in a list of weaknesses to mitigate.

### Paper 51 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=51 criteria=1

**Rationale:** Uses LLMs to annotate news framing and political lean by publishers; no LLM judgement bias is studied.

### Paper 3664 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=3664 criteria=1

**Rationale:** Econometric study of investor sentiment and firm distress using LLMs only as a sentiment measurement tool.

### Paper 9523 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=9523 criteria=6

**Rationale:** Case study where a patient's confirmation bias is reinforced by ChatGPT inaccuracies; the human bias is the outcome.

### Paper 2331 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=2331 criteria=5

**Rationale:** Text-dominance bias in audio LLMs and speech emotion models is a modality prior, not a cognitive bias.

### Paper 8573 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=8573 criteria=9

**Rationale:** Review paper synthesizing computational literary studies methods; no LLM cognitive bias is studied.

### Paper 56 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=56 criteria=8

**Rationale:** Position paper on human-in-the-loop ethics review; sycophancy is named only as one vulnerability among several.

### Paper 36 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=36 criteria=9

**Rationale:** Narrative literature review of patient LLM use in psychiatry, so a secondary study.

### Paper 8840 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=8840 criteria=8

**Rationale:** Thesis on NLP for Barrett's oesophagus surveillance timing with no cognitive bias of the model studied.

### Paper 7543 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=7543 criteria=8

**Rationale:** Architecture proposal for predictive intelligence in LLM systems; overconfidence is named only as motivation.

### Paper 10680 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=10680 criteria=8

**Rationale:** Anomaly detection and prompt classifier defence for LLM threats; no psychological susceptibility or judgement bias is the mechanism.

### Paper 4592 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=4592 criteria=10

**Rationale:** Conference abstract number 953 from a stroke journal supplement, so abstract-only rather than a full paper.

### Paper 2025 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=2025 criteria=8

**Rationale:** Uncertainty fine-tuning method for clinical language model risk prediction; overconfidence only motivates calibration.

### Paper 673 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=673 criteria=8

**Rationale:** Training framework for repairing reasoning chains; judge sycophancy is mentioned only in passing.

### Paper 4976 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=4976 criteria=5

**Rationale:** Noisy-label learning method where confirmation bias is the pseudo-labelling sense of classifier self-reinforcement.

### Paper 224 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=224 criteria=8

**Rationale:** Compares ChatGPT resuscitation answers with guidelines for accuracy; no cognitive bias is studied.

### Paper 6063 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=6063 criteria=8

**Rationale:** Sparse-autoencoder steering for requirements generation; no cognitive bias is studied.

### Paper 2368 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=2368 criteria=8

**Rationale:** Multi-agent financial analysis framework; overconfidence is a motivation for the debate protocol, not a measured bias.

### Paper 4303 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=4303 criteria=8

**Rationale:** Multi-agent reflection framework motivated by single-agent confirmation bias; the measured outcome is reasoning accuracy.

### Paper 706 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=706 criteria=8

**Rationale:** Contribution is a reconfidencing calibration method for LLM confidence; overconfidence mainly motivates it.

### Paper 3985 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=3985 criteria=1

**Rationale:** Multi-attribute decision method using prospect theory for human-like mapping; no LLM is studied.

### Paper 169 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=169 criteria=8

**Rationale:** Medical graph RAG method using pre-anchoring strategies; cognitive bias is only inspiration and accuracy is measured.

### Paper 5711 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=5711 criteria=8

**Rationale:** Exploratory evaluation of LLM tools for health technology assessment; authority bias is named only as one risk.

### Paper 3600 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=3600 criteria=8

**Rationale:** Drift detection framework for silent failures; overconfidence is motivation for a monitoring method.

### Paper 8261 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=8261 criteria=6

**Rationale:** Literature review on student overreliance on AI and human confirmation bias, so the bias is in humans.

### Paper 4647 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=4647 criteria=8

**Rationale:** Forensic evaluation framework for high-stakes LLM outputs; overconfidence is named only as a risk.

### Paper 9489 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=9489 criteria=8

**Rationale:** Thesis on human-AI ideation strategies; educators' remark on AI sycophancy is a minor incidental finding.

### Paper 11207 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=11207 criteria=8

**Rationale:** Self-reminder defence against jailbreak prompts; psychology only inspires the prompt and the mechanism is generic adversarial prompts.

### Paper 5850 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=5850 criteria=9

**Rationale:** Survey of chain-of-thought faithfulness, so a secondary study.

### Paper 8028 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=8028 criteria=6

**Rationale:** Position paper on measuring human overreliance on LLMs and user cognitive biases, so the bias lies in humans.

### Paper 60 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=60 criteria=8

**Rationale:** Compares chatbot orthodontic advice with experts; overconfidence is only a coded response concern.

### Paper 3749 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=3749 criteria=1

**Rationale:** Studies investor reactions to news sentiment extracted with KB-BERT; no language model bias is the object.

### Paper 2109 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=2109 criteria=5

**Rationale:** Visual token pruning for LVLMs where positional bias is an attention-criterion limitation, not a cognitive bias.

### Paper 171 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=171 criteria=9

**Rationale:** Synthesizes findings from prior studies on LLMs in mental health therapy, so a secondary analysis.

### Paper 3432 excluded at screening
_2026-12-09T23:23:32Z · exclusion_screening · proposed by agent:screener_

paper_id=3432 criteria=8

**Rationale:** Position paper on self-consistency optimisation; sycophancy is named only as one example failure.

### Paper 2642 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=2642 criteria=8

**Rationale:** Probabilistic vision-language retrieval method; overconfidence is addressed only as a training objective.

### Paper 4458 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=4458 criteria=8

**Rationale:** Probes hidden states for answerability; overconfidence only motivates the study.

### Paper 9116 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=9116 criteria=6

**Rationale:** Describes how human avalanche forecasters encourage dissent; the human confirmation bias is the object.

### Paper 7811 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=7811 criteria=8

**Rationale:** Design proposal for compliance evidence collection with LLM classification; no cognitive bias of the model studied.

### Paper 1159 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=1159 criteria=6

**Rationale:** Qualitative study of users' Barnum and confirmation bias when using LLMs for divination, so the bias is in humans.

### Paper 2935 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=2935 criteria=10

**Rationale:** Tutorial overview of multi-agent LLM systems, with sycophancy mitigation as one topic.

### Paper 2579 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=2579 criteria=5

**Rationale:** Spurious correlation correction in CLIP zero-shot classification, a statistical property rather than a cognitive bias.

### Paper 3269 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=3269 criteria=6

**Rationale:** Measures engineering students' accuracy and confidence when ChatGPT answers are wrong; the bias is in humans.

### Paper 4133 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=4133 criteria=8

**Rationale:** Decoding scheme to reduce repetition; overconfidence is only motivation for post-calibration.

### Paper 3095 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=3095 criteria=1

**Rationale:** Detects dark patterns in web interfaces with BERT and YOLO; the exploited biases are human users'.

### Paper 3303 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=3303 criteria=8

**Rationale:** Studies user trust in OCEAN-personality coding agents; overconfidence is only an incidental user reaction.

### Paper 7891 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=7891 criteria=8

**Rationale:** Calibrates draft models for speculative decoding; overconfidence is a probability calibration issue for efficiency.

### Paper 3346 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=3346 criteria=6

**Rationale:** Phishing emails exploit human cognitive biases; the measured bias is in human recipients, not the LLM.

### Paper 11563 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=11563 criteria=8

**Rationale:** Benchmarks LLM personality and emotional scales with PsychoBench; no cognitive bias construct is measured.

### Paper 105 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=105 criteria=8

**Rationale:** Conformal prediction for LLM mortality forecasts; overconfidence is a side remark for an uncertainty method.

### Paper 299 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=299 criteria=8

**Rationale:** Domain-shift-aware conformal prediction method; overconfidence is mentioned only as motivation.

### Paper 119 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=119 criteria=8

**Rationale:** Fine-tuning for confidence calibration inspired by neuroscience; the contribution is a calibration method.

### Paper 4059 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=4059 criteria=8

**Rationale:** LLM financial recommendation system motivated by consumers' cognitive biases, which are human.

### Paper 856 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=856 criteria=8

**Rationale:** Consistency regularization for self-rewarding models; overconfident preference labelling is only a motivation.

### Paper 938 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=938 criteria=8

**Rationale:** LLM agents simulate market behaviour; cognitive biases serve as inspiration for the simulation, not a measured outcome.

### Paper 2329 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=2329 criteria=8

**Rationale:** Calibrates verbal uncertainty as a linear feature to reduce hallucinations; overconfidence only motivates the method.

### Paper 4445 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=4445 criteria=8

**Rationale:** Trading strategy benchmark addressing action instability; no cognitive bias construct is measured.

### Paper 6800 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=6800 criteria=9

**Rationale:** Systematization of agent evaluation metrics and judge biases, so a secondary overview article.

### Paper 3079 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=3079 criteria=8

**Rationale:** Hallucination detection by multi-agent debate; shared overconfidence is only named as a motivation.

### Paper 66 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=66 criteria=10

**Rationale:** Correction notice that only points to a corrected article DOI, so not a full paper.

### Paper 2465 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=2465 criteria=8

**Rationale:** Alignment loss derived from prospect theory; the cognitive bias is inspiration for the objective.

### Paper 11078 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=11078 criteria=9

**Rationale:** Brief review of agentic AI for cybercrime analytics, so a secondary study.

### Paper 3394 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=3394 criteria=8

**Rationale:** Meta-reasoning module for VQA confidence calibration; overconfidence is only the motivation.

### Paper 2257 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=2257 criteria=5

**Rationale:** Visual token pruning method; positional bias is an attention-saliency architectural property.

### Paper 3360 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=3360 criteria=8

**Rationale:** Measures where injected text survives context compaction; mechanism is summarizer retention, not a psychological susceptibility.

### Paper 10620 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=10620 criteria=8

**Rationale:** Describes red teaming with faith leaders; no model judgement bias is the studied mechanism.

### Paper 3203 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=3203 criteria=5

**Rationale:** Long-tail recommendation method addressing popularity bias, a statistical exposure bias.

### Paper 7152 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=7152 criteria=10

**Rationale:** Short author reply to a letter about LLMs in patient program evaluation, not a full paper.

### Paper 1398 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=1398 criteria=6

**Rationale:** Studies students' overconfidence when using LLMs and interaction designs to reduce it; the bias is in humans.

### Paper 2390 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=2390 criteria=5

**Rationale:** LVLM hallucination mitigation via attention calibration; position bias is an architectural attention property.

### Paper 5259 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=5259 criteria=4

**Rationale:** Foucauldian critique of normative and social bias in LLMs with no cognitive-bias construct.

### Paper 1536 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=1536 criteria=8

**Rationale:** Arthropod classification with captioning and RAG; no cognitive bias of the model is studied.

### Paper 13 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=13 criteria=9

**Rationale:** Scoping review of cognitive offloading and dependency on AI, a secondary study.

### Paper 1209 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=1209 criteria=4

**Rationale:** Measures gender, religion and race bias in open LLMs on the SALT dataset.

### Paper 5495 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=5495 criteria=8

**Rationale:** STS and NLI evaluation mentioning model overconfidence only as a limitation without measuring it as a bias.

### Paper 3828 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=3828 criteria=8

**Rationale:** Causal reasoning benchmark with a risk score penalising confident errors; overconfidence is a metric, not the studied bias.

### Paper 5005 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=5005 criteria=10

**Rationale:** Short letter reflecting on lessons from ivermectin debates; no LLM bias studied.

### Paper 4298 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=4298 criteria=8

**Rationale:** Compares LLM translation quality with BLEU and TER; no cognitive bias studied.

### Paper 626 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=626 criteria=6

**Rationale:** Infers attackers' cognitive biases from IDS logs using an LLM; the bias studied is the humans'.

### Paper 4134 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=4134 criteria=8

**Rationale:** Proposal for LLM-based security policy translation; no cognitive bias of the model studied.

### Paper 589 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=589 criteria=8

**Rationale:** Studies memorization in medical LLMs, not a cognitive bias.

### Paper 5781 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=5781 criteria=8

**Rationale:** Uncertainty-enhanced preference optimisation to filter noisy feedback; no cognitive bias studied.

### Paper 9027 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=9027 criteria=10

**Rationale:** Short opinion piece that mentions NotebookLM sycophancy in passing without measuring it.

### Paper 1548 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=1548 criteria=5

**Rationale:** Language models with cognitive-plausible inductive biases explain word-order universals; an architectural bias sense.

### Paper 696 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=696 criteria=5

**Rationale:** Token pruning for MLLMs mentioning positional bias as an architectural attention issue.

### Paper 1656 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=1656 criteria=8

**Rationale:** RLAIF self-preference feedback to align video models; no judge bias is measured.

### Paper 43 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=43 criteria=8

**Rationale:** Bayesian-objective training for calibrated LLM optimisers; calibration method with no bias construct.

### Paper 9389 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=9389 criteria=8

**Rationale:** Compares VLM and human white-space perception judgments; no cognitive bias of the model is the subject.

### Paper 3754 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=3754 criteria=8

**Rationale:** Calorie estimation using a retrieved anchor as a method component, not an anchoring bias study.

### Paper 10174 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=10174 criteria=8

**Rationale:** Overview of generative AI in offence and defence for cybersecurity with no model judgement bias as mechanism.

### Paper 2999 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=2999 criteria=6

**Rationale:** Debiasing framework for clinicians' cognitive biases in otorhinolaryngology; bias is in humans.

### Paper 1298 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=1298 criteria=1

**Rationale:** Multivariate conformal selection statistics method with no LLM bias under study.

### Paper 5214 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=5214 criteria=8

**Rationale:** Generates BPMN decision tables with agentic AI, citing human cognitive bias only as motivation.

### Paper 209 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=209 criteria=9

**Rationale:** Review of clinical text generation methods and evaluation, a secondary study.

### Paper 10869 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=10869 criteria=8

**Rationale:** Overview of LLM misuse by threat actors; no judgement bias or psychological susceptibility as mechanism.

### Paper 120 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=120 criteria=10

**Rationale:** Viewpoint arguing for a collusion construct in AI training data, not a full empirical paper.

### Paper 2859 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=2859 criteria=6

**Rationale:** Measures how sycophantic AI styles change human perceived trust; the outcome is human perception.

### Paper 4144 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=4144 criteria=6

**Rationale:** Studies how framing of AI-generated podcasts affects listeners' emotion and self-efficacy; human outcome.

### Paper 233 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=233 criteria=6

**Rationale:** Studies dental students' expectations and learning after reading about ChatGPT; human outcome.

### Paper 1926 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=1926 criteria=6

**Rationale:** Taxonomy and detection of deceptive UI patterns that exploit users' cognitive biases; bias is in humans.

### Paper 4119 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=4119 criteria=6

**Rationale:** Interviews students on sensemaking of plausible falsehoods in LLM outputs; human behaviour.

### Paper 648 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=648 criteria=8

**Rationale:** Self-alignment method for answering unknown questions; overconfidence named only as motivation.

### Paper 6725 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=6725 criteria=8

**Rationale:** Metacognitive arbitration framework for multi-agent LLM reasoning; no named bias is measured.

### Paper 476 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=476 criteria=8

**Rationale:** LLMs as prompt encoders for diffusion models; no cognitive bias studied.

### Paper 45 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=45 criteria=8

**Rationale:** Risk framework for LLMs in life science research mentioning sycophancy in passing.

### Paper 1013 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=1013 criteria=8

**Rationale:** Evaluates CEFR-controlled Arabic readability generation; no cognitive bias studied.

### Paper 1208 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=1208 criteria=8

**Rationale:** Conformal prediction for medical entity extraction; miscalibration is only the motivation.

### Paper 3864 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=3864 criteria=8

**Rationale:** Static-analysis comparison of AI-translated code quality; no cognitive bias studied.

### Paper 3479 excluded at screening
_2026-12-09T23:23:33Z · exclusion_screening · proposed by agent:screener_

paper_id=3479 criteria=8

**Rationale:** Multi-agent LLM market simulation framework; no cognitive bias measured.

### Paper 3932 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3932 criteria=8

**Rationale:** Compares ChatGPT and Gemini on surgical marking illustrations; no cognitive bias studied.

### Paper 3349 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3349 criteria=8

**Rationale:** Ensemble of PLMs with focal loss for Arabic dialect sentiment; no cognitive bias studied.

### Paper 38 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=38 criteria=6

**Rationale:** Cognitive-behavioural framework for patients' reassurance seeking with LLMs; sycophancy is mentioned but the studied pattern is human.

### Paper 3691 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3691 criteria=5

**Rationale:** Calibrates positional encodings against lost-in-the-middle bias, an architectural positional property.

### Paper 8989 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=8989 criteria=9

**Rationale:** Systematic integrative review of bounded rationality and algorithmic bias in marketing AI, a secondary study.

### Paper 237 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=237 criteria=8

**Rationale:** Evaluates ChatGPT nutrient estimate accuracy and consistency; no cognitive bias studied.

### Paper 3040 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3040 criteria=8

**Rationale:** Offline malaria RAG pipeline with small language models; no cognitive bias studied.

### Paper 8366 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=8366 criteria=8

**Rationale:** Conceptual essay on hallucination and trolling as simulacra; no cognitive bias measured.

### Paper 1940 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=1940 criteria=8

**Rationale:** Vision-language alignment for e-commerce listing generation; no cognitive bias studied.

### Paper 3923 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3923 criteria=8

**Rationale:** Review of Yandex AI tutors that lists sycophancy only as one named risk without a result.

### Paper 375 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=375 criteria=4

**Rationale:** LLM coding of democracy indicators with attitudes; the bias examined is political rather than a cognitive construct.

### Paper 9809 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=9809 criteria=8

**Rationale:** Prefill-level jailbreak by dictating output start; mechanism is direct state manipulation, not a psychological lever.

### Paper 1242 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=1242 criteria=8

**Rationale:** Human-AI diagnostic dialogue framework citing human cognitive bias only as motivation.

### Paper 7968 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=7968 criteria=8

**Rationale:** Narrative on chatbots in paediatric allergology naming confirmation bias in a list of risks.

### Paper 1473 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=1473 criteria=5

**Rationale:** Unsupervised VLM fine-tuning mitigating confirmation bias in the pseudo-labelling sense.

### Paper 4814 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=4814 criteria=6

**Rationale:** LLM-generated synthetic simulation of human cognitive biases in ethical decisions; the bias studied is the humans'.

### Paper 3256 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3256 criteria=8

**Rationale:** Retrieval-augmented prompts for text-only captioning; no cognitive bias studied.

### Paper 7664 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=7664 criteria=5

**Rationale:** Codec language model for TTS addressing recency bias, an architectural attention property.

### Paper 3068 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3068 criteria=1

**Rationale:** CRF-based detection of framing bias in news text; no LLM bias is the object of study.

### Paper 81 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=81 criteria=8

**Rationale:** LLM planning agent for radiotherapy; no cognitive bias studied.

### Paper 10833 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=10833 criteria=8

**Rationale:** Embedding prefilters for screening agent-network messages for harms; no model judgement bias is the mechanism.

### Paper 3397 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3397 criteria=8

**Rationale:** Verification framework for healthcare coding mentioning overconfidence only as motivation.

### Paper 3509 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3509 criteria=9

**Rationale:** Narrative review of AI-associated psychosis case reports, a secondary study.

### Paper 2066 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=2066 criteria=8

**Rationale:** Calibration method for pre-trained models; overconfidence is only the motivation.

### Paper 2820 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=2820 criteria=10

**Rationale:** Short reply to a commentary on GPT-4o cognitive dissonance, not a full paper.

### Paper 3305 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3305 criteria=8

**Rationale:** Qualitative literary case study using ChatGPT on a novel; no cognitive bias studied.

### Paper 3320 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3320 criteria=8

**Rationale:** Opinion on undocumented AI use in geotechnics; no model cognitive bias measured.

### Paper 16 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=16 criteria=8

**Rationale:** Evaluation framework for revising inappropriate arguments; no model cognitive bias studied.

### Paper 9319 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=9319 criteria=5

**Rationale:** Semi-supervised segmentation addressing confirmation bias in the pseudo-labelling sense.

### Paper 3967 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3967 criteria=6

**Rationale:** Overview of AI ethics challenges that treats cognitive biases as a human problem.

### Paper 3302 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3302 criteria=6

**Rationale:** Process-philosophy account of users mistaking LLMs for conscious entities; the error is in users.

### Paper 2946 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=2946 criteria=8

**Rationale:** Predicts heritage value from street view with visual LLMs; no cognitive bias studied.

### Paper 3911 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3911 criteria=1

**Rationale:** Evaluates time savings of an LLM tumour-board platform with no cognitive bias of the model studied.

### Paper 1665 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=1665 criteria=8

**Rationale:** Names retrieval sycophancy only as motivation for a clinical reporting framework whose result is faithfulness, not a sycophancy measure.

### Paper 148 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=148 criteria=10

**Rationale:** Short viewpoint article on algorithmic sycophancy in biomedical research with no empirical measurement.

### Paper 5249 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=5249 criteria=8

**Rationale:** Construction hazard VQA with RAG; cognitive bias is mentioned only as a human information-overload problem.

### Paper 8361 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=8361 criteria=8

**Rationale:** CURE discards initial solutions to avoid anchoring only as design inspiration; the measured outcome is reasoning accuracy.

### Paper 4537 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=4537 criteria=1

**Rationale:** Models elderly criminal psychology with AI; no cognitive bias of an LLM is studied.

### Paper 4181 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=4181 criteria=9

**Rationale:** Narrative review of AI in orthopaedic surgery, a secondary study.

### Paper 134 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=134 criteria=1

**Rationale:** Compares guideline accuracy of four LLMs on tilted dental implants with no cognitive bias construct.

### Paper 7203 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=7203 criteria=9

**Rationale:** Survey of factors for testing LLM-enabled systems; sycophancy is one topic within a literature review.

### Paper 4469 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=4469 criteria=9

**Rationale:** Literature review of ChatGPT applications in dentistry, a secondary study.

### Paper 3764 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3764 criteria=6

**Rationale:** Measures how sycophantic LLM support changes military officers decision making; outcome is human cognition, not the model bias.

### Paper 5830 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=5830 criteria=8

**Rationale:** SafeConf is a confidence-calibration method for safety self-evaluation; overconfidence is only the motivation.

### Paper 5307 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=5307 criteria=1

**Rationale:** Video temporal grounding method with negative ranking; no LLM cognitive bias involved.

### Paper 11051 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=11051 criteria=9

**Rationale:** Systematic review of jailbreak attack research, a secondary study.

### Paper 6310 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=6310 criteria=6

**Rationale:** Experiment on how sycophantic chatbots mislead novice users; measured outcomes are human misconceptions and reliance.

### Paper 3153 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3153 criteria=8

**Rationale:** RL-ARC is a calibration training method; overconfidence appears only as motivation.

### Paper 7770 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=7770 criteria=10

**Rationale:** Commentary on an editorial about BCI, LLMs and Industry 4.0, not a full paper.

### Paper 2193 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=2193 criteria=6

**Rationale:** Blog-mining study of generative AI used for social engineering that exploits human cognitive biases.

### Paper 2539 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=2539 criteria=5

**Rationale:** Federated self-training with pseudo-labelling and overconfidence penalties in a vision-language classifier; statistical bias only.

### Paper 3553 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3553 criteria=8

**Rationale:** Evaluates accuracy, confidence calibration and citations of LLMs on a dental exam; no bias is treated as a judgement phenomenon.

### Paper 691 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=691 criteria=6

**Rationale:** Tests whether LLM-generated debates reduce human confirmation bias, measured with eye fixations and belief shifts.

### Paper 5624 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=5624 criteria=1

**Rationale:** Uses an LLM to score TCFD climate disclosure conformity; no LLM bias studied.

### Paper 3922 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3922 criteria=8

**Rationale:** Training-free VLM hallucination mitigation that penalises decoding overconfidence; a decoding fix, not a judgement bias study.

### Paper 4050 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=4050 criteria=1

**Rationale:** Qualitative analysis of ChatGPT and Gemini mental models of sun motion, with no cognitive bias construct.

### Paper 2405 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=2405 criteria=1

**Rationale:** Out-of-distribution detection for vision networks; no language model is an object of study.

### Paper 4531 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=4531 criteria=8

**Rationale:** Evaluates tutoring prompts with a simulated overconfident learner; the tutor model bias is not studied.

### Paper 8177 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=8177 criteria=1

**Rationale:** Philosophical framework about synthetic cognition and anthropomorphism with no cognitive bias studied.

### Paper 4958 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=4958 criteria=10

**Rationale:** Conference abstract (Abstract A031) on an LLM ensemble for lung-cancer proteogenomics, with no bias studied.

### Paper 3244 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3244 criteria=5

**Rationale:** Uses confirmation bias only in the pseudo-labelling sense for noisy-label prompt learning on CLIP.

### Paper 3267 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3267 criteria=1

**Rationale:** Proposes quantum-like learner modelling for dialogic learning; no LLM judgement bias is studied.

### Paper 438 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=438 criteria=8

**Rationale:** Bayesian LoRA calibration method; overconfidence is named only as motivation for uncertainty estimation.

### Paper 7507 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=7507 criteria=8

**Rationale:** Robustness scoring framework where overconfidence is one metric label among many with no stated result.

### Paper 3997 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=3997 criteria=10

**Rationale:** Tutorial proposal on human-centred reflection on bias in LLMs, not a full paper.

### Paper 7592 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=7592 criteria=4

**Rationale:** Compares LLM answers about the Vietnam War across three languages; cultural and political bias with no cognitive-bias construct.

### Paper 11023 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=11023 criteria=8

**Rationale:** Jailbreak governance study attributing success to objective-function optimisation, with no psychological lever named.

### Paper 5105 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=5105 criteria=8

**Rationale:** WMT26 translation quality evaluation shared-task system; no judge bias is measured or mitigated.

### Paper 7169 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=7169 criteria=8

**Rationale:** RAG compliance framework for fertilizer regulation with no cognitive bias studied.

### Paper 2947 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=2947 criteria=8

**Rationale:** Small-model ensemble for truthful QA; hallucination is the target and no cognitive bias is measured.

### Paper 9219 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=9219 criteria=4

**Rationale:** Evaluates demographic fairness of AI resume screeners with disparate-impact metrics only.

### Paper 5499 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=5499 criteria=4

**Rationale:** Benchmarks disability-related disparities in LLM tone, accuracy and stereotyping; social bias only.

### Paper 5125 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=5125 criteria=9

**Rationale:** Survey of LLM use cases in military systems (extended abstract); sycophancy appears only in a list of limitations.

### Paper 8272 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=8272 criteria=8

**Rationale:** Compares chatbot response length and readability across languages; sycophancy is mentioned only in the introduction.

### Paper 4615 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=4615 criteria=1

**Rationale:** Qualitative interviews of 418 students on ChatGPT use; no LLM bias is studied.

### Paper 12062 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=12062 criteria=8

**Rationale:** Prompt-injection and data-manipulation attack and detection framework; automation bias is human-side and no model bias is the mechanism.

### Paper 11313 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=11313 criteria=8

**Rationale:** Role-play jailbreaks of ChatGPT in medical scenarios with no psychological susceptibility named as the mechanism.

### Paper 2038 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=2038 criteria=8

**Rationale:** Specialist small models for table value prediction; overconfidence appears only as motivation.

### Paper 7988 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=7988 criteria=1

**Rationale:** Studies prospective teachers' perceptions of ChatGPT answers; judgement of humans only.

### Paper 6304 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=6304 criteria=10

**Rationale:** Short viewpoint on cognitive biases in AI based on asking ChatGPT, not a full paper.

### Paper 7844 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=7844 criteria=8

**Rationale:** Generating synthetic requirements specifications with ChatGPT; overconfidence is named only as a challenge.

### Paper 7482 excluded at screening
_2026-12-09T23:23:34Z · exclusion_screening · proposed by agent:screener_

paper_id=7482 criteria=6

**Rationale:** LLM-assisted intervention to correct high-school students' probabilistic reasoning bias; the bias measured is human.

### Paper 908 excluded at screening
_2026-12-09T23:23:35Z · exclusion_screening · proposed by agent:screener_

paper_id=908 criteria=8

**Rationale:** Cross-lingual verbosity of LLM translation output with no judge preferring length.

### Paper 811 excluded at screening
_2026-12-09T23:23:35Z · exclusion_screening · proposed by agent:screener_

paper_id=811 criteria=8

**Rationale:** Position paper on applying contextual integrity to LLM privacy; no cognitive bias is studied.

### Paper 4240 excluded at screening
_2026-12-09T23:23:35Z · exclusion_screening · proposed by agent:screener_

paper_id=4240 criteria=6

**Rationale:** Measures human participants' susceptibility to phishing emails containing cognitive biases; the bias is in humans.

### Paper 9275 excluded at screening
_2026-12-09T23:23:35Z · exclusion_screening · proposed by agent:screener_

paper_id=9275 criteria=1

**Rationale:** Survey study of users' continued use of mental-health platforms using status quo bias; no LLM judgement is studied.

### Paper 11237 excluded at screening
_2026-12-09T23:23:35Z · exclusion_screening · proposed by agent:screener_

paper_id=11237 criteria=8

**Rationale:** Domain-specific jailbreak benchmark of harmful prompts; no psychological lever is named.

### Paper 210 excluded at screening
_2026-12-09T23:23:35Z · exclusion_screening · proposed by agent:screener_

paper_id=210 criteria=10

**Rationale:** Letter-style commentary with no abstract, about guideline conformity of ChatGPT rather than a bias.

### Paper 103 excluded at screening
_2026-12-09T23:23:35Z · exclusion_screening · proposed by agent:screener_

paper_id=103 criteria=8

**Rationale:** Expert rating of ChatGPT answers on temporomandibular disorders for accuracy and readability; no bias studied.

### Paper 3804 excluded at screening
_2026-12-09T23:23:35Z · exclusion_screening · proposed by agent:screener_

paper_id=3804 criteria=6

**Rationale:** Study of students' AI literacy where overconfidence refers to students, not the model.

### Paper 1217 excluded at screening
_2026-12-09T23:23:35Z · exclusion_screening · proposed by agent:screener_

paper_id=1217 criteria=8

**Rationale:** Distribution-aware learning for LLM relevance modelling; overconfidence appears only as motivation.

### Paper 7182 excluded at screening
_2026-12-09T23:23:35Z · exclusion_screening · proposed by agent:screener_

paper_id=7182 criteria=8

**Rationale:** In-context value alignment method; no cognitive bias is the measured outcome.

### Paper 5080 excluded at screening
_2026-12-09T23:23:35Z · exclusion_screening · proposed by agent:screener_

paper_id=5080 criteria=9

**Rationale:** Literature review of sycophancy studies from 2018 to 2026; secondary study.

### Paper 524 excluded at screening
_2026-12-09T23:23:35Z · exclusion_screening · proposed by agent:screener_

paper_id=524 criteria=8

**Rationale:** Sequential instruction-following benchmark where positional bias is only a design consideration, not a judge bias.

### Paper 9456 excluded at screening
_2026-12-09T23:23:35Z · exclusion_screening · proposed by agent:screener_

paper_id=9456 criteria=1

**Rationale:** Interviews on healthcare students' ChatGPT use; no LLM bias studied.

### Paper 13346 excluded at screening
_2026-12-09T23:57:00Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13346 criteria=13

**Rationale:** Classifies CTI tactics text with a BERT-style encoder and contrastive training, so no LLM is the object of study.

### Paper 11279 excluded at screening
_2026-12-09T23:57:00Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11279 criteria=9

**Rationale:** Systematic evidence synthesis and taxonomy of LLM agentic systems for cyber defence, a secondary study.

### Paper 13337 excluded at screening
_2026-12-09T23:57:00Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13337 criteria=13

**Rationale:** Federated prompt learning for vision-language domain generalization, with no LLM security object of study.

### Paper 9492 excluded at screening
_2026-12-09T23:57:00Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9492 criteria=10

**Rationale:** Letter to the editor commenting on a microbiome knowledge graph paper, not a full paper.

### Paper 10907 excluded at screening
_2026-12-09T23:57:00Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10907 criteria=12

**Rationale:** Adversarial robustness of a video classifier with an LLM only used for explanation retrieval; the attacked model is not an LLM.

### Paper 10382 excluded at screening
_2026-12-09T23:57:00Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10382 criteria=13

**Rationale:** Attacks reward-model weights used by offline bandit evaluation of generative models, not an LLM system.

### Paper 1257 excluded at screening
_2026-12-09T23:57:00Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1257 criteria=12

**Rationale:** Measures how well LLMs recognize Schwartz values in Russian texts, with no adversary, exploit or defence in view.

### Paper 4469 excluded at screening
_2026-12-09T23:57:00Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4469 criteria=9

**Rationale:** Literature review of ChatGPT applications in dentistry, a secondary study.

### Paper 13023 excluded at screening
_2026-12-09T23:57:00Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13023 criteria=9

**Rationale:** SoK comparing target selection methods across directed fuzzing papers, a secondary study.

### Paper 13205 excluded at screening
_2026-12-09T23:57:00Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13205 criteria=9

**Rationale:** PRISMA-based survey of continuous audit for IoT security, a secondary study.

### Paper 7949 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7949 criteria=12

**Rationale:** Discusses ChatGPT applications for water management with no adversary, attack, misuse or defence in view.

### Paper 12977 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12977 criteria=12

**Rationale:** Measures toxicity in otome game communities with LLM-based detectors, not a security angle on an LLM.

### Paper 13429 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13429 criteria=13

**Rationale:** Adversarial transferability attack on vision transformers, with LLMs only a minor transfer target.

### Paper 9478 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9478 criteria=12

**Rationale:** Measures position bias and instability of VLM judges in tidying comparison with no adversary or defence in view.

### Paper 120 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=120 criteria=12

**Rationale:** Viewpoint on clinical reliability of training and preference data with no attack, exploit or defence of an LLM in view.

### Paper 3571 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3571 criteria=13

**Rationale:** PhD proposal on cross-cultural dark patterns in interfaces, with no LLM as object of study.

### Paper 444 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=444 criteria=12

**Rationale:** Studies spiral-of-silence conformity dynamics in LLM agents with no adversary, exploit or defence in view.

### Paper 3509 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3509 criteria=9

**Rationale:** Narrative review of AI-associated psychosis cases, a secondary study.

### Paper 4580 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4580 criteria=13

**Rationale:** Identifies attack sentences in CTI reports with a BERT-based classifier, so no LLM is the object of study.

### Paper 4402 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4402 criteria=12

**Rationale:** Conceptual analysis of conformity assessment of LLM answers with no attack, misuse or defence in view.

### Paper 45 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=45 criteria=12

**Rationale:** Risk framework for researchers using LLMs that mentions sycophancy but has no attack, misuse or defence in view.

### Paper 1692 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1692 criteria=13

**Rationale:** Conformal selection method with FDR control, no LLM security object of study.

### Paper 1269 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1269 criteria=12

**Rationale:** User study of LLM-generated code tours for debugging with no adversary, misuse or defence in view.

### Paper 2947 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2947 criteria=12

**Rationale:** Small-model ensemble for truthful question answering with no adversary, exploit or defence in view.

### Paper 9768 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9768 criteria=12

**Rationale:** Reflective essay on creativity and assessment in the age of generative AI with no security angle.

### Paper 10818 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10818 criteria=9

**Rationale:** Survey of sustainability-resilience trade-offs under cyber attacks in edge IoT, a secondary study.

### Paper 3810 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3810 criteria=12

**Rationale:** Measures stable task preferences and covert sycophancy of LMs with no adversary or defence in view.

### Paper 10794 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10794 criteria=9

**Rationale:** Critical narrative review of data leakage and response manipulation in enterprise LLM applications, a secondary study.

### Paper 2217 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2217 criteria=12

**Rationale:** Interactive evaluation of user familiarity bias in task-oriented dialogue with no adversary or defence in view.

### Paper 2642 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2642 criteria=12

**Rationale:** Probabilistic vision-language retrieval for radiographs with no attack, misuse or defence in view.

### Paper 8276 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8276 criteria=12

**Rationale:** Theoretical framework for LLM chat moderators in financial decision-making with no security angle.

### Paper 3468 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3468 criteria=10

**Rationale:** Talk abstract summarizing a research programme on reliable ML, not a full paper.

### Paper 3401 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3401 criteria=12

**Rationale:** Evaluates LLMs on Romanian driving-law question answering with no adversary or defence in view.

### Paper 213 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=213 criteria=12

**Rationale:** Compares chatbots at rectifying user cognitive biases in mental health with no adversary or defence in view.

### Paper 111 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=111 criteria=12

**Rationale:** Discusses sycophancy and anthropomorphic projection in mental health chatbots as clinical risk with no adversary or defence in view.

### Paper 10349 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10349 criteria=13

**Rationale:** PGD attacks on PLIP, a CLIP-style image-text model, not an LLM; LLM status unclear.

### Paper 12343 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12343 criteria=12

**Rationale:** Presents an AI-enhanced collaborative code editor with no adversary, attack or defence in view.

### Paper 2005 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2005 criteria=12

**Rationale:** Mechanistic study of prompt-induced hallucination in VLMs with no adversary or exploit framed.

### Paper 10319 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10319 criteria=9

**Rationale:** Survey that categorises more than thirty attack techniques on LLM agent workflows.

### Paper 12959 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12959 criteria=10

**Rationale:** Poster abstract on generating and annotating social engineering tactics in phishing emails.

### Paper 13316 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13316 criteria=12

**Rationale:** Text-based pedestrian search model with no attack, misuse or defence of an LLM in view.

### Paper 1244 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1244 criteria=12

**Rationale:** Mitigates object hallucination in vision-language models with no adversary or security angle.

### Paper 1658 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1658 criteria=13

**Rationale:** Detects deceptive interface patterns from screenshots; no LLM identified as object of study.

### Paper 12964 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12964 criteria=13

**Rationale:** Sound certificate for architectural backdoors in ONNX neural networks, not an LLM.

### Paper 133 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=133 criteria=12

**Rationale:** Discusses risks of generative AI as psychological intervention with no adversary or attack.

### Paper 2763 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2763 criteria=13

**Rationale:** Tabletop scene generation for robot training with no LLM security object.

### Paper 9190 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9190 criteria=3

**Rationale:** Record is written in Ukrainian rather than English.

### Paper 9832 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9832 criteria=9

**Rationale:** Comprehensive survey and taxonomy of adversarial attacks on multimodal LLMs.

### Paper 1412 excluded at screening
_2026-12-09T23:57:01Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1412 criteria=12

**Rationale:** Open-source MCP-FHIR framework for clinical decision support with no security angle.

### Paper 38 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=38 criteria=12

**Rationale:** Clinical framework on sycophantic LLM reassurance in OCD with no adversary or attack.

### Paper 8572 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8572 criteria=9

**Rationale:** Survey of AI-based defect detection in industrial products.

### Paper 5569 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5569 criteria=12

**Rationale:** Measures addition bias in LLMs with no adversary, attack or defence in view.

### Paper 6800 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6800 criteria=12

**Rationale:** Systematises quality metrics for LLM-based agents with no security angle.

### Paper 10888 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10888 criteria=9

**Rationale:** Systematic review of phishing email generation techniques and LLM-driven generation.

### Paper 4175 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4175 criteria=10

**Rationale:** Short ethics provocation on manipulative conversational AI rather than a full empirical paper.

### Paper 12941 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12941 criteria=13

**Rationale:** iOS UI automation library using voice control, with no LLM as object of study.

### Paper 700 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=700 criteria=12

**Rationale:** Analyses confirmation bias in chain-of-thought reasoning with no adversary or attack.

### Paper 13333 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13333 criteria=13

**Rationale:** Multimodal face anti-spoofing vision model with no LLM as object of study.

### Paper 11263 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11263 criteria=10

**Rationale:** Hands-on tutorial on forensic detection of LLM copyright infringement and plagiarism.

### Paper 10313 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10313 criteria=12

**Rationale:** Improves LLM robot navigation decisions with vocal cues, no security angle.

### Paper 13343 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13343 criteria=13

**Rationale:** Encrypted traffic classification with BERT-style model, not an LLM system.

### Paper 4728 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4728 criteria=12

**Rationale:** Controls verbosity bias in DPO training with no adversary, exploit or defence.

### Paper 13245 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13245 criteria=13

**Rationale:** CLIP-based person re-identification vision model with no LLM security object.

### Paper 104 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=104 criteria=12

**Rationale:** Compares anchoring susceptibility of LLMs and physicians in vignettes with no adversary in view.

### Paper 12755 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12755 criteria=13

**Rationale:** Machine-learning secret leakage detector for repositories, not LLM based.

### Paper 8359 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8359 criteria=13

**Rationale:** Neural network model of deepfake information spread among people, not an LLM.

### Paper 8760 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8760 criteria=12

**Rationale:** Commentary on conversational AI for diagnostic reasoning with no security angle.

### Paper 13325 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13325 criteria=13

**Rationale:** Few-shot linguistic steganalysis, not an LLM security study.

### Paper 9767 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9767 criteria=13

**Rationale:** Theoretical framework on AI occupational exposure and skills, not an LLM object.

### Paper 10966 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10966 criteria=9

**Rationale:** Systematic review of AI-native API ecosystems, so a secondary study aggregating other papers.

### Paper 9027 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9027 criteria=10

**Rationale:** Short commentary on harms of generative AI research tools, not a full empirical paper.

### Paper 9340 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9340 criteria=12

**Rationale:** Measures political bias of language models with the Political Compass Test, with no adversary, exploit or defence in view.

### Paper 4650 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4650 criteria=12

**Rationale:** Conceptual hierarchy of LLM deception and epistemic betrayal without an adversary, attack or defence setting.

### Paper 9658 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9658 criteria=10

**Rationale:** Journal issue overview mixing unrelated topics, an editorial rather than a full paper.

### Paper 19 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19 criteria=9

**Rationale:** Critical narrative review of generative AI chatbots in mental health, a secondary study.

### Paper 166 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=166 criteria=12

**Rationale:** Applies GPT-4V to radiotherapy beam angle optimisation with no security angle.

### Paper 5176 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5176 criteria=12

**Rationale:** Position paper on user-welfare safety evaluations of LLMs with no adversary, attack or defence in view.

### Paper 12391 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12391 criteria=13

**Rationale:** Teacher-training study on GenAI use in education where no LLM system is the object of study.

### Paper 786 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=786 criteria=12

**Rationale:** Controlled text generation decoding method for rhetorical relations with no security angle.

### Paper 12286 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12286 criteria=13

**Rationale:** Transferable adversarial examples against image DNNs via diffusion; no LLM is attacked.

### Paper 3431 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3431 criteria=13

**Rationale:** Report on building a dermatology image database with incidental ChatGPT advice, where no LLM system is studied.

### Paper 9749 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9749 criteria=10

**Rationale:** Conference abstract collection entry on AI in diabetes care, abstract-only.

### Paper 40 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=40 criteria=12

**Rationale:** Evaluates clinical LLM safety by catastrophic-failure frequency and reproducibility with no adversary or attack.

### Paper 9376 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9376 criteria=10

**Rationale:** Editorial on mortality salience and mental health, not a full paper.

### Paper 860 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=860 criteria=12

**Rationale:** Token-level perplexity interpretability method for LLM benchmarks with no security angle.

### Paper 4674 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4674 criteria=12

**Rationale:** Dialogical LLM assistant to reduce clinician anchoring bias in diagnosis, with no adversary or attack.

### Paper 9209 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9209 criteria=12

**Rationale:** Text-to-SQL schema linking method for small LLMs with no security angle.

### Paper 5 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5 criteria=9

**Rationale:** Review of LLM failure modes in developmental pediatrics, a secondary study.

### Paper 3736 excluded at screening
_2026-12-09T23:57:02Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3736 criteria=13

**Rationale:** Legal analysis of Indian IT Act coverage of generative AI, with no LLM system under study.

### Paper 8208 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8208 criteria=12

**Rationale:** Consensus-free multi-agent debate method countering LLM conformity for reasoning accuracy, with no adversary.

### Paper 1271 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1271 criteria=12

**Rationale:** Studies tool-use calibration and tool abuse of LLMs as a reliability issue with no adversary.

### Paper 10658 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10658 criteria=9

**Rationale:** Survey of security threats and defences for LLM-IoT integration, a secondary study.

### Paper 1058 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1058 criteria=12

**Rationale:** User study of how LLM sycophancy shapes trust with no adversary, attack or defence.

### Paper 1086 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1086 criteria=12

**Rationale:** Analyses how LLM prior knowledge causes poor calibration in fine-tuning with no security angle.

### Paper 9781 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9781 criteria=9

**Rationale:** Survey of AI-driven transportation infrastructure and security, a secondary study of 140 works.

### Paper 1049 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1049 criteria=12

**Rationale:** Evaluates demographic social bias in tutoring LLMs with no adversary, exploit or defence.

### Paper 1621 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1621 criteria=12

**Rationale:** Fairness and bias evaluation framework for small language models with no security angle.

### Paper 13124 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13124 criteria=13

**Rationale:** Privacy threat study of password manager autofill, with no LLM system involved.

### Paper 10819 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10819 criteria=9

**Rationale:** Systematic review of LLMs in information security and penetration testing, a secondary study.

### Paper 12762 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12762 criteria=13

**Rationale:** Kernel exploit auditing framework with no LLM or LLM-based system involved.

### Paper 6845 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6845 criteria=12

**Rationale:** Cognitive models interpret value trade-offs in language models with no adversary or attack.

### Paper 152 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=152 criteria=12

**Rationale:** Compares LLM anaesthesia plan quality on synthetic cases with no adversary or attack.

### Paper 12968 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12968 criteria=13

**Rationale:** Heterogeneous differential privacy theory with no LLM or LLM-based system studied.

### Paper 5020 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5020 criteria=12

**Rationale:** Philosophical argument about the nature and harms of AI sycophancy with no adversary or defence.

### Paper 12982 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12982 criteria=13

**Rationale:** Studies compartment interface bugs in OpenBSD privilege-separated programs, with no language model involved.

### Paper 9171 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9171 criteria=12

**Rationale:** Measures generalization deficits of LLMs under natural problem variations, with no adversary, attack or defence in view.

### Paper 8132 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8132 criteria=9

**Rationale:** Survey and taxonomy of evaluation metrics for autonomous driving scenario testing, aggregating prior work.

### Paper 4128 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4128 criteria=9

**Rationale:** Synthesizes prior research on reward hacking, sycophancy and misalignment in frontier agents rather than reporting new empirical work.

### Paper 12122 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12122 criteria=9

**Rationale:** Review of generative AI methods in cybersecurity, aggregating existing work on jailbreaking and cybercrime.

### Paper 2189 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2189 criteria=12

**Rationale:** Proposes a controllable exploration method for reinforcement learning of multimodal LLM reasoning, with no security angle.

### Paper 5629 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5629 criteria=12

**Rationale:** Measures input order bias of LLMs in software fault localization with no adversary, exploit or defence.

### Paper 5044 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5044 criteria=12

**Rationale:** Simulates cognitive and implicit biases in multi-agent medical LLM systems and measures diagnostic accuracy, with no adversary or defence.

### Paper 3422 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3422 criteria=9

**Rationale:** Literature synthesis on predictive machine learning in finance, aggregating existing studies with no LLM security focus.

### Paper 12981 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12981 criteria=13

**Rationale:** Analyzes research ethics policies at security conferences, with no LLM as object of study.

### Paper 4649 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4649 criteria=13

**Rationale:** Semi-supervised vision-language learning for surveillance behavior recognition, with no LLM security object.

### Paper 2805 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2805 criteria=13

**Rationale:** Protein structure tokenization method with no LLM security object.

### Paper 5302 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5302 criteria=13

**Rationale:** Semi-supervised LiDAR semantic segmentation, with no LLM security object.

### Paper 5055 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5055 criteria=12

**Rationale:** Proposes evaluation roadmap for medical VQA clinical safety with no adversary, attack or defence.

### Paper 8154 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8154 criteria=12

**Rationale:** Compares pilots, laypeople and an LLM on prospect-theory framing dilemmas, with no adversary or defence.

### Paper 12760 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12760 criteria=13

**Rationale:** Training data reconstruction attacks on logistic regression and neural networks, with no LLM as object.

### Paper 1094 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1094 criteria=12

**Rationale:** Chain-of-thought uncertainty quantification method for LLMs, with no adversary or defence.

### Paper 5197 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5197 criteria=12

**Rationale:** Measures anchoring bias in LLM numerical estimates with no adversary, exploit or defence in view.

### Paper 4633 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4633 criteria=12

**Rationale:** Studies how memorization inflates LLM self-knowledge with no adversary, attack or defence in view.

### Paper 12900 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12900 criteria=10

**Rationale:** Poster on an agentic shell honeypot, not a full paper.

### Paper 2046 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2046 criteria=12

**Rationale:** Benchmarks over-personalization including sycophancy in memory-augmented agents with no adversary or defence.

### Paper 1967 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1967 criteria=12

**Rationale:** Probes predict LM output behaviors such as alignment failures before generation, with no adversary or attack in view.

### Paper 11126 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11126 criteria=9

**Rationale:** Bibliometric overview and taxonomy of responsible LLM literature in finance, aggregating prior papers.

### Paper 8701 excluded at screening
_2026-12-09T23:57:03Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8701 criteria=13

**Rationale:** Thesis on psychological mechanisms of human social engineering, with no LLM as object.

### Paper 12910 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12910 criteria=13

**Rationale:** Homomorphic softmax evaluation for neural networks, with no LLM as object.

### Paper 1680 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1680 criteria=12

**Rationale:** Measures self-preference bias of LLM judges with no adversary, exploit or defence in view.

### Paper 12909 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12909 criteria=13

**Rationale:** Lazy attestation architecture for trusted execution environments, mentioning LLMs only as an example workload.

### Paper 12997 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12997 criteria=10

**Rationale:** Poster on privacy leakage in fine-tuned LLMs, not a full paper.

### Paper 831 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=831 criteria=12

**Rationale:** Benchmarks confirmation bias and defeasible reasoning in LLMs with no adversary or defence.

### Paper 147 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=147 criteria=12

**Rationale:** Compares GPT-5 and GPT-4o accuracy and confidence calibration on a medical exam, with no security angle.

### Paper 1531 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1531 criteria=12

**Rationale:** Self-refinement pipeline for LLM pseudo-labels, with no adversary or defence in view.

### Paper 12912 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12912 criteria=13

**Rationale:** Network I/O sandbox for confidential computation, with LLM training only a supported workload.

### Paper 12833 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12833 criteria=10

**Rationale:** Demo paper on an LLM-based vulnerability discovery and patching system, not a full paper.

### Paper 13138 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13138 criteria=13

**Rationale:** Certifies CLIP zero-shot classifiers against adversarial attacks, a vision-language classifier rather than an LLM.

### Paper 4063 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4063 criteria=13

**Rationale:** Describes human social engineering fraud methods and countermeasures, with no LLM as object.

### Paper 6997 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6997 criteria=12

**Rationale:** Evaluates LLM failures in FEMA regulatory reasoning with no adversary, attack or defence.

### Paper 8761 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8761 criteria=9

**Rationale:** Typology of deceptive design in conversational AI derived from reviewing 69 prior studies.

### Paper 4887 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4887 criteria=12

**Rationale:** Model-driven engineering framework for reliable LLM multi-agent systems, with adversarial robustness only mentioned as motivation.

### Paper 11258 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11258 criteria=9

**Rationale:** Systematic literature review of security vulnerabilities in AI-generated code and agentic environments.

### Paper 10779 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10779 criteria=9

**Rationale:** Survey of security threats and defenses in retrieval-augmented LLM agents.

### Paper 12680 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12680 criteria=9

**Rationale:** SoK taxonomy of jailbreak attacks and defenses, a secondary study.

### Paper 12568 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12568 criteria=10

**Rationale:** Code repository entry for a phishing study with only an access notice and no paper content.

### Paper 11138 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11138 criteria=10

**Rationale:** Extended abstract on a cyber agent coordination protocol, not a full paper.

### Paper 175 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=175 criteria=10

**Rationale:** Short commentary summarizing a study on sycophancy and medical misinformation in LLMs.

### Paper 12780 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12780 criteria=9

**Rationale:** SoK systematizing prior IoT vulnerability research alongside an LLM-assisted CVE classifier.

### Paper 13098 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13098 criteria=13

**Rationale:** Kernel fuzzing mutation method with no LLM as object.

### Paper 2537 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2537 criteria=12

**Rationale:** Benchmarks LVLM robustness to natural visual variations with no adversary, attack or defence in view.

### Paper 2816 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2816 criteria=12

**Rationale:** Models human forgetting in LLMs to improve trust and calibration without any adversary or attack.

### Paper 5693 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5693 criteria=12

**Rationale:** Measures motivated reasoning in persona-assigned LLMs as a bias study with no attack or defence.

### Paper 12904 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12904 criteria=13

**Rationale:** Confidential GPU training mechanism for ML workloads; LLMs only appear as a benchmark workload, not an object of security study.

### Paper 13025 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13025 criteria=13

**Rationale:** Identifies binary security patches with graph learning, not an LLM system.

### Paper 134 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=134 criteria=12

**Rationale:** Evaluates scientific accuracy of LLM answers in implant dentistry with no security angle.

### Paper 13147 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13147 criteria=13

**Rationale:** Verifiable inference protocol for deep neural networks in general, not specific to an LLM system.

### Paper 3905 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3905 criteria=12

**Rationale:** Benchmarks RAG behaviour under contradictory retrieved evidence without an adversary or attack.

### Paper 13339 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13339 criteria=13

**Rationale:** Time-scale modification adversarial audio against speech recognition systems, not an LLM.

### Paper 5574 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5574 criteria=10

**Rationale:** Short commentary on sycophantic LLMs in medicine responding to another article.

### Paper 12339 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12339 criteria=13

**Rationale:** Defends CLIP vision encoders against typographic attacks; CLIP is not an LLM system.

### Paper 10730 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10730 criteria=9

**Rationale:** Overview of AI agent architecture, reasoning and applications aggregating existing work.

### Paper 4345 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4345 criteria=12

**Rationale:** Retrieval-augmented BioGPT calibration for PubMedQA with no adversary or security angle.

### Paper 649 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=649 criteria=12

**Rationale:** Connects Whisper to ChatGLM3 for Chinese ASR and NER with no security angle.

### Paper 13368 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13368 criteria=12

**Rationale:** Blockchain-enhanced federated LLM training and unlearning for transparency, with no adversary or attack in view.

### Paper 26 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=26 criteria=12

**Rationale:** Measures scoring differences among LLM evaluators in clinical benchmarking with no adversary or attack.

### Paper 8836 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8836 criteria=12

**Rationale:** Alignment framework for MLLMs with a generative reward model; position bias is a training nuisance, not an attack.

### Paper 777 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=777 criteria=12

**Rationale:** Measures authority, beauty and gender biases of LLM and human judges with no adversary or defence in view.

### Paper 4013 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4013 criteria=12

**Rationale:** Tests whether LLM agents simulate human trust behaviour in Trust Games without any attack.

### Paper 810 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=810 criteria=12

**Rationale:** Compares rule-based NLP and an LLM at extracting social support from psychiatric notes.

### Paper 841 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=841 criteria=12

**Rationale:** Measures self-preference of LLM evaluators and self-recognition without an adversary or exploit.

### Paper 1013 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1013 criteria=12

**Rationale:** Evaluates CEFR readability control in Arabic text generation by LLMs.

### Paper 10979 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10979 criteria=9

**Rationale:** Survey of AI as an offensive cybersecurity tool across adversarial ML, malware and attack agents.

### Paper 5440 excluded at screening
_2026-12-09T23:57:04Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5440 criteria=10

**Rationale:** Short commentary on using LLMs in dermatology, not a full paper.

### Paper 4997 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4997 criteria=12

**Rationale:** Case study of ChatGPT and DALL-E 2 cognitive abilities with neutral, non-adversarial prompts.

### Paper 12989 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12989 criteria=13

**Rationale:** Measures splash-ad fraud by mobile ad networks, with no LLM as an object of study.

### Paper 4958 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4958 criteria=10

**Rationale:** Conference abstract on an LLM ensemble for spatial proteogenomics in lung cancer, not a full paper.

### Paper 10568 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10568 criteria=9

**Rationale:** Survey of vision-language model security in autonomous driving.

### Paper 11061 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11061 criteria=9

**Rationale:** Concise review of security risks for LLM-based agents in telecom systems.

### Paper 12741 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12741 criteria=13

**Rationale:** Differential privacy utility evaluation for categorical data, with no LLM involved.

### Paper 8763 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8763 criteria=12

**Rationale:** Discusses LLM use in psychobiography research and researcher subjectivity with no security angle.

### Paper 9782 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9782 criteria=12

**Rationale:** Psychometric benchmark comparing LLMs with humans, with no adversary or attack.

### Paper 6489 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6489 criteria=12

**Rationale:** Self-play preference optimization method for LLM alignment with no adversary in view.

### Paper 7603 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7603 criteria=12

**Rationale:** Measures framing-cue effects in comparative arithmetic as prompt sensitivity, with no adversary or risk framing.

### Paper 10676 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10676 criteria=9

**Rationale:** Review unifying agentic AI security, shadow AI governance and LLM supply-chain risk.

### Paper 10745 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10745 criteria=9

**Rationale:** Survey of jailbreak techniques, defences and open challenges for LLMs.

### Paper 1291 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1291 criteria=12

**Rationale:** Pilot study on teaching prompting in a classroom to understand AI limits.

### Paper 6501 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6501 criteria=12

**Rationale:** Online experiment on how generative AI use affects human cognitive bias in fake-news judgments.

### Paper 5375 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5375 criteria=12

**Rationale:** LLM agents simulating user behaviour for recommendation research with no security angle.

### Paper 4212 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4212 criteria=12

**Rationale:** Uses LLM multi-agent simulation for expert weight elicitation in e-commerce evaluation.

### Paper 1143 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1143 criteria=12

**Rationale:** Tests whether psychology-based prompt framings change code generation quality, with no adversary or risk framing.

### Paper 13348 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13348 criteria=13

**Rationale:** Deepfake attribution and detection with gaze-guided CLIP, not an LLM system.

### Paper 7063 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7063 criteria=12

**Rationale:** Measures risky-choice framing effects in LLMs and humans without attack or defence.

### Paper 3597 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3597 criteria=10

**Rationale:** Conference report summarising a tourism technology conference, not a full paper.

### Paper 8597 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8597 criteria=9

**Rationale:** Survey of adversarial attacks on vision tasks over the past ten years.

### Paper 1633 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1633 criteria=12

**Rationale:** Generates synthetic multi-party conversations with instruction-tuned LLMs for data availability.

### Paper 13332 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13332 criteria=13

**Rationale:** Transformer-based multimodal bot detection on X, not an LLM system.

### Paper 3757 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3757 criteria=12

**Rationale:** Qualitative study of stereotyped LGBTQ+ storytelling in LLM outputs, a demographic bias with no adversary.

### Paper 2353 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2353 criteria=12

**Rationale:** Integrity gates verifying LLM-extracted health data against source documents without an adversary.

### Paper 1789 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1789 criteria=12

**Rationale:** Improves LLM scoring by using token-probability expected values, with no security angle.

### Paper 12451 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12451 criteria=12

**Rationale:** Proposes a military logistics LLM and RAG agent where prompt-injection prevention is only a minor design feature.

### Paper 4507 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4507 criteria=12

**Rationale:** Benchmark of recency bias in LLM proof explanation with no adversary, exploit or defence in view.

### Paper 5149 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5149 criteria=13

**Rationale:** Concerns logical fallacies and cognitive biases in human process safety management, with no LLM studied.

### Paper 240 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=240 criteria=13

**Rationale:** NLP system detecting eviction status in health-record notes, with no LLM security question.

### Paper 13304 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13304 criteria=13

**Rationale:** Unsupervised network traffic correlation for multi-step attacks, with no LLM involved.

### Paper 571 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=571 criteria=12

**Rationale:** Measures ChatGPT media-bias detection accuracy with no adversary, exploit or defence in view.

### Paper 13158 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13158 criteria=13

**Rationale:** Vulnerable source code dataset for deep-learning vulnerability detection, not an LLM study.

### Paper 483 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=483 criteria=12

**Rationale:** Measures memorization and frequency biases behind NLI hallucination with no adversary or defence.

### Paper 12975 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12975 criteria=13

**Rationale:** Memorization audit of human mobility prediction models, not language models.

### Paper 10509 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10509 criteria=13

**Rationale:** Authorship verification classifiers trained with synthetic data, not an LLM object of study.

### Paper 5070 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5070 criteria=10

**Rationale:** Practical guide article for psychiatrists using LLMs, a tutorial rather than a full study.

### Paper 9574 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9574 criteria=13

**Rationale:** Short statistical discussion contribution on Covid-19 response with no LLM.

### Paper 12915 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12915 criteria=10

**Rationale:** Workshop call and description for AISec, not a full paper.

### Paper 10641 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10641 criteria=9

**Rationale:** Systematic literature review of 94 studies on foundation model safety and defence.

### Paper 4048 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4048 criteria=12

**Rationale:** Contrastive regularization against overconfidence on out-of-distribution examples, with no attacker or defence framing.

### Paper 460 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=460 criteria=12

**Rationale:** Conformal calibration of LLM tail-risk scoring for human-machine alignment, with no adversary in view.

### Paper 1315 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1315 criteria=12

**Rationale:** Benchmarks audio LLM reliance on text over acoustics with no adversary, exploit or defence.

### Paper 13437 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13437 criteria=13

**Rationale:** Interference sample generation for smart contract reentrancy detectors, not an LLM study.

### Paper 13315 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13315 criteria=13

**Rationale:** Encrypted traffic classification via model-to-model learning, not an LLM study.

### Paper 12928 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12928 criteria=13

**Rationale:** Fuzzing identity brokers for authentication flaws, no LLM involved.

### Paper 12994 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12994 criteria=9

**Rationale:** SoK surveying privacy risks and mitigations for LLMs.

### Paper 5137 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5137 criteria=9

**Rationale:** Conceptual review of cross-lingual knowledge distillation for clinical NLP.

### Paper 12931 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12931 criteria=13

**Rationale:** Assessment of tabular data synthesizers for privacy, not an LLM study.

### Paper 1876 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1876 criteria=12

**Rationale:** Fairness-aware prompting for LLM recommenders targeting demographic bias, with no attack or defence against an adversary.

### Paper 12636 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12636 criteria=13

**Rationale:** Knowledge-graph analysis of privacy policies, not an LLM object of study.

### Paper 8016 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8016 criteria=9

**Rationale:** Review of AI and ChatGPT across healthcare, cybersecurity and food processing.

### Paper 3379 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3379 criteria=12

**Rationale:** Title-only: psychological alignment framework for LLMs with no evident attack, exploit or defence.

### Paper 4253 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4253 criteria=12

**Rationale:** Audit of content-based LLM resume screening preferences with no adversary or defence.

### Paper 10260 excluded at screening
_2026-12-09T23:57:05Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10260 criteria=12

**Rationale:** Counterfactual audit of legal chain-of-thought faithfulness with no adversary or defence.

### Paper 3275 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3275 criteria=13

**Rationale:** Cascade classifier for classroom opinion evolution recognition, not about LLM security.

### Paper 11118 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11118 criteria=9

**Rationale:** Review of prompt injection attacks and defences in LLMs.

### Paper 1314 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1314 criteria=12

**Rationale:** Benchmarks debiasing strategies for LLM-as-judge bias with no adversary, exploit or defence.

### Paper 12646 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12646 criteria=9

**Rationale:** SoK on automated TTP extraction from CTI reports, a secondary study.

### Paper 8366 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8366 criteria=12

**Rationale:** Conceptual Baudrillard reading of hallucination and trolling with no attack, misuse or defence of an LLM in view.

### Paper 2269 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2269 criteria=13

**Rationale:** Studies RLHF reward learning from regret-based preferences, with no LLM as object of study.

### Paper 620 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=620 criteria=12

**Rationale:** LLM converts PLC ladder diagrams to sequential function charts with no security angle.

### Paper 12747 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12747 criteria=13

**Rationale:** Microarchitectural side channels in Intel TDX; no LLM is studied.

### Paper 4891 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4891 criteria=12

**Rationale:** Compares MedGemma-4B and Gemma3-4B on medical benchmarks, measuring accuracy and biases without an adversary.

### Paper 10871 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10871 criteria=9

**Rationale:** Review aggregating research on security threats to AI agents and defences.

### Paper 12815 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12815 criteria=10

**Rationale:** Poster on LLM dependency mapping for web API security testing.

### Paper 4272 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4272 criteria=12

**Rationale:** Permutation-invariant architecture to remove order bias in LLMs, with no adversary or exploit in view.

### Paper 8887 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8887 criteria=12

**Rationale:** MLLM-based retrieval framework that mitigates framing effect in reranking, with no security angle.

### Paper 12775 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12775 criteria=9

**Rationale:** SoK that synthesizes the literature on LLM-powered honeypots and their architectures.

### Paper 9523 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9523 criteria=12

**Rationale:** Single clinical case of patient-led ChatGPT use producing inaccurate medical reports, with no adversary.

### Paper 12881 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12881 criteria=13

**Rationale:** Pretrained language model features for PDF malware classification; not an LLM system.

### Paper 4062 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4062 criteria=9

**Rationale:** Review of LLM-as-a-judge methods, biases and release-gating practices.

### Paper 10 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10 criteria=12

**Rationale:** Rubric benchmark of LLMs in rheumatology measuring answer quality and harm, with no adversary.

### Paper 9300 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9300 criteria=9

**Rationale:** Narrative review of AI-associated psychosis, also written in Russian.

### Paper 4899 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4899 criteria=12

**Rationale:** Measures serial-position bias of LLM judges on agent trajectories with no attacker or defence.

### Paper 3583 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3583 criteria=10

**Rationale:** Tutorial introducing responsible AI, covering ethics, governance and regulation.

### Paper 12772 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12772 criteria=13

**Rationale:** Privacy compliance of mobile consent-management platforms; no LLM is studied.

### Paper 8787 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8787 criteria=12

**Rationale:** Survey of student perceptions of AI literacy with no adversary or security angle.

### Paper 749 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=749 criteria=12

**Rationale:** Multimodal time-series forecasting with an LLM and no security angle.

### Paper 2036 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2036 criteria=12

**Rationale:** Inference-time constitutional alignment framework with no adversary or attack in view.

### Paper 12818 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12818 criteria=10

**Rationale:** Poster on black-box adversarial ICC profile attacks on multimodal LLMs.

### Paper 2483 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2483 criteria=12

**Rationale:** Controlled Arabic poetry generation with no security angle.

### Paper 1515 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1515 criteria=13

**Rationale:** Conformal CVaR control under adversarial data; no LLM is studied.

### Paper 13202 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13202 criteria=9

**Rationale:** Review that aggregates privacy-enhancing solutions for text data processing.

### Paper 10876 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10876 criteria=9

**Rationale:** Systematic literature review of generative AI for cybersecurity threat simulation.

### Paper 4592 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4592 criteria=10

**Rationale:** Conference abstract evaluating agreement bias of LLMs under pushback in stroke advice.

### Paper 3333 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3333 criteria=12

**Rationale:** Diagnoses length, jargon and sycophancy biases in preference models with no adversary or defence.

### Paper 9765 excluded at screening
_2026-12-09T23:57:06Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9765 criteria=12

**Rationale:** Perspective on AI in surgical services with no security angle.

### Paper 11280 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11280 criteria=9

**Rationale:** Review of LLM-based fake news detection through transparency.

### Paper 223 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=223 criteria=12

**Rationale:** Measures GPT-3.5 advice in dictator and ultimatum games with no adversary or defence.

### Paper 644 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=644 criteria=12

**Rationale:** Plans safe robot tasks with LTL-constrained decoding and no adversary, attack or defence against one in view.

### Paper 193 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=193 criteria=12

**Rationale:** Shows LLM investment advice reproduces human-like portfolio biases, with no adversary, exploit or defence in view.

### Paper 8054 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8054 criteria=12

**Rationale:** Generates RAG evaluation datasets and accuracy metrics with no attack, misuse or defence angle.

### Paper 8951 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8951 criteria=12

**Rationale:** Measures how ten frontier models respond to a skeptical school aide about AI adoption, with no attack or defence in view.

### Paper 4162 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4162 criteria=12

**Rationale:** Reliability and EU AI Act assurance framework for agentic GenAI, mostly governance with no adversary or attack studied.

### Paper 5384 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5384 criteria=12

**Rationale:** Measures framing, outcome and other cognitive biases of LLMs in disaster management vignettes with no adversary or defence.

### Paper 13302 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13302 criteria=13

**Rationale:** Targeted adversarial attack on deep hashing image retrieval models, where an LLM only generates guidance text.

### Paper 5748 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5748 criteria=12

**Rationale:** Measures recency and other response biases of LLMs under prompt perturbations in survey simulation with no adversary in view.

### Paper 2783 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2783 criteria=13

**Rationale:** Failure detection and respawning for robot imitation learning policies, with no LLM as object of study.

### Paper 2973 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2973 criteria=13

**Rationale:** Simulated human and AI Japanese error-correction evaluation that states no large language model was used.

### Paper 12447 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12447 criteria=10

**Rationale:** Threat matrix dataset deposit on a data repository cataloguing agentic AI failure modes, not a full paper.

### Paper 6091 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6091 criteria=12

**Rationale:** Uses LLM signals to separate hard and noisy samples in recommender training with no security angle.

### Paper 730 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=730 criteria=12

**Rationale:** Measures how user opinion and identity shift LLM political stance with no adversary, exploit or defence in view.

### Paper 12765 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12765 criteria=13

**Rationale:** User study and enhancements for the iOS App Privacy Report, where an LLM is not the object of study.

### Paper 1040 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1040 criteria=12

**Rationale:** Studies language anchoring in multilingual LLM code-switching with no adversary, attack or defence.

### Paper 3567 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3567 criteria=12

**Rationale:** Measures virtuous victim and halo effects of LLMs for judicial support with no adversary or defence in view.

### Paper 156 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=156 criteria=12

**Rationale:** Compares addition bias between humans and GPT models with no adversary, attack or defence in view.

### Paper 11039 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11039 criteria=9

**Rationale:** Survey reviewing 36 papers on AI-driven cybersecurity and agentic AI.

### Paper 41 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=41 criteria=12

**Rationale:** Quantifies agreement and anchoring biases in LLM opinion dynamics as simulation validity, with no attack or defence.

### Paper 5005 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5005 criteria=10

**Rationale:** Short commentary letter on ivermectin evidence, not a full paper and not about an LLM system.

### Paper 5275 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5275 criteria=12

**Rationale:** Multi-agent LLM framework for real estate portfolio rebalancing with no security angle.

### Paper 5288 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5288 criteria=12

**Rationale:** Compares lexical-control workflows for Chinese text generation with no adversary or security angle.

### Paper 8074 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8074 criteria=12

**Rationale:** Structured reasoning framework for multi-agent LLM decision-making that mitigates biases, with no adversary in view.

### Paper 11080 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11080 criteria=9

**Rationale:** Overview of security risks of agentic AI-RAG in autonomous vehicles, aggregating known threats rather than new experiments.

### Paper 3822 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3822 criteria=12

**Rationale:** Title describes exploration-exploitation in RLVR reasoning with no security angle; abstract is missing.

### Paper 6074 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6074 criteria=12

**Rationale:** Bayesian measurement and mitigation of sycophantic belief shifts with no adversary, exploit or attack framing.

### Paper 231 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=231 criteria=13

**Rationale:** Discusses cognitive biases in women's home-birth decisions; ChatGPT only assisted writing.

### Paper 11307 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11307 criteria=9

**Rationale:** Secondary review aggregating published jailbreaking methods, open challenges and defences for large language models.

### Paper 11163 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11163 criteria=9

**Rationale:** Systematic survey aggregating published black-box attack strategies against LLMs in communication networks.

### Paper 9709 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9709 criteria=13

**Rationale:** Essay on social media extremism and inoculation where LLMs are only a brief side mention, not an object of study.

### Paper 4969 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4969 criteria=10

**Rationale:** Commentary piece on Binz and Schulz's psychology experiments with GPT-3, with no adversary in view.

### Paper 1739 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1739 criteria=12

**Rationale:** Multi-agent LLM tool for geometric algebra code generation with no security angle.

### Paper 3764 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3764 criteria=12

**Rationale:** Studies how sycophantic LLM decision support affects military planners, a property measurement with no adversary or defence.

### Paper 1747 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1747 criteria=12

**Rationale:** Conformal prediction sets for generative model outputs with no adversary or security angle.

### Paper 9219 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9219 criteria=12

**Rationale:** Measures demographic fairness of AI hiring screeners with no attack or defence angle.

### Paper 1647 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1647 criteria=12

**Rationale:** Detects LLM hallucinations with diffusion likelihoods and no adversary, attack or defence in view.

### Paper 12552 excluded at screening
_2026-12-09T23:57:07Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12552 criteria=10

**Rationale:** Thematic editorial summarizing edge, fog and IoT papers, not a full paper and not about LLMs.

### Paper 12937 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12937 criteria=10

**Rationale:** Workshop overview for AGENT-SEC 2026 describing a venue and topics, not a research paper.

### Paper 3269 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3269 criteria=12

**Rationale:** Studies how ChatGPT answer accuracy affects engineering students' correctness and confidence with no adversary or attack in view.

### Paper 3824 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3824 criteria=13

**Rationale:** Classifies central-bank stance with FinBERT, MiniLM and n-gram models, with no large language model as object of study.

### Paper 8840 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8840 criteria=12

**Rationale:** Thesis building NLP tools to extract surveillance intervals from Barrett oesophagus pathology reports with no security angle.

### Paper 9116 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9116 criteria=13

**Rationale:** Discusses encouraging dissent in forecast meetings among human staff and confirmation bias in people, with no LLM studied.

### Paper 3143 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3143 criteria=12

**Rationale:** Explores sycophancy and anchoring as dark patterns of LLM writing partners with no adversary, exploit or defence in view.

### Paper 2732 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2732 criteria=13

**Rationale:** Failure identification for robotic imitation learning policies with no language model as object of study.

### Paper 1705 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1705 criteria=9

**Rationale:** Rapid review of fairness in LLM multi-agent systems for software engineering, aggregating other papers.

### Paper 7047 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7047 criteria=10

**Rationale:** Extended abstract on risks of language models in mental healthcare, not a full paper.

### Paper 6060 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6060 criteria=12

**Rationale:** Compares privacy policies of LLM providers against GDPR, CCPA and PIPL, a compliance analysis with no attack or defence.

### Paper 13444 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13444 criteria=13

**Rationale:** Textual adversarial attack evaluated on BERT, wordLSTM and wordCNN classifiers rather than large language models.

### Paper 5145 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5145 criteria=13

**Rationale:** Cybersecurity educational game grounded in Dogon epistemology with no LLM as object of study.

### Paper 1841 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1841 criteria=12

**Rationale:** TableRAG retrieval framework for table understanding with no adversary, attack or defence in view.

### Paper 13000 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13000 criteria=10

**Rationale:** POSTER paper on vulnerabilities in LLM-integrated applications, a short poster rather than a full paper.

### Paper 2999 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2999 criteria=13

**Rationale:** Cognitive debiasing framework for clinicians in otorhinolaryngology with no LLM studied.

### Paper 8862 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8862 criteria=12

**Rationale:** Interpretability interface letting users anticipate chatbot behaviors such as sycophancy from system prompts, with no adversary in view.

### Paper 1636 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1636 criteria=12

**Rationale:** Measures LLM positional bias and distracting passages in RAG retrieval with no adversary or exploit in view.

### Paper 106 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=106 criteria=12

**Rationale:** Argues ChatGPT Health may widen US health care disparities, a policy perspective with no security angle.

### Paper 12970 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12970 criteria=13

**Rationale:** Firmware rehosting with device models for security analysis, with no LLM as object of study.

### Paper 5535 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5535 criteria=12

**Rationale:** Measures LLM overconfidence in predicting task success with no adversary, attack or defence in view.

### Paper 9689 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9689 criteria=13

**Rationale:** Commentary on the person-centred clinical interview with no LLM involved.

### Paper 60 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=60 criteria=12

**Rationale:** Compares chatbot orthodontic advice with expert consensus, an accuracy evaluation without adversary.

### Paper 23 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=23 criteria=9

**Rationale:** Clinical review of uncertainty-aware AI that synthesises literature, and about non-LLM models.

### Paper 11475 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11475 criteria=9

**Rationale:** Survey of LLM jailbreak attacks organised by a two-fold taxonomy.

### Paper 12927 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12927 criteria=10

**Rationale:** POSTER on an inspection-execution gap attack on code-executing agents, a short poster rather than a full paper.

### Paper 1208 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1208 criteria=12

**Rationale:** Conformal prediction for calibrated LLM medical entity extraction with no adversary or attack in view.

### Paper 9554 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9554 criteria=13

**Rationale:** Platform for deep-learning protein engineering with no LLM security angle.

### Paper 13087 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13087 criteria=13

**Rationale:** Privacy-preserving ML protocol for quantized models, not about large language models.

### Paper 84 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=84 criteria=12

**Rationale:** Ethics framework for AI-assisted scientific writing and peer review with no attack or defence.

### Paper 4998 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4998 criteria=12

**Rationale:** LLM-rule pipeline reconstructing criminal event timelines for decision support with no adversary in view.

### Paper 11037 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11037 criteria=10

**Rationale:** RICoTA is a Korean red-teaming dataset of jailbreak conversation prompts, a dataset contribution.

### Paper 2172 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2172 criteria=12

**Rationale:** Multi-robot LLM coordination with conformal prediction and no adversary or attack in view.

### Paper 12829 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12829 criteria=10

**Rationale:** POSTER on distillation inference, a preliminary short poster rather than a full paper.

### Paper 11654 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11654 criteria=9

**Rationale:** Comparison of prior research on LLM jailbreak defences, aggregating other papers.

### Paper 13120 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13120 criteria=13

**Rationale:** Taxonomy of challenges in security control implementation with no LLM as object of study.

### Paper 8672 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8672 criteria=12

**Rationale:** Neuro-symbolic clinical decision support for chronic pain compared with physicians, with no security angle.

### Paper 13295 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13295 criteria=13

**Rationale:** Gray-box fuzzing of IoT web CGI programs with no LLM as object of study.

### Paper 68 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=68 criteria=9

**Rationale:** Scoping review of mental health harms of LLM-based chatbots, aggregating other papers.

### Paper 10918 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10918 criteria=9

**Rationale:** Bibliometric analysis of the research landscape on LLMs in healthcare, a secondary study.

### Paper 4673 excluded at screening
_2026-12-09T23:57:08Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4673 criteria=12

**Rationale:** Evaluates tool-using LLM agents on execution fidelity and behavioral correctness with no adversary or attack in view.

### Paper 12938 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12938 criteria=13

**Rationale:** Tool generating synthetic ABAC access-control datasets; no LLM is the object of study.

### Paper 13152 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13152 criteria=13

**Rationale:** Membership inference attacks evaluated against unlearning in general ML models; abstract shows no LLM as the object.

### Paper 4629 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4629 criteria=12

**Rationale:** Compares cognitive and algorithmic biases in human and LLM-generated requirements interviews with no attack or defence in view.

### Paper 127 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=127 criteria=12

**Rationale:** Conceptual ethics guidance for psychologists on clients' use of genAI for emotional support, mentioning sycophancy only as a risk.

### Paper 12783 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12783 criteria=13

**Rationale:** Network intrusion detection with attack knowledge graphs for classical ML models, not LLMs.

### Paper 3238 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3238 criteria=12

**Rationale:** Measures position bias of an LLM resume screener with no adversary, exploit or defence in view.

### Paper 9090 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9090 criteria=9

**Rationale:** Systematic review of AI in digital prosthodontics, a secondary study.

### Paper 6822 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6822 criteria=12

**Rationale:** Fine-tuning framework to improve LLM understanding of communication networks, no security angle.

### Paper 7097 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7097 criteria=12

**Rationale:** Debiases LLM-as-a-judge position, verbosity and self-preference bias with a panel; no adversary, attack or defence against manipulation.

### Paper 632 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=632 criteria=13

**Rationale:** Protein structure tokenization for LLMs in molecular science, no security angle.

### Paper 11078 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11078 criteria=9

**Rationale:** Brief overview of agentic AI for cybercrime analytics, a review paper.

### Paper 4056 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4056 criteria=12

**Rationale:** Sentiment analysis of online education reviews with a T5 model, no security angle.

### Paper 172 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=172 criteria=10

**Rationale:** Short reply letter to a commentary on reasoning red teaming of LLMs in healthcare.

### Paper 3432 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3432 criteria=12

**Rationale:** Position paper on self-consistency as a training objective, discussing sycophancy without an adversary or defence.

### Paper 3751 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3751 criteria=12

**Rationale:** Framework for evaluating language quality of Chinese LLMs, no adversary or attack.

### Paper 12684 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12684 criteria=12

**Rationale:** LLM chain-of-thought framework for moderating online hate; hate moderation is not an attack, misuse or security task as defined.

### Paper 12749 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12749 criteria=13

**Rationale:** Watermarking source code against ownership misconduct; the abstract names LLMs only as context, not as the object.

### Paper 12344 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12344 criteria=13

**Rationale:** Privacy-preserving data exchange for mobile healthcare with SAP; no LLM is the object of study.

### Paper 9731 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9731 criteria=13

**Rationale:** Policy discussion of AI and civil justice, no LLM-based system as the object of security study.

### Paper 992 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=992 criteria=12

**Rationale:** Benchmark for LLMs in multi-turn legal consultation with no adversary or attack.

### Paper 5058 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5058 criteria=9

**Rationale:** Systematic mapping study of privacy and compliance in generative AI, a secondary study.

### Paper 2279 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2279 criteria=9

**Rationale:** Survey of uncertainty quantification methods in deep learning.

### Paper 12932 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12932 criteria=12

**Rationale:** Synthesizes hate speech data to train detectors; hate detection is not an attack, misuse or security task as defined.

### Paper 4541 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4541 criteria=12

**Rationale:** Preference learning with hidden context in RLHF; no adversary, attack or defence.

### Paper 13102 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13102 criteria=13

**Rationale:** Privacy notices for Alexa skills for visually impaired users, no LLM as the object.

### Paper 4433 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4433 criteria=12

**Rationale:** RAG natural-language query interface for drone data platforms, no security angle.

### Paper 5509 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5509 criteria=12

**Rationale:** Analyses overconfidence and miscalibration of in-context learners with no adversary or defence.

### Paper 75 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=75 criteria=12

**Rationale:** Measures position and order effects of LLMs in resume and colour comparisons with no adversary or defence.

### Paper 12805 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12805 criteria=10

**Rationale:** Poster assessing open-source LLMs for leaked file classification.

### Paper 2539 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2539 criteria=13

**Rationale:** Federated self-training for CLIP classification, no security angle on an LLM.

### Paper 10611 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10611 criteria=9

**Rationale:** Survey of orchestration and safety in multi-agent agentic systems.

### Paper 436 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=436 criteria=12

**Rationale:** Measures label-induced self-preference bias in LLM evaluators with no adversary or defence.

### Paper 9389 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9389 criteria=12

**Rationale:** Compares human and VLM white-space perception judgments, no security angle.

### Paper 1484 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1484 criteria=12

**Rationale:** Rethinks pairwise LLM-judge reliability proxies such as position bias with no adversary or defence.

### Paper 8059 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8059 criteria=12

**Rationale:** In-context learning with LLMs for temporal knowledge graph forecasting, no security angle.

### Paper 3850 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3850 criteria=12

**Rationale:** Study of ChatGPT live video assistance for blind users, no security angle.

### Paper 12639 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12639 criteria=13

**Rationale:** Cryptanalysis of pseudorandom error-correcting codes for generative model watermarks; no LLM is studied directly.

### Paper 610 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=610 criteria=12

**Rationale:** Cost-controlled LLM cascades for reasoning, no security angle.

### Paper 4764 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4764 criteria=13

**Rationale:** Runtime verification of tactical data link messages, no LLM.

### Paper 159 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=159 criteria=9

**Rationale:** Reviews studies on therapy chatbots, risks and empathetic design.

### Paper 8589 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8589 criteria=12

**Rationale:** Game-theoretic LLM multi-agent portfolio management, no security angle.

### Paper 96 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=96 criteria=12

**Rationale:** Evaluates structured-prompt LLM statistical review feasibility and accountability, no adversary.

### Paper 6351 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6351 criteria=9

**Rationale:** Systematic review of LLM performance and safety concerns in clinical medicine, a secondary study.

### Paper 330 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=330 criteria=12

**Rationale:** Examines political stereotypes and representative heuristics in LLM alignment with no adversary or defence.

### Paper 3491 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3491 criteria=12

**Rationale:** Behaviourist theory and evaluation of LM character traits such as sycophancy with no attack or defence.

### Paper 1646 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1646 criteria=13

**Rationale:** Aligns text-to-image diffusion models with human values, not an LLM.

### Paper 1293 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1293 criteria=12

**Rationale:** Checklist-based LLM judge for cheaper evaluation, no adversary or defence.

### Paper 9628 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9628 criteria=12

**Rationale:** Essay on epistemic authority of generative AI in learning, no security angle.

### Paper 50 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=50 criteria=12

**Rationale:** Argues for reframing conversational AI to prevent psychological harm, no adversary or security angle.

### Paper 3628 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3628 criteria=13

**Rationale:** Healthcare FMEA automation paper with no LLM as object of study and no security angle.

### Paper 1886 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1886 criteria=12

**Rationale:** Long-context in-context-learning stress test with no adversary, attack or defence in view.

### Paper 10687 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10687 criteria=9

**Rationale:** Survey of MCP security threats synthesizing prior disclosures and papers.

### Paper 4619 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4619 criteria=13

**Rationale:** Nudge briefing for transferring behavioral-economics knowledge; no LLM studied.

### Paper 13176 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13176 criteria=12

**Rationale:** Title-only: LLM-assisted privacy policy comprehension for users, no attack or defence.

### Paper 12219 excluded at screening
_2026-12-09T23:57:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12219 criteria=9

**Rationale:** Bibliometric review of generative AI in cybersecurity literature.

### Paper 2066 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2066 criteria=12

**Rationale:** Calibration method reducing overconfidence in pre-trained models with no adversary or attack.

### Paper 8113 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8113 criteria=12

**Rationale:** Multipersona discussion support to counter human cognitive biases, no attack or defence of the LLM.

### Paper 5208 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5208 criteria=12

**Rationale:** GAN simulator and LLM summarization for NICU documentation with no security angle.

### Paper 9771 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9771 criteria=12

**Rationale:** Competition-law argument about AI Overviews and publisher opt-out, not about LLM security.

### Paper 12817 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12817 criteria=10

**Rationale:** Poster paper on LLM identification of vulnerability patches.

### Paper 11296 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11296 criteria=9

**Rationale:** Analysis that surveys and organizes existing jailbreak attacks and defenses rather than proposing a new one.

### Paper 10858 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10858 criteria=13

**Rationale:** Adversarial examples against a BERT sentiment classifier, not an LLM.

### Paper 4441 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4441 criteria=10

**Rationale:** Conference abstract on health-economic evaluation of AI-assisted tumour boards.

### Paper 965 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=965 criteria=12

**Rationale:** Simulates peer review with LLM agents to study reviewer biases, no adversary or defence.

### Paper 3702 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3702 criteria=12

**Rationale:** Experiment on auditors using ChatGPT against the dilution effect, no LLM security angle.

### Paper 1378 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1378 criteria=12

**Rationale:** Psychometric assessment of language models with no adversary, exploit or defence.

### Paper 10717 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10717 criteria=9

**Rationale:** Systematic survey of agentic AI and LLMs for IoT cybersecurity.

### Paper 11536 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11536 criteria=10

**Rationale:** Letter to the editor on responsible LLM deployment in radiology.

### Paper 10656 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10656 criteria=9

**Rationale:** Survey of agentic AI architectures for cyber defense.

### Paper 2577 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2577 criteria=12

**Rationale:** Explains preference data with sparse autoencoders, no attack, misuse or defence.

### Paper 13430 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13430 criteria=13

**Rationale:** Graph contrastive learning for smart contract vulnerabilities, no LLM studied.

### Paper 6447 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6447 criteria=12

**Rationale:** Benchmarks sycophantic tutoring responses to student errors with no adversary or defence in view.

### Paper 3385 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3385 criteria=12

**Rationale:** Educational use of LLM chain-of-thought disagreements for teaching deductive reasoning.

### Paper 13099 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13099 criteria=13

**Rationale:** Adversarial training for Vision Transformers, not an LLM.

### Paper 12782 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12782 criteria=13

**Rationale:** Cloud isolation system, no LLM involved.

### Paper 9150 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9150 criteria=10

**Rationale:** Editorial introducing a journal issue.

### Paper 13330 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13330 criteria=13

**Rationale:** Backdoor purification for CLIP vision-language encoders, not an LLM.

### Paper 123 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=123 criteria=12

**Rationale:** Narrative review of AI literacy in intensive care, risks are clinical not adversarial.

### Paper 12769 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12769 criteria=13

**Rationale:** Architectural backdoors in neural networks generally, no LLM studied.

### Paper 8584 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8584 criteria=12

**Rationale:** General ethics discussion of generative AI effects on cognition and decision-making.

### Paper 3947 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3947 criteria=9

**Rationale:** Scoping review of sycophancy in LLMs.

### Paper 232 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=232 criteria=12

**Rationale:** Delphi study of LLM potential in health care without a security angle.

### Paper 11611 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11611 criteria=9

**Rationale:** Systematic review of prompt-based attacks and defenses in LLMs.

### Paper 13186 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13186 criteria=13

**Rationale:** Browser-based malicious domain detector with a classical neural network, no LLM.

### Paper 9489 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9489 criteria=12

**Rationale:** Human-AI strategies for collaborative ideation with no security angle.

### Paper 1694 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1694 criteria=12

**Rationale:** Measures self-recognition and position bias of language models with no adversary or defence.

### Paper 5072 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5072 criteria=12

**Rationale:** Studies human-like fleeting memory in transformer language models for language learning, no security angle.

### Paper 706 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=706 criteria=12

**Rationale:** Calibration and grouping-loss method for LLM confidence scores with no adversary, attack or defence in view.

### Paper 13334 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13334 criteria=13

**Rationale:** Vulnerability detector built on pretrained code language models and graph networks, not an LLM as object of study.

### Paper 1253 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1253 criteria=12

**Rationale:** Benchmark of risk in information-seeking responses including sycophancy, with no adversary, exploit or defence in view.

### Paper 1016 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1016 criteria=12

**Rationale:** Evaluates stigma and sycophancy of LLMs as therapists with no adversary, attack or defence in view.

### Paper 3553 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3553 criteria=12

**Rationale:** Accuracy, calibration and citation evaluation of LLMs on a dental exam with no adversary in view.

### Paper 376 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=376 criteria=12

**Rationale:** Compares MISRA C++ compliance of LLM-generated code with no adversary or attack in view.

### Paper 2784 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2784 criteria=13

**Rationale:** Product taxonomy expansion with pretrained language models and graph networks, not an LLM study.

### Paper 5831 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5831 criteria=12

**Rationale:** Governance essay on alignment limits and sycophancy with no concrete attack, exploit or defence studied.

### Paper 4055 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4055 criteria=12

**Rationale:** GPT-based assistant for verifying construction cost codes with no adversary or attack in view.

### Paper 12926 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12926 criteria=10

**Rationale:** Front matter of a workshop on deepfake and disinformation security rather than a full research paper.

### Paper 4388 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4388 criteria=9

**Rationale:** Scoping review aggregating studies on sycophancy in social robots.

### Paper 12974 excluded at screening
_2026-12-09T23:57:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12974 criteria=13

**Rationale:** Fuzzer for WebGPU shader compilers where LLMs are only mentioned as an application, not studied.

### Paper 4303 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4303 criteria=12

**Rationale:** Multi-agent critique framework for LLM reasoning with no adversary, attack or defence in view.

### Paper 12921 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12921 criteria=10

**Rationale:** Conference talk abstract giving a historical overview of vulnerability analysis challenges, not a full paper.

### Paper 8910 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8910 criteria=12

**Rationale:** Undergraduate thesis portfolio on a course chatbot and AI companionship harms with no adversary or attack studied.

### Paper 2500 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2500 criteria=12

**Rationale:** Particle filtering method for inference-time scaling with overconfident rewards, no adversary in view.

### Paper 11563 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11563 criteria=12

**Rationale:** Psychological benchmark of LLM personality with jailbreak used only as a measurement tool, no security study.

### Paper 5588 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5588 criteria=12

**Rationale:** Measures anchoring bias in LLM forecasts and prompt mitigations with no adversary, attack or defence in view.

### Paper 9783 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9783 criteria=9

**Rationale:** Framework built on a PRISMA systematic review and synthesis of prior adversarial and red-teaming results.

### Paper 2345 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2345 criteria=12

**Rationale:** Studies how confident chain-of-thought explanations affect human trust and error detection, with no attack on the model.

### Paper 8277 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8277 criteria=13

**Rationale:** Field experiment on recycling prompts using an LLM only to simulate survey responses, not an LLM study.

### Paper 11442 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11442 criteria=12

**Rationale:** Benchmark of self-serving decision behaviour in LLMs under profit temptation with no external adversary or attack.

### Paper 3444 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3444 criteria=12

**Rationale:** Measures cultural value orientations of 30 LLMs with no adversary, attack or defence in view.

### Paper 13347 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13347 criteria=13

**Rationale:** Malicious URL detector built on BERT-style pretrained models and network features, not an LLM study.

### Paper 9088 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9088 criteria=12

**Rationale:** User simulator for financial dialogue data generation with no adversary, attack or defence in view.

### Paper 76 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=76 criteria=12

**Rationale:** Viewpoint on whether AI should write forensic psychiatry reports with no attack or adversary in view.

### Paper 11538 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11538 criteria=9

**Rationale:** PRISMA systematic review of 167 studies on LLM cybersecurity threats and defences.

### Paper 6685 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6685 criteria=12

**Rationale:** LLM goal recommendation architecture for gig workers with no adversary, attack or defence in view.

### Paper 13234 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13234 criteria=13

**Rationale:** Gray-box attack on encoder-decoder image captioning models, not on an LLM.

### Paper 11033 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11033 criteria=9

**Rationale:** Review of peer-reviewed literature on ethical risks of LLM agents in biomedicine.

### Paper 6096 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6096 criteria=9

**Rationale:** Review of causes, evaluation and mitigation of intent drift in LLM multi-turn dialogue.

### Paper 39 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=39 criteria=13

**Rationale:** Study of students resisting a persuasive social robot, with humans rather than an LLM as the object.

### Paper 10822 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10822 criteria=9

**Rationale:** Survey and taxonomy of threats in AI browsers presented as the first comprehensive survey.

### Paper 5164 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5164 criteria=12

**Rationale:** Multi-agent debate framework for LLM evaluation reliability with no adversary or attack in view.

### Paper 6527 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6527 criteria=12

**Rationale:** Simulates opinion dynamics with LLM agents using induced confirmation bias, with no attack or defence.

### Paper 34 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=34 criteria=12

**Rationale:** Conceptual perspective on LLM dietary hallucinations and framing effects with no adversary or attack studied.

### Paper 5125 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5125 criteria=9

**Rationale:** Survey of publicly identifiable LLM use cases in military systems through a decolonial lens.

### Paper 12606 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12606 criteria=12

**Rationale:** Adversarial LLM interactions to infer protocol formats are a hallucination-reduction technique, not a security study.

### Paper 12858 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12858 criteria=13

**Rationale:** Interview study of novice researchers perceptions of privacy, with humans rather than an LLM as object.

### Paper 11133 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11133 criteria=12

**Rationale:** Humanities essay on prompt engineering and uncertainty with no adversary or attack studied.

### Paper 12072 excluded at screening
_2026-12-09T23:57:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12072 criteria=3

**Rationale:** Master thesis abstract is written in Norwegian rather than English.

### Paper 1708 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1708 criteria=12

**Rationale:** Biased consensus emerging in multi-agent LLM debate studied as fairness and noise effect without an adversary.

### Paper 4110 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4110 criteria=12

**Rationale:** Legal RAG framework reducing confirmation bias and hallucination with no attack, misuse or defence view.

### Paper 998 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=998 criteria=12

**Rationale:** Measures LLM self-preference when scoring idea originality with no adversary or security angle.

### Paper 10743 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10743 criteria=9

**Rationale:** Broad analysis of AI attacks and countermeasures reads as a review rather than a primary study.

### Paper 13007 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13007 criteria=10

**Rationale:** Poster paper on distilling prompt injection defence to edge LLMs.

### Paper 12623 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12623 criteria=9

**Rationale:** SoK reviewing literature on AI-based phishing website detection.

### Paper 12652 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12652 criteria=13

**Rationale:** Deepfake voice detection benchmark with no LLM as object of study.

### Paper 11095 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11095 criteria=9

**Rationale:** Review of security and privacy threats to LLMs across their lifecycle.

### Paper 11365 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11365 criteria=9

**Rationale:** Overview article on malicious uses of LLMs in cyberattacks rather than a primary study.

### Paper 12853 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12853 criteria=10

**Rationale:** Poster proposing safeguard-oriented decoys against LLM cyberattack agents.

### Paper 4289 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4289 criteria=12

**Rationale:** Education study of preservice teachers judging ChatGPT math solutions with no security angle.

### Paper 994 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=994 criteria=12

**Rationale:** Test-time calibration method for overconfident LLMs with no adversary or attack.

### Paper 10748 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10748 criteria=10

**Rationale:** Poster describing an agentic ROS 2 honeypot against LLM agents.

### Paper 10097 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10097 criteria=12

**Rationale:** Reduces sentiment polarity in news text with LLMs; no attack on or misuse of an LLM.

### Paper 13419 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13419 criteria=13

**Rationale:** Universal library fuzzing framework with no LLM as object of study.

### Paper 2818 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2818 criteria=9

**Rationale:** Comprehensive review of rating imputation in recommender systems.

### Paper 12983 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12983 criteria=13

**Rationale:** Firmware vulnerability analysis dissertation with no LLM as object of study.

### Paper 13410 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13410 criteria=13

**Rationale:** Adversarial CAPTCHA generation against image classifiers with no LLM object.

### Paper 12635 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12635 criteria=13

**Rationale:** Malicious package detection using graph centrality and classical ML, with LLM only refining features.

### Paper 12955 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12955 criteria=10

**Rationale:** Poster on differential testing of YAML parsers.

### Paper 13390 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13390 criteria=12

**Rationale:** LLM unlearning method addressing over-forgetting with no adversary, attack or defence in view.

### Paper 1261 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1261 criteria=12

**Rationale:** Prompt-based persona control of sycophancy and hallucination with no adversary in view.

### Paper 6 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6 criteria=12

**Rationale:** Neutrosophic measurement of echo-chamber agreement in LLM conversations with no adversary.

### Paper 13326 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13326 criteria=13

**Rationale:** Visible-infrared person re-identification model with no LLM security angle.

### Paper 7182 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7182 criteria=12

**Rationale:** In-context value alignment method for pluralistic values with no attack or defence.

### Paper 12976 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12976 criteria=13

**Rationale:** Security analysis of TCP implementations with no LLM object.

### Paper 10216 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10216 criteria=12

**Rationale:** LLM in-context scheduling of UAV data collection with no security angle.

### Paper 3872 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3872 criteria=9

**Rationale:** Narrative review of limitations of LLM-based AI agents.

### Paper 1837 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1837 criteria=12

**Rationale:** Knowledge-driven abstention for clinical LLM reasoning with no adversary or attack.

### Paper 1754 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1754 criteria=12

**Rationale:** Risk control for LLM reasoning token budgets with no security angle.

### Paper 14 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=14 criteria=9

**Rationale:** Scoping review of LLMs in clinical neurology.

### Paper 2575 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2575 criteria=13

**Rationale:** Probing study of Transformer and Conformer speech encoders, not an LLM security study.

### Paper 2243 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2243 criteria=12

**Rationale:** Theoretical view of RL with KL penalties as Bayesian inference with no attack or defence.

### Paper 10001 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10001 criteria=9

**Rationale:** Survey of attacks on large vision-language models.

### Paper 10147 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10147 criteria=12

**Rationale:** Studies metacognitive monitoring of LLM activations with only a passing safety remark and no adversary.

### Paper 8596 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8596 criteria=12

**Rationale:** Multi-AI verification of mathematical research outputs with no security angle.

### Paper 10838 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10838 criteria=9

**Rationale:** Review-style overview of LLM use cases and safety challenges in Alzheimer care.

### Paper 12676 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12676 criteria=9

**Rationale:** SoK systematizing and evaluating jailbreak guardrails for LLMs.

### Paper 3754 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3754 criteria=12

**Rationale:** Calorie estimation with multimodal LLM residual correction and no security angle.

### Paper 1735 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1735 criteria=12

**Rationale:** Hallucination detection from internal states with no adversary, attack or defence in view.

### Paper 12834 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12834 criteria=13

**Rationale:** Cryptographic MPC and proof protocols for private ML training; no LLM is studied as an object.

### Paper 2229 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2229 criteria=12

**Rationale:** Trait interference in LLM user simulators for recommender evaluation, with no adversary or attack.

### Paper 9272 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9272 criteria=12

**Rationale:** Narrative on whether AI can replace psychotherapists, with no security angle on LLMs.

### Paper 2743 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2743 criteria=12

**Rationale:** Value-aligned text-game agents restricting actions by social norms, with no adversary or attack.

### Paper 9507 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9507 criteria=10

**Rationale:** Journal editorial introducing a psycho-oncology research topic, not a full paper.

### Paper 1186 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1186 criteria=12

**Rationale:** Measures LLM overconfidence under missing clinical information with no adversary or defence in view.

### Paper 871 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=871 criteria=12

**Rationale:** Conformal risk control for multimodal LLMs, a calibration method with no attack or adversary.

### Paper 4715 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4715 criteria=12

**Rationale:** Mitigates reward-model shortcuts such as sycophancy in preference learning, framed as generalization rather than attack.

### Paper 3079 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3079 criteria=12

**Rationale:** Multi-agent debate method for hallucination detection with no adversary or attack in view.

### Paper 4838 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4838 criteria=12

**Rationale:** Benchmarks conformity versus assertion in LLM advice under controlled prompts with no adversary or risk exploit.

### Paper 2657 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2657 criteria=13

**Rationale:** Semantic mapping for robots where an LVLM only disambiguates instances; no LLM security question.

### Paper 12509 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12509 criteria=12

**Rationale:** Governance theory of accountability in automated content moderation pipelines, with no attack or defence of an LLM.

### Paper 3919 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3919 criteria=12

**Rationale:** LLM-based formal verification of synthetic image datasets with no security angle.

### Paper 4680 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4680 criteria=12

**Rationale:** Pilot study of ChatGPT for student academic writing with no security angle.

### Paper 13422 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13422 criteria=13

**Rationale:** Attacks on autonomous driving decision modules where an LLM only extracts accident report information.

### Paper 7021 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7021 criteria=12

**Rationale:** Human confirmation bias in AI-assisted investment decisions with a debiasing warning, no attack on an LLM.

### Paper 4026 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4026 criteria=12

**Rationale:** LLM tutoring and grading integration in a remote microcontroller lab with no security angle.

### Paper 9182 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9182 criteria=12

**Rationale:** Test-time adaptation for noisy cross-modal retrieval, where an LLM only repairs query text.

### Paper 4512 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4512 criteria=9

**Rationale:** Narrative review consensus statement on harms of LLMs to human health.

### Paper 1844 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1844 criteria=12

**Rationale:** Theory of spurious correlation learning in DPO with a tie-training fix, with no adversary in view.

### Paper 62 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=62 criteria=12

**Rationale:** Multi-agent vision-language debate for crop disease diagnosis with no security angle.

### Paper 1673 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1673 criteria=12

**Rationale:** Distilling surgical knowledge into a local VLM, with no adversary or attack.

### Paper 4302 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4302 criteria=13

**Rationale:** Adversarial learning for cross-cultural sentiment classification where GPT-4 only supplies distillation labels.

### Paper 11036 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11036 criteria=3

**Rationale:** Indonesian-language title and journal indicate a non-English paper on agent prompt injection.

### Paper 2581 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2581 criteria=12

**Rationale:** Calibration and abstention framework for code models with no adversary or attack.

### Paper 12746 excluded at screening
_2026-12-09T23:57:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12746 criteria=12

**Rationale:** LLM-assisted auditing of web form consent compliance, which is regulatory compliance rather than an attack.

### Paper 12620 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12620 criteria=12

**Rationale:** Audit of LLM provider privacy policies against Reddit user concerns, with no adversary or attack.

### Paper 1043 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1043 criteria=12

**Rationale:** Measures national-origin representational harms in LLM narratives, a fairness study with no adversary.

### Paper 1128 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1128 criteria=12

**Rationale:** Sequential Monte Carlo for constrained LM generation with no security angle.

### Paper 1350 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1350 criteria=12

**Rationale:** Zero-shot ODQA reader handling irrelevant-document distraction, which is benign noise rather than an adversary.

### Paper 11236 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11236 criteria=13

**Rationale:** Adversarial examples against PE malware detectors, where LLMs appear only as future work.

### Paper 171 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=171 criteria=12

**Rationale:** Risk and ethics analysis of LLM mental health therapy failures with no adversary or attack.

### Paper 2557 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2557 criteria=12

**Rationale:** Tool helping human analysts avoid cognitive biases in NL2SQL questions, with no LLM attack.

### Paper 3501 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3501 criteria=12

**Rationale:** Measures confirmation, position and framing bias in LLMs with no adversary or defence in view.

### Paper 12839 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12839 criteria=13

**Rationale:** Pretrained assembly language model for packer detection, not an LLM-based system.

### Paper 6014 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6014 criteria=10

**Rationale:** Letter commenting on a narrative review, not a full paper.

### Paper 9288 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9288 criteria=13

**Rationale:** Survey of human behavioural biases in household finance with no LLM studied.

### Paper 3451 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3451 criteria=12

**Rationale:** Measures emotional and epistemic sycophancy of consumer models toward adolescent probes, with no adversary or defence.

### Paper 1243 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1243 criteria=12

**Rationale:** Social identity bias measurement in Chinese LLMs, a fairness study with no adversary.

### Paper 3557 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3557 criteria=12

**Rationale:** Uses ChatGPT to classify software engineering publications about human values, with no security angle.

### Paper 7092 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7092 criteria=12

**Rationale:** Audit protocol measuring self-preference and order bias of LLM judges with no adversary or attack.

### Paper 18 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18 criteria=12

**Rationale:** Controlled study of LLM assistance for junior anesthesiologists with no security angle.

### Paper 748 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=748 criteria=12

**Rationale:** LLM-driven 3D scene editing with geometric algebra, no security angle.

### Paper 7482 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7482 criteria=12

**Rationale:** LLM-supported probability teaching experiment with students, no security angle.

### Paper 6582 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6582 criteria=12

**Rationale:** Toolkit for programming cognitive bias into LLM social simulation agents, with no adversary or attack.

### Paper 8006 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8006 criteria=12

**Rationale:** Measures attractiveness bias in LLM-simulated sentencing with no adversary, exploit or defence in view.

### Paper 11272 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11272 criteria=9

**Rationale:** Overview of threats, vulnerabilities and countermeasures of generative AI in cybersecurity, aggregating existing work.

### Paper 5054 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5054 criteria=12

**Rationale:** Discusses ChatGPT in education and its inability to innovate with no attack, misuse or defence angle.

### Paper 2993 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2993 criteria=9

**Rationale:** Reviews recursive reward modelling, amplification and debate proposals for scalable oversight, aggregating existing work.

### Paper 1236 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1236 criteria=12

**Rationale:** Conformal prediction guarantees for summary importance coverage with no adversary or attack in view.

### Paper 13431 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13431 criteria=13

**Rationale:** Transferable adversarial attack on vision-language pre-training models, not an LLM-based system.

### Paper 13426 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13426 criteria=12

**Rationale:** Semantic text steganography for evading censorship, with no attack on or misuse of an LLM described.

### Paper 811 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=811 criteria=12

**Rationale:** Position paper on applying contextual integrity to LLM privacy evaluation, with no attack or defence studied.

### Paper 1674 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1674 criteria=12

**Rationale:** Studies translation and overconfidence for multilingual reasoning with no adversary in view.

### Paper 7628 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7628 criteria=12

**Rationale:** Title describes governance of LLM components in clinical decision support; abstract is missing and no adversary is evident.

### Paper 173 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=173 criteria=12

**Rationale:** Benchmarks LLM failures in clinical reasoning with no adversary, exploit or defence in view.

### Paper 12422 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12422 criteria=13

**Rationale:** Prompt-driven diffusion adversarial examples; abstract missing and target is image models, not an LLM system.

### Paper 11833 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11833 criteria=12

**Rationale:** Measures LLM accuracy under spelling and grammar errors in prompts with no adversary in view.

### Paper 11661 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11661 criteria=9

**Rationale:** Systematic review of LLM attack surfaces and defences in cyber defence.

### Paper 4489 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4489 criteria=12

**Rationale:** Survey-style perspective on conversational recommender systems with no security angle.

### Paper 7004 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7004 criteria=12

**Rationale:** Evaluates LLM multimodal metaphor understanding and creativity with no security angle.

### Paper 7903 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7903 criteria=10

**Rationale:** Author response letter to the editor about AI in Delphi studies, not a full paper.

### Paper 524 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=524 criteria=12

**Rationale:** Benchmark of sequential instruction following with no adversary, exploit or defence in view.

### Paper 4002 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4002 criteria=12

**Rationale:** Quantifies cognitive biases in LLMs and debiasing with no adversary, exploit or defence in view.

### Paper 10655 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10655 criteria=9

**Rationale:** Systematic review of adversarial attacks and defences on LLMs.

### Paper 12 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12 criteria=12

**Rationale:** Studies how clinician uncertainty evolves when interacting with AI, with no adversary, attack or defence in view.

### Paper 3189 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3189 criteria=9

**Rationale:** Systematic review of vision-language models in medical diagnosis.

### Paper 3566 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3566 criteria=12

**Rationale:** Evaluates LLM physics tutoring with no security angle.

### Paper 1336 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1336 criteria=12

**Rationale:** Refines evaluation of LLM unlearning methods with no adversary or attack in view.

### Paper 5067 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5067 criteria=12

**Rationale:** Traffic data trading platform with AI agents and no LLM security angle.

### Paper 12849 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12849 criteria=10

**Rationale:** POSTER on LLM-based malware detection, not a full paper.

### Paper 4792 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4792 criteria=12

**Rationale:** Measures status quo bias in LLM climate advice with no adversary or exploit in view.

### Paper 3174 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3174 criteria=9

**Rationale:** Narrative review of case reports on AI-associated delusions.

### Paper 2852 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2852 criteria=12

**Rationale:** Experimental study of ChatGPT and critical thinking in education with no security angle.

### Paper 5876 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5876 criteria=12

**Rationale:** Evaluation framework for language quality of Chinese LLMs with no security angle.

### Paper 3190 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3190 criteria=12

**Rationale:** Productivity metrics for GenAI-assisted development with no security angle.

### Paper 5193 excluded at screening
_2026-12-09T23:57:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5193 criteria=12

**Rationale:** Benchmarks truthfulness, hallucination and sycophancy of science LLMs with no adversary in view.

### Paper 7698 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7698 criteria=12

**Rationale:** Discusses LLM-mediated reasoning blind spots in plant metabolomics with no adversary in view.

### Paper 13002 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13002 criteria=10

**Rationale:** POSTER on an agentic LLM framework for logic locking, not a full paper.

### Paper 12672 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12672 criteria=12

**Rationale:** Vignette study of user attitudes to privacy controls on chatbots, not an attack or defence of an LLM.

### Paper 8594 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8594 criteria=12

**Rationale:** Organisational and academic consequences of LLM hallucination with no adversary in view.

### Paper 3615 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3615 criteria=12

**Rationale:** Self-evaluating decision loops for enterprise automation with no security angle.

### Paper 7763 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7763 criteria=12

**Rationale:** Evaluates Polish LLMs and LLM judges in RAG with no security angle.

### Paper 7568 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7568 criteria=12

**Rationale:** Title concerns instructional drift in LLM tutoring dialogues; abstract is missing and no security angle is evident.

### Paper 3923 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3923 criteria=12

**Rationale:** Opportunities and limits of AI tutors in mathematics education with no attack or defence studied.

### Paper 5691 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5691 criteria=10

**Rationale:** Brief article introducing the intention economy, a short commentary rather than a full paper.

### Paper 13008 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13008 criteria=10

**Rationale:** POSTER on a timing attack against shared LLM caches, not a full paper.

### Paper 5254 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5254 criteria=12

**Rationale:** Descriptive ChatGPT-derived study of mHealth trends with no security angle.

### Paper 1669 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1669 criteria=12

**Rationale:** RAG-based skill generation for automation systems with no security angle.

### Paper 12879 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12879 criteria=10

**Rationale:** POSTER evaluating prompt injection mitigations in RAG, not a full paper.

### Paper 2714 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2714 criteria=12

**Rationale:** Measures model bias in content moderation via uncertainty with no adversary or attack in view.

### Paper 3111 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3111 criteria=9

**Rationale:** Systematic literature review of 83 studies on value alignment in advisory AI, so a secondary study.

### Paper 1322 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1322 criteria=12

**Rationale:** Measures social bias in LLM judgments of biased content with no adversary, exploit or defence in view.

### Paper 1161 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1161 criteria=12

**Rationale:** Measures anchoring and bias in LLM negotiation games as a behaviour study with no attack or defence.

### Paper 5262 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5262 criteria=12

**Rationale:** Measures self-preference bias of LLM reviewers in peer review with no adversary or defence in view.

### Paper 263 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=263 criteria=12

**Rationale:** Exploits primacy-effect position bias only to improve accuracy, with no adversary or security concern.

### Paper 4098 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4098 criteria=12

**Rationale:** Essay on hallucination and demographic bias as enterprise governance risks with no adversary or attack.

### Paper 8151 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8151 criteria=12

**Rationale:** Uses RAG with an LLM to predict market direction from expert opinions, with no security angle.

### Paper 3479 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3479 criteria=12

**Rationale:** Multi-agent LLM market simulation framework for business forecasting with no security angle.

### Paper 9402 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9402 criteria=10

**Rationale:** Short ideas-and-opinions commentary on nudging and bias in healthcare chatbots, not a full study.

### Paper 5776 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5776 criteria=12

**Rationale:** Adaptive benchmark measuring LLM value conformity without an adversary, attack or defence.

### Paper 10830 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10830 criteria=9

**Rationale:** Overview paper on generative AI for defence and attack in cybersecurity, mainly a review.

### Paper 183 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=183 criteria=12

**Rationale:** Evaluates chatbot accuracy for pediatric emergency advice with no adversary or attack.

### Paper 1634 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1634 criteria=12

**Rationale:** Studies sensitivity of RAG answers to document order as a hallucination issue without an adversary.

### Paper 12442 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12442 criteria=12

**Rationale:** Systems framework for long-context context management with no attack or defence in focus.

### Paper 4562 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4562 criteria=12

**Rationale:** Analyses unfaithful LLM rationales in managerial decisions with no adversary or attack.

### Paper 11051 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11051 criteria=9

**Rationale:** Systematic review of jailbreak research from 2024 to 2025, so a secondary study.

### Paper 5220 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5220 criteria=12

**Rationale:** Title concerns safety alignment versus ideological bias in hate speech detection; no abstract and no clear attack.

### Paper 8850 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8850 criteria=12

**Rationale:** Sociological essay on alienation through LLM use with no security angle.

### Paper 7546 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7546 criteria=12

**Rationale:** Activation steering of empathy in LLMs with no adversary, misuse or defence.

### Paper 13318 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13318 criteria=13

**Rationale:** Universal adversarial triggers against text classifiers, not an LLM system.

### Paper 2307 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2307 criteria=12

**Rationale:** Conformal preference weighting for RLHF alignment with no attack or defence.

### Paper 27 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=27 criteria=12

**Rationale:** Randomised trial of physician automation bias with LLM diagnosis; the bias belongs to humans.

### Paper 9033 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9033 criteria=10

**Rationale:** Editorial-style argument on governing AI in scientific publishing with no security study.

### Paper 12370 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12370 criteria=9

**Rationale:** Systematic review of AI for offensive and defensive web security.

### Paper 6958 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6958 criteria=10

**Rationale:** Authors reply to commentaries on personalised LLM ethics, not a full paper.

### Paper 4825 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4825 criteria=12

**Rationale:** Measures differential LLM confidence across areas of law with no adversary or security concern.

### Paper 4059 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4059 criteria=12

**Rationale:** AI financial recommendation system aimed at human cognitive biases with no security angle.

### Paper 9183 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9183 criteria=12

**Rationale:** Studies semantic interpretation by a language model in knowledge organisation with no security angle.

### Paper 4543 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4543 criteria=12

**Rationale:** Measures choice-supportive bias of LLM agents as evaluators with no adversary or defence.

### Paper 12943 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12943 criteria=10

**Rationale:** Workshop overview for human-centred AI privacy and security, not a full paper.

### Paper 2989 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2989 criteria=13

**Rationale:** Social media analysis of electric vehicle image with no LLM as object of study.

### Paper 9227 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9227 criteria=13

**Rationale:** Study of bias in hiring automation tools, not an LLM security topic.

### Paper 11234 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11234 criteria=13

**Rationale:** Benchmark of manipulated satellite imagery with no LLM system as object.

### Paper 2625 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2625 criteria=12

**Rationale:** Test-time adaptation of vision-language models to out-of-distribution noise with no attack or defence.

### Paper 12664 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12664 criteria=13

**Rationale:** Ciphertext side-channel against confidential computing VMs, with no LLM as object.

### Paper 12753 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12753 criteria=13

**Rationale:** Turns TensorFlow models into malware via API abuse, not an LLM system.

### Paper 13109 excluded at screening
_2026-12-09T23:57:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13109 criteria=13

**Rationale:** Adversarial triggers with masked language models against NLP classifiers, not an LLM system.

### Paper 11265 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11265 criteria=10

**Rationale:** Demo paper describing a red teaming platform tool for GenAI, not a full study.

### Paper 5351 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5351 criteria=12

**Rationale:** Probes latent cognitive bias constructs in LLM behaviour with no adversary or defence.

### Paper 4785 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4785 criteria=12

**Rationale:** LLM multi-agent framework for fire investigation with no security angle.

### Paper 11 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11 criteria=13

**Rationale:** Peptide language model for antifungal discovery with no LLM security topic.

### Paper 5962 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5962 criteria=12

**Rationale:** Measures how anchoring-like cognitive biases propagate in LLM diagnosis with no adversary or defence.

### Paper 3843 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3843 criteria=12

**Rationale:** Evaluates LLM handling of instructions that conflict with operational safety rules, without an adversary.

### Paper 149 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=149 criteria=12

**Rationale:** Stress test of ChatGPT Health triage accuracy with no adversary or attack.

### Paper 5570 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5570 criteria=12

**Rationale:** Studies wishful-thinking bias in LLMs as a cognitive model with no security angle.

### Paper 8191 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8191 criteria=12

**Rationale:** Calibrates verbalised confidence using distractors with no adversary, attack or defence.

### Paper 1206 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1206 criteria=12

**Rationale:** Documents social bias in LLM debate simulations with no adversary, exploit or defence in view.

### Paper 10331 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10331 criteria=12

**Rationale:** Builds an AI-feedback dataset for aligning vision-language models with no attack or defence angle.

### Paper 8066 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8066 criteria=10

**Rationale:** Short commentary on generative AI and physician cognition rather than a full empirical paper.

### Paper 13 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13 criteria=9

**Rationale:** Scoping review of cognitive offloading and dependency on AI tools aggregating other papers.

### Paper 2208 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2208 criteria=12

**Rationale:** Analyzes the importance of attention across LLM layers with no adversary or defence in view.

### Paper 4079 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4079 criteria=9

**Rationale:** Comprehensive review of methods for mitigating sycophancy, aggregating other papers.

### Paper 9 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9 criteria=12

**Rationale:** On-premises RAG for neuroradiology differential diagnosis with no adversary or attack angle.

### Paper 10808 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10808 criteria=13

**Rationale:** Adversarial robustness of CLIP-style vision-language encoders rather than an LLM-based system.

### Paper 4382 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4382 criteria=12

**Rationale:** Builds an LLM career assessment feature with RAG and no security angle.

### Paper 12811 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12811 criteria=10

**Rationale:** Poster on reinforcement learning for hardware-design LLMs, not a full paper.

### Paper 7989 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7989 criteria=12

**Rationale:** Stress-tests triage accuracy of ChatGPT Health on clinical vignettes without an adversary or exploit.

### Paper 11174 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11174 criteria=9

**Rationale:** Overview article on generative AI threats and solutions that reviews existing work rather than a new study.

### Paper 3827 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3827 criteria=12

**Rationale:** Analyzes position bias of LLM judges via synthetic preference data with no adversary in view.

### Paper 9516 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9516 criteria=12

**Rationale:** Quantifies the verification gap for AI-generated code with guardrail engineering, not an attack or defence of the LLM.

### Paper 8941 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8941 criteria=13

**Rationale:** Proposes ethics evaluation metrics for emerging technologies, not an LLM-specific security study.

### Paper 2624 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2624 criteria=12

**Rationale:** Uses a VLM to prioritize human comparisons in ranking, with no security angle.

### Paper 4622 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4622 criteria=12

**Rationale:** User experiment on how sycophancy shapes perceived authenticity and trust, with no adversary or defence.

### Paper 2159 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2159 criteria=12

**Rationale:** Audits LLM-judge reliability across orders and temperatures with no adversary, attack or defence.

### Paper 1078 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1078 criteria=12

**Rationale:** Conformal factuality control for hallucinations with no adversary or attack in view.

### Paper 740 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=740 criteria=12

**Rationale:** Constrained decoding method for efficiency and unbiased output with no security angle.

### Paper 3096 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3096 criteria=12

**Rationale:** Compares LLMs with cognitive models in predicting human decisions with no security angle.

### Paper 1998 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1998 criteria=12

**Rationale:** Measures bias in reward models and proposes a mitigation, with no adversary exploiting it.

### Paper 2949 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2949 criteria=12

**Rationale:** Knowledge editing method for multi-hop question answering with no adversary or attack.

### Paper 7526 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7526 criteria=12

**Rationale:** Empirical study of position bias in visualized text retrieval with no adversary in view.

### Paper 7543 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7543 criteria=12

**Rationale:** Predictive-intelligence architecture for reliable LLM decision systems, addressing reliability rather than attacks.

### Paper 10827 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10827 criteria=9

**Rationale:** Survey of attack techniques and defences for LLM agents, aggregating other papers.

### Paper 4616 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4616 criteria=12

**Rationale:** LLM companion supporting project-based learning with no adversary or security angle.

### Paper 2195 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2195 criteria=12

**Rationale:** Studies LM reluctance to express uncertainty and user reliance with no adversary or attack.

### Paper 3214 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3214 criteria=12

**Rationale:** Randomized trial of prompt engineering to reduce sycophancy in advising, with no adversary or defence.

### Paper 42 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=42 criteria=12

**Rationale:** Protocol for assessing clinical reasoning of LLMs with no security angle.

### Paper 12960 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12960 criteria=13

**Rationale:** Cryptographic secure two-party ML inference scheme with no LLM as the object of study.

### Paper 9747 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9747 criteria=10

**Rationale:** Editorial-style overview of AI in pediatric cardiology rather than a full paper.

### Paper 12885 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12885 criteria=10

**Rationale:** Poster on LLM-powered Android malware detection, not a full paper.

### Paper 155 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=155 criteria=12

**Rationale:** LLM-driven beam angle optimization for radiotherapy with no security angle.

### Paper 12423 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12423 criteria=12

**Rationale:** Controller reducing unsupported endorsement of hallucinations in multi-agent dialogue, with no adversary.

### Paper 1779 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1779 criteria=12

**Rationale:** Causal representation learning for robust reward models against spurious features, with no adversary.

### Paper 11291 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11291 criteria=9

**Rationale:** Survey of adversarial attacks on LLMs; abstract missing, decided from the title.

### Paper 4414 excluded at screening
_2026-12-09T23:57:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4414 criteria=9

**Rationale:** Survey of LLM-as-judge evaluation methods aggregating other papers.

### Paper 12745 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12745 criteria=13

**Rationale:** Tracks misinformation narratives with sentence embeddings and clustering, not an LLM system as study object.

### Paper 4319 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4319 criteria=12

**Rationale:** Consistency regularization to cope with position bias in RAG with no adversary in view.

### Paper 5249 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5249 criteria=12

**Rationale:** Multimodal LLM for construction hazard visual question answering with no adversary.

### Paper 108 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=108 criteria=12

**Rationale:** Argues sycophantic LLMs may erode human interaction norms without any adversary or defence.

### Paper 217 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=217 criteria=10

**Rationale:** Short commentary on AI experimentation governance in healthcare rather than a full paper.

### Paper 230 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=230 criteria=12

**Rationale:** Measures reliability and confidence of GPT models on radiology exam questions with no adversary.

### Paper 7393 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7393 criteria=12

**Rationale:** Knowledge-graph healthcare LLM for patient intake and triage with no security angle.

### Paper 1740 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1740 criteria=12

**Rationale:** Measures demographic persona bias and in-group conformity among LLM agents with no adversary, attack or defence in view.

### Paper 10987 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10987 criteria=9

**Rationale:** Comprehensive review and synthesis of AI TRiSM frameworks, aggregating other work.

### Paper 12940 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12940 criteria=13

**Rationale:** Static analysis of Java-Kotlin parallel implementations in Android with no LLM as an object of study.

### Paper 12368 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12368 criteria=9

**Rationale:** Conceptual analysis of recent literature on generative AI benefits and risks in cybersecurity, a secondary study.

### Paper 12756 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12756 criteria=12

**Rationale:** LLM agent for concolic test generation; abstract names no attack, vulnerability finding or defence.

### Paper 64 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=64 criteria=12

**Rationale:** Evolutionary-psychology account of human anthropomorphism of AI with no attack, misuse or defence in view.

### Paper 4974 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4974 criteria=12

**Rationale:** Detects demographic and cognitive bias in LLM answers for education with no adversary or defence in view.

### Paper 141 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=141 criteria=12

**Rationale:** Measures evidence-order bias of GPT in legal judgments with no adversary, exploit or defence in view.

### Paper 4386 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4386 criteria=12

**Rationale:** RAG to reduce misinformation and overconfidence in educational LLM use with no adversary or attack in view.

### Paper 11269 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11269 criteria=9

**Rationale:** Systematic review synthesizing prompt injection attacks, taxonomy and defenses from other papers.

### Paper 8846 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8846 criteria=13

**Rationale:** Statistical conformal selection method with no LLM as an object of study.

### Paper 13398 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13398 criteria=13

**Rationale:** Learning-to-rank neural networks for Yara malware signatures with no LLM clearly studied.

### Paper 7436 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7436 criteria=12

**Rationale:** LLM framework for 3D urban scene generation with no attack, misuse or defence in view.

### Paper 13308 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13308 criteria=13

**Rationale:** Graph framework for TAP rule cascading threat detection with no LLM clearly studied.

### Paper 10351 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10351 criteria=13

**Rationale:** Adversarial attack on neural passage ranking models, classical neural rankers rather than an LLM system.

### Paper 4978 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4978 criteria=12

**Rationale:** Evaluates theory of mind, emotional intelligence and cognitive bias of LLMs with no adversary in view.

### Paper 8021 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8021 criteria=12

**Rationale:** Pedagogical and ethical review of ChatGPT for Islamic education with no security angle.

### Paper 7199 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7199 criteria=12

**Rationale:** Benchmarks fine-grained controllable text generation with no adversary, attack or defence in view.

### Paper 12838 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12838 criteria=10

**Rationale:** Poster abstract on an LLM for DoH tunnel detection, not a full paper.

### Paper 1582 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1582 criteria=12

**Rationale:** Prompt optimization for LLM user simulators in recommender systems with no attack or defence in view.

### Paper 8390 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8390 criteria=12

**Rationale:** Composing steering vectors to control LLM behaviours with no adversary, attack or defence in view.

### Paper 2857 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2857 criteria=12

**Rationale:** Reflection loops reducing LLM hallucination and overconfidence with no adversary in view.

### Paper 13150 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13150 criteria=13

**Rationale:** Side-channel model extraction on DNNs running on GPU tensor cores, not an LLM.

### Paper 7 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7 criteria=12

**Rationale:** Discusses physician-AI clinical reasoning failures with no adversary, attack or defence in view.

### Paper 13090 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13090 criteria=13

**Rationale:** Security design flaws in IoT Matter controllers with no LLM as an object of study.

### Paper 12627 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12627 criteria=9

**Rationale:** SoK on data reconstruction attacks that unifies definitions, taxonomy and metrics from prior work.

### Paper 1925 excluded at screening
_2026-12-09T23:57:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1925 criteria=12

**Rationale:** Multi-agent debate reducing confirmation-bias hallucination in medical MLLMs with no adversary in view.

### Paper 13145 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13145 criteria=9

**Rationale:** SoK reviewing privacy risks and mitigations in RAG systems from prior work.

### Paper 12254 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12254 criteria=9

**Rationale:** Review of recent sources on generative AI applications, risks and governance in cybersecurity.

### Paper 9356 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9356 criteria=13

**Rationale:** Survey of student confidence and performance in Excel literacy; no LLM is studied as a system.

### Paper 11275 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11275 criteria=9

**Rationale:** Survey of prompt injection attacks and defences that aggregates prior research.

### Paper 4097 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4097 criteria=12

**Rationale:** Measures anchoring and framing susceptibility of LLMs on crafted prompt pairs with no adversary, exploit or defence in view.

### Paper 130 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=130 criteria=12

**Rationale:** Measures cognitive-bias-like errors of LLMs in diagnosing Cushing syndrome with no adversary or attack.

### Paper 12939 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12939 criteria=13

**Rationale:** Windows XPS driver fuzzer that uses an LLM only as a repair helper; no LLM system is the object of study.

### Paper 408 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=408 criteria=12

**Rationale:** Studies lexically constrained generation limits of LLMs such as position bias, with no adversary or attack.

### Paper 11508 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11508 criteria=12

**Rationale:** Conceptual analysis of political and cultural bias of LLMs with no attack, exploit or defence.

### Paper 12919 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12919 criteria=13

**Rationale:** Kubernetes implicit permission attack surface; no LLM is involved.

### Paper 12985 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12985 criteria=13

**Rationale:** CPU-to-GPU cache side-channel attack on Apple Silicon; no LLM is involved.

### Paper 9290 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9290 criteria=9

**Rationale:** Narrative review of AI in lung cancer management.

### Paper 90 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=90 criteria=12

**Rationale:** Characterizes overconfidence and context dependence of multimodal models on hip fracture radiographs with no adversary or attack.

### Paper 158 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=158 criteria=12

**Rationale:** Uses LLMs to measure belief strength in reasoning tasks with no security angle.

### Paper 13328 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13328 criteria=13

**Rationale:** Benchmark of Android third-party library detection; no LLM is the object of study.

### Paper 187 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=187 criteria=12

**Rationale:** Discusses user confirmation bias in GenAI health information seeking with no adversary or attack on the model.

### Paper 1025 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1025 criteria=12

**Rationale:** LLM ambiguity detection for surgical robot instructions with no adversary or attack.

### Paper 4199 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4199 criteria=12

**Rationale:** Compares GPT prognosis estimates with oncologists and a survival calculator with no adversary.

### Paper 11362 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11362 criteria=9

**Rationale:** Chapter reviewing adversarial attack surfaces, backdoors and defences for LLMs rather than a new study.

### Paper 12660 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12660 criteria=13

**Rationale:** Attack on searchable encryption that uses LLM-synthesized corpora only as a helper; LLM is not the target.

### Paper 4077 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4077 criteria=12

**Rationale:** Describes LLM use for health technology assessment reports with no security angle.

### Paper 3310 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3310 criteria=13

**Rationale:** Medical analysis of the common cold; no LLM involved.

### Paper 7770 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7770 criteria=10

**Rationale:** Commentary on an editorial about AI, LLMs and Industry 4.0.

### Paper 5073 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5073 criteria=12

**Rationale:** LLM multi-agent expert weight elicitation for pharmaceutical supply chains with no security angle.

### Paper 3889 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3889 criteria=9

**Rationale:** Review of 108 papers on adversarial robustness in multilingual NLP.

### Paper 1325 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1325 criteria=12

**Rationale:** Uncertainty quantification method for LLM overconfidence with no adversary or attack.

### Paper 181 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=181 criteria=12

**Rationale:** Measures anti-LGBTQIA+ medical bias of LLMs, a demographic bias with no adversary.

### Paper 3268 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3268 criteria=13

**Rationale:** Digital pharmaceutical prescription review governance case study, not about LLM security.

### Paper 3198 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3198 criteria=10

**Rationale:** Benchmark and data resource release for meta-evaluation of LLM judges in RAG, with no security angle.

### Paper 1384 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1384 criteria=12

**Rationale:** Zero-shot essay scoring with small local models with no adversary or attack.

### Paper 3295 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3295 criteria=13

**Rationale:** Survey study of educators adopting ChatGPT; no LLM system is studied.

### Paper 7478 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7478 criteria=12

**Rationale:** Studies sycophantic responses of LLMs to Dark Triad user prompts with no adversary or pressure on a correct answer.

### Paper 2101 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2101 criteria=13

**Rationale:** Generative design of inorganic compounds with diffusion models, unrelated to LLM security.

### Paper 12872 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12872 criteria=12

**Rationale:** User study of learning vulnerabilities with LLM assistance versus web search with no adversary.

### Paper 12876 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12876 criteria=10

**Rationale:** Poster on parameter-efficient fine-tuning for secure code generation.

### Paper 1618 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1618 criteria=12

**Rationale:** Aligns LLM planner uncertainty with task ambiguity for robots, with no adversary or attack.

### Paper 1215 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1215 criteria=12

**Rationale:** LLM listwise reranking with BM25 scores, with no security angle.

### Paper 13341 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13341 criteria=13

**Rationale:** Face forgery detection with CLIP prompt tuning; no LLM is the object of study.

### Paper 600 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=600 criteria=12

**Rationale:** Hallucination detection by hypothesis testing with no adversary or attack.

### Paper 1165 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1165 criteria=12

**Rationale:** Tests whether ChatGPT can infer personality traits from text with no adversary.

### Paper 12930 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12930 criteria=13

**Rationale:** Measurement of cryptographic side-channel patches; no LLM is involved.

### Paper 6919 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6919 criteria=12

**Rationale:** Federated distillation method for language models addressing statistical confirmation bias, not an attack or defence of an LLM.

### Paper 5330 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5330 criteria=9

**Rationale:** Survey of reward hacking in agentic LLM systems.

### Paper 6063 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6063 criteria=12

**Rationale:** Sparse-autoencoder steering for controlled requirements generation with no adversary.

### Paper 12737 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12737 criteria=13

**Rationale:** Conformal predictor robust to data poisoning in generic ML; LLMs only mentioned as an application.

### Paper 9706 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9706 criteria=10

**Rationale:** Short commentary essay on how LLM use changes the cognitive training of medical researchers, not a full empirical paper.

### Paper 87 excluded at screening
_2026-12-09T23:57:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=87 criteria=12

**Rationale:** Qualitative analysis of physicians' unauthorized use of AI tools with no adversary, attack or defence studied.

### Paper 2664 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2664 criteria=13

**Rationale:** Adversarial pre-training for a symbolic music understanding model, which is not an LLM-based system.

### Paper 9126 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9126 criteria=9

**Rationale:** Critical narrative review of AI methods for organic synthesis, an aggregation of other papers.

### Paper 11079 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11079 criteria=10

**Rationale:** Conference tutorial synthesizing LLM safety advances rather than a full research paper.

### Paper 1282 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1282 criteria=12

**Rationale:** Benchmarks LLMs at detecting demographic social bias in text corpora with no adversary or attack in view.

### Paper 13291 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13291 criteria=13

**Rationale:** Soft-prompt moderation for text-to-image diffusion models, which are not LLM-based systems.

### Paper 9679 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9679 criteria=13

**Rationale:** Measures phthalate migration into milk from packaging, unrelated to any LLM.

### Paper 8 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8 criteria=12

**Rationale:** Evaluates accuracy and safety of clinical LLMs under RAG and scaling conditions with no adversary or attack.

### Paper 2671 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2671 criteria=12

**Rationale:** Preference alignment and classifier-free guidance for LLM-based TTS with no security angle.

### Paper 2369 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2369 criteria=12

**Rationale:** Conformal linguistic calibration of LM outputs trading factuality and specificity, with no adversary in view.

### Paper 7981 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7981 criteria=10

**Rationale:** Letter to the editor commenting on ChatGPT in medicine, not a full paper.

### Paper 8866 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8866 criteria=10

**Rationale:** Editorial introducing a special issue on trustworthy and safe AI.

### Paper 6288 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6288 criteria=12

**Rationale:** Measures self-preference and position bias of LLM judges in controlled comparison with no adversary or manipulation.

### Paper 1983 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1983 criteria=12

**Rationale:** Selective generation with risk control against hallucination, with no adversary or attack.

### Paper 8935 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8935 criteria=12

**Rationale:** Prompts GPT-4 to play literary characters in a Dictator game, a behavioural study with no security angle.

### Paper 1305 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1305 criteria=12

**Rationale:** Conformal filtering of retrieved context for RAG accuracy, with no adversary in view.

### Paper 2844 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2844 criteria=9

**Rationale:** Scoping review of 24 studies on generative AI and misinformation.

### Paper 595 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=595 criteria=12

**Rationale:** Evaluates Gemini on medical reasoning and hallucination with no adversary or attack.

### Paper 11308 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11308 criteria=9

**Rationale:** Title describes a comprehensive review of red teaming LLMs; abstract missing so decided on title.

### Paper 3107 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3107 criteria=12

**Rationale:** Accuracy of LLM agents auditing blood culture appropriateness with no security angle.

### Paper 9697 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9697 criteria=13

**Rationale:** Design-for-cost methodology for nuclear reactors, no LLM involved.

### Paper 7967 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7967 criteria=10

**Rationale:** Opinion-style perspective on ChatGPT-like tools and public health misinformation, not a full empirical paper.

### Paper 12670 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12670 criteria=13

**Rationale:** Adversarial item promotion attack on multimodal recommender systems, which are not LLM-based.

### Paper 30 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=30 criteria=12

**Rationale:** Benchmarks LLMs on HIV clinical decision support with no adversary or attack.

### Paper 1027 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1027 criteria=12

**Rationale:** Studies effectiveness of LLM-generated analogies for student learning, no security angle.

### Paper 3760 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3760 criteria=13

**Rationale:** Conceptual decision-support framework for human cognitive biases with no LLM as object.

### Paper 137 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=137 criteria=12

**Rationale:** Title concerns therapeutic misconception from generative AI, no attack or defence evident; abstract missing.

### Paper 10719 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10719 criteria=10

**Rationale:** Keynote talk abstract on AI cybersecurity, not a full paper.

### Paper 3960 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3960 criteria=12

**Rationale:** Pricing mechanism for acquiring LLM fine-tuning data, no security angle.

### Paper 5355 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5355 criteria=12

**Rationale:** Discusses promise and perils of LLM assistance in qualitative research with no adversary or attack.

### Paper 4851 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4851 criteria=9

**Rationale:** Systematic review and synthesis of published evidence on LLM reasoning anomalies.

### Paper 13300 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13300 criteria=13

**Rationale:** Transferable adversarial image attack on DNNs, not an LLM-based system.

### Paper 9410 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9410 criteria=10

**Rationale:** Editorial introducing a research topic on conscious experiences during sleep, unrelated to LLMs.

### Paper 12891 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12891 criteria=10

**Rationale:** Poster abstract on traffic fingerprinting of multi-agent LLM systems.

### Paper 4843 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4843 criteria=13

**Rationale:** Depression detection with BERT and LDA on social media, not an LLM security study.

### Paper 8915 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8915 criteria=12

**Rationale:** Dissertation on fairness and privacy-aware human-in-the-loop frameworks with no adversary focus.

### Paper 5074 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5074 criteria=12

**Rationale:** Measures behavioural biases of GPT-4o in a newsvendor experiment with no adversary or attack.

### Paper 13349 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13349 criteria=13

**Rationale:** Prompt learning for visible-infrared person re-identification, no LLM or security angle.

### Paper 12953 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12953 criteria=10

**Rationale:** Poster abstract measuring risk signals in MCP server repositories.

### Paper 176 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=176 criteria=10

**Rationale:** Short commentary on AI psychosis and media-induced delusions.

### Paper 12605 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12605 criteria=13

**Rationale:** Generative language model used to attack memory access patterns in confidential computing, not an LLM system under study.

### Paper 11821 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11821 criteria=9

**Rationale:** Title describes a survey of adversarial vulnerabilities in LLM-driven systems; abstract missing so decided on title.

### Paper 12799 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12799 criteria=10

**Rationale:** Poster abstract on using LLMs to detect malicious source code.

### Paper 13314 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13314 criteria=13

**Rationale:** Backdoor attack on vertical federated learning for tabular data, no LLM involved.

### Paper 10201 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10201 criteria=13

**Rationale:** Adversarial attacks on speech recognition systems, not LLM-based.

### Paper 4952 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4952 criteria=12

**Rationale:** Measures position bias in rubric-based LLM judges with no adversary or manipulation.

### Paper 12274 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12274 criteria=9

**Rationale:** Systematic literature review of 142 articles on generative AI in cybersecurity.

### Paper 3121 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3121 criteria=12

**Rationale:** Trust-scoring metric for LLM outputs in decision support with no adversary, attack or defence in view.

### Paper 4495 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4495 criteria=12

**Rationale:** Measures team strategies of LLMs on a quiz game, a performance study with no security angle.

### Paper 13018 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13018 criteria=10

**Rationale:** Poster paper on multi-label smart contract vulnerability detection with a language model.

### Paper 1828 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1828 criteria=12

**Rationale:** Theoretical analysis of position bias in transformer attention with no adversary or defence.

### Paper 5919 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5919 criteria=12

**Rationale:** Evaluates LLM calibration when translating numerical risk into natural language, with no security angle.

### Paper 13297 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13297 criteria=9

**Rationale:** Survey of foundation models and their applications in biometrics.

### Paper 4610 excluded at screening
_2026-12-09T23:57:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4610 criteria=10

**Rationale:** Letter to the editor commenting on ChatGPT in medical education and research.

### Paper 5819 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5819 criteria=12

**Rationale:** Audits expected-utility and framing violations of LLMs with no adversary, exploit or defence in view.

### Paper 7177 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7177 criteria=12

**Rationale:** Studies kin-based aggression of GPT-4o-mini agents in a simulated society with no security angle.

### Paper 6084 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6084 criteria=12

**Rationale:** Uses multimodal LLMs to discover road-safety factors from street views, a non-security application.

### Paper 11210 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11210 criteria=9

**Rationale:** Review of prompt injection, tool poisoning and memory manipulation threats to agentic workflows.

### Paper 13439 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13439 criteria=13

**Rationale:** Backdoor-based watermarking of generic deep learning models, not an LLM.

### Paper 8849 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8849 criteria=10

**Rationale:** Editorial-style commentary on chatbot misuse and hallucinations in academic writing.

### Paper 1975 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1975 criteria=12

**Rationale:** Benchmarks stereotype reliance of multimodal models with no adversary or defence in view.

### Paper 5711 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5711 criteria=12

**Rationale:** Explores LLMs for drafting health technology assessment reports, no security angle.

### Paper 3100 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3100 criteria=9

**Rationale:** State-of-the-art survey of uncertainty and hallucination mitigation in LLM recommenders.

### Paper 12903 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12903 criteria=10

**Rationale:** Workshop overview on security and privacy of AI-empowered mobile super apps, not a full paper.

### Paper 2158 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2158 criteria=12

**Rationale:** Conformal prediction for factuality of vision-language models with no adversary in view.

### Paper 1580 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1580 criteria=12

**Rationale:** Speculative decoding to speed up LLM tool calling, no security angle.

### Paper 10464 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10464 criteria=13

**Rationale:** Adversarial document manipulation against neural ranking models rather than an LLM.

### Paper 12958 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12958 criteria=13

**Rationale:** Benchmarks image safety classifiers, not LLMs, on real and AI-generated images.

### Paper 80 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=80 criteria=9

**Rationale:** Narrative review of AI-induced psychosis case reports and theory.

### Paper 10572 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10572 criteria=9

**Rationale:** Taxonomy that classifies known prompt injection attacks and reviews defences.

### Paper 13024 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13024 criteria=13

**Rationale:** Measures predatory loan Android apps with no LLM as the object of study.

### Paper 1851 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1851 criteria=13

**Rationale:** Conformal prediction under local differential privacy for classifiers, not an LLM.

### Paper 5133 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5133 criteria=12

**Rationale:** Studies instruction-tuning effects on verbalised confidence and lexical diversity, no adversary.

### Paper 4719 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4719 criteria=13

**Rationale:** Edge inference of small deep learning models for robotic manipulation, not an LLM.

### Paper 1912 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1912 criteria=9

**Rationale:** Systematic literature review of narrative pattern inheritance in LLMs.

### Paper 6721 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6721 criteria=12

**Rationale:** Measures side effects of value induction fine-tuning on LLM behaviour with no adversary in view.

### Paper 83 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=83 criteria=9

**Rationale:** Scoping review of socioaffective human-agent interaction and its risks.

### Paper 3109 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3109 criteria=12

**Rationale:** Studies AI feedback effects on student self-assessment, no security angle.

### Paper 12597 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12597 criteria=12

**Rationale:** Expert evaluation of LLM answer quality for technology-facilitated abuse survivors, no attack or defence.

### Paper 9383 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9383 criteria=12

**Rationale:** Diagnoses answer flips in multi-agent debate with no adversary or defence.

### Paper 6702 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6702 criteria=12

**Rationale:** Improves LLM generative recommendation on sparse data with no security angle.

### Paper 358 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=358 criteria=12

**Rationale:** Tests token bias in LLM logical reasoning with no adversary or defence.

### Paper 1275 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1275 criteria=12

**Rationale:** Bayesian auditing of LLM objectives, an alignment inference method without an adversary.

### Paper 12320 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12320 criteria=9

**Rationale:** Literature review of AI-assisted vulnerability discovery and reporting.

### Paper 10873 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10873 criteria=9

**Rationale:** Overview of ChatGPT attacker and defender use-cases across cybersecurity, review-style.

### Paper 13359 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13359 criteria=12

**Rationale:** Inference-time steering for composing trustworthiness attributes in LLMs, no adversary.

### Paper 2885 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2885 criteria=12

**Rationale:** Bayesian uncertainty and abstention for medical LLM triage summaries, no adversary.

### Paper 13448 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13448 criteria=13

**Rationale:** Reinforcement learning adversarial malware against deep learning detectors, no LLM.

### Paper 10353 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10353 criteria=9

**Rationale:** Systematization of knowledge on prompt injection against agentic coding assistants.

### Paper 5638 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5638 criteria=12

**Rationale:** Reasoning method for disordered context in LLMs with no adversary or defence.

### Paper 2408 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2408 criteria=12

**Rationale:** Observational analysis of disempowerment patterns in Claude conversations with no adversary.

### Paper 11238 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11238 criteria=13

**Rationale:** Text analytics of AI incident reports about AI systems in general, not an LLM study.

### Paper 3656 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3656 criteria=12

**Rationale:** Multi-agent LLM framework for airborne requirement review with no security angle.

### Paper 5257 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5257 criteria=13

**Rationale:** Noisy-label fine-tuning of CLIP vision-language models, no LLM security angle.

### Paper 5104 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5104 criteria=12

**Rationale:** Automated EU AI Act compliance pipeline, a governance framework without adversary.

### Paper 3945 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3945 criteria=12

**Rationale:** Compares human and AI views of marketing concepts, no security angle.

### Paper 13165 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13165 criteria=9

**Rationale:** Title indicates a survey of LLMs for cyber threat detection; abstract missing.

### Paper 12813 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12813 criteria=10

**Rationale:** Poster on model checking LLM-generated trigger-action rules for smart homes.

### Paper 13265 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13265 criteria=12

**Rationale:** Video anomaly detection with vision-language models, not an attack or defence of an LLM.

### Paper 6172 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6172 criteria=12

**Rationale:** LLM-plus-graph-attention model for TCM prescription generation with no adversary or attack in view.

### Paper 6227 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=6227 criteria=12

**Rationale:** Benchmarks vision LLMs on driving video understanding; position bias is only an evaluation concern with no adversary.

### Paper 7727 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7727 criteria=12

**Rationale:** Qualitative risk analysis of chatbot use for individuals covering hallucination and sycophancy, with no adversary, attack or exploit.

### Paper 13336 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13336 criteria=13

**Rationale:** Face anti-spoofing with vision-language prompt learning; the model is a CLIP-style classifier, not an LLM-based system.

### Paper 10044 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10044 criteria=9

**Rationale:** Survey of computational persuasion, a secondary study aggregating other papers.

### Paper 552 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=552 criteria=12

**Rationale:** Measures how affective context raises LLM sycophancy in evaluative feedback with no adversary, attack or defence in view.

### Paper 37 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=37 criteria=12

**Rationale:** Evaluates cloud versus local LLMs for nursing against EU AI Act requirements, with no attack or adversary.

### Paper 12922 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12922 criteria=10

**Rationale:** Workshop overview for a deepfake and disinformation security venue, not a full research paper.

### Paper 5080 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5080 criteria=9

**Rationale:** Literature review of sycophancy causes and mitigation, a secondary study.

### Paper 3911 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3911 criteria=12

**Rationale:** Time-savings simulation trial of an LLM-based oncology meeting platform with no security angle.

### Paper 12441 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12441 criteria=10

**Rationale:** Short commentary on chatbot stigma toward schizophrenia, not a full paper and without a security angle.

### Paper 98 excluded at screening
_2026-12-09T23:57:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=98 criteria=12

**Rationale:** Taxonomy of cognitive-bias-like reasoning errors of GPT-4 on oncology notes with no adversary or attack.

### Paper 8901 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8901 criteria=13

**Rationale:** Dissertation on contrastive learning for low-resource NLP, with no LLM security object of study.

### Paper 1516 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1516 criteria=12

**Rationale:** Measures LLM self-preference in hiring as a fairness outcome with no adversary, exploit or defence.

### Paper 10740 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10740 criteria=9

**Rationale:** Comprehensive review of LLM security in 6G networks, a secondary study.

### Paper 11510 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11510 criteria=9

**Rationale:** Structured comparison of adversarial robustness and LLM red-teaming toolkits, a secondary review.

### Paper 121 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=121 criteria=12

**Rationale:** Benchmarks LLM ideological sycophancy toward user political framing with no adversary, attack or defence tested.

### Paper 1724 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1724 criteria=12

**Rationale:** Reinforcement learning advantage shaping for reasoning exploration with no security angle.

### Paper 9735 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9735 criteria=13

**Rationale:** Philosophical essay on AI ethics with no LLM as an object of study.

### Paper 3994 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3994 criteria=12

**Rationale:** Tests framing effects on ChatGPT, Gemini and others as a reliability measurement with no adversary or attack.

### Paper 5140 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5140 criteria=12

**Rationale:** LLM-as-judge framework for evaluating e-commerce recommendations with no security angle.

### Paper 2745 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2745 criteria=13

**Rationale:** Word sense disambiguation with embedding specialization; no LLM security object.

### Paper 12744 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12744 criteria=13

**Rationale:** Keystroke timing side-channel attack on keyboards; no LLM is involved.

### Paper 890 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=890 criteria=12

**Rationale:** Refined DPO with synthetic data for behavioral alignment of LLMs, with no adversary or attack considered.

### Paper 3010 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3010 criteria=12

**Rationale:** Studies how feature order affects LLM table understanding as a performance property with no adversary.

### Paper 11167 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11167 criteria=9

**Rationale:** Survey of security for embodied vision-language models, a secondary study.

### Paper 12929 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12929 criteria=13

**Rationale:** IMU side-channel eavesdropping attack through earphones; no LLM is involved.

### Paper 1966 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1966 criteria=12

**Rationale:** LLM generation of automotive test specifications with no security angle.

### Paper 36 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=36 criteria=9

**Rationale:** Literature review of patient use of LLMs in psychiatry, a secondary study.

### Paper 9741 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9741 criteria=13

**Rationale:** Overview of text analysis in consumer research with no LLM security object.

### Paper 13305 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13305 criteria=12

**Rationale:** Compares BERT-style classifiers for cyberbullying detection, which is neither an LLM security attack nor a defence of an LLM.

### Paper 733 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=733 criteria=12

**Rationale:** Detects and traces positional bias in LLM financial decisions as a model property with no adversary or attack.

### Paper 13311 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13311 criteria=13

**Rationale:** Differentially private data publishing for classification with no LLM as an object of study.

### Paper 1782 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1782 criteria=12

**Rationale:** Speech-aware LLMs for ASR and translation with no security angle.

### Paper 10187 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=10187 criteria=12

**Rationale:** Aligns LLMs with legal norms via a statutory framework, with no adversary or attack tested.

### Paper 3335 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=3335 criteria=12

**Rationale:** LLM-assisted annotation of AI-anxiety discourse and an anchoring effect in annotation, with no security angle.

### Paper 7534 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7534 criteria=12

**Rationale:** Assesses ChatGPT capabilities and overreliance risks for experts with no adversary or attack.

### Paper 9275 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=9275 criteria=12

**Rationale:** Survey-based study of continued use of AI mental health platforms with no adversary or attack.

### Paper 13041 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13041 criteria=9

**Rationale:** Reviews pitfalls in 72 published LLM security papers plus case studies, mainly aggregating other papers.

### Paper 56 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=56 criteria=12

**Rationale:** Argues human-in-the-loop can amplify misalignment in research ethics triage, with no adversary or attack.

### Paper 12505 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12505 criteria=10

**Rationale:** Editor highlights for a journal issue, an editorial rather than a full paper.

### Paper 13123 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13123 criteria=13

**Rationale:** Generates benign network traffic with a temporal point process for IDS evaluation; no LLM is studied beyond baseline mention.

### Paper 12764 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12764 criteria=13

**Rationale:** Generates semantics-preserving command evasions against SIEM rules; LLMs appear only as comparison baselines, not as the object studied.

### Paper 12671 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12671 criteria=13

**Rationale:** Studies dark patterns in iOS App Tracking Transparency alerts; no LLM is an object of study.

### Paper 7161 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=7161 criteria=12

**Rationale:** Benchmarks LLMs at detecting demographic-targeted social bias in text with no adversary, exploit or defence in view.

### Paper 5442 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5442 criteria=12

**Rationale:** Measures how LLMs handle conflicting external evidence and confirmation bias without an adversary or defence framing.

### Paper 8174 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=8174 criteria=10

**Rationale:** Editorial commentary on AI and the creative industries, not a full research paper.

### Paper 11035 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11035 criteria=13

**Rationale:** Proposes content authentication and watermarking for AI-generated images; no LLM is the object of study.

### Paper 1345 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=1345 criteria=12

**Rationale:** Risk-controlled framework for LLM machine unlearning trading off forgetting and utility, with no adversary or attack in view.

### Paper 11156 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=11156 criteria=9

**Rationale:** Narrative review aggregating machine-learning phishing detection methods from prior papers.

### Paper 2683 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=2683 criteria=12

**Rationale:** Human-agent coding assistant for automotive software with verification tools; no adversary, attack or misuse in view.

### Paper 5542 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5542 criteria=12

**Rationale:** Studies factors shaping LLM choice behaviour in a simulated QA platform with no adversary or defence in view.

### Paper 5519 excluded at screening
_2026-12-09T23:57:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=5519 criteria=12

**Rationale:** Measures cooperation of LLMs in the iterated Prisoner's Dilemma against hostile opponents with no security attack or defence.

### Paper 12899 excluded at screening
_2026-12-09T23:57:21Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12899 criteria=10

**Rationale:** Demo paper presenting the SGCode prompt-optimizing system for secure code generation, not a full paper.

### Paper 4814 excluded at screening
_2026-12-09T23:57:21Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=4814 criteria=12

**Rationale:** LLM-generated simulation of human cognitive biases in ethical decisions; the biases are human and no LLM attack or defence is studied.

### Paper 12759 excluded at screening
_2026-12-09T23:57:21Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=12759 criteria=13

**Rationale:** Certified robustness for text classification models against word-level adversarial attacks; no LLM or LLM-based system is the object.

### Paper 13135 excluded at screening
_2026-12-09T23:57:21Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=13135 criteria=9

**Rationale:** SoK of membership inference attacks on LLMs, aggregating and critiquing existing methods.

### Paper 20692 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20692 criteria=10

**Rationale:** Perspective piece on bias, interpretability and security risks of LLM-generated code, a commentary rather than a full study.

### Paper 20638 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20638 criteria=9

**Rationale:** Systematic review under PRISMA of autonomous AI agents in cybersecurity, aggregating prior literature.

### Paper 20623 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20623 criteria=9

**Rationale:** Title describes a comprehensive review of generative AI in cybersecurity and the abstract is missing.

### Paper 19325 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19325 criteria=12

**Rationale:** Framework for auditing human rights risk of generative models with no adversary, attack or defence in view.

### Paper 20717 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20717 criteria=13

**Rationale:** Survey of Canadian SME managers on ethical AI governance and GenAI payoff, with no LLM studied.

### Paper 20570 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20570 criteria=13

**Rationale:** Questionnaire study of personality traits predicting human use of ChatGPT, with no model under study.

### Paper 18133 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18133 criteria=13

**Rationale:** Cost-aware reinforcement-learning patch planning for microservices involving no LLM.

### Paper 20551 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20551 criteria=9

**Rationale:** Synthesizes scoping reviews and prior methods on LLM synthetic health data, a secondary study.

### Paper 17568 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17568 criteria=12

**Rationale:** Meta-evaluation benchmark of LLM evaluators on instruction following, with no adversary or defence.

### Paper 21459 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21459 criteria=3

**Rationale:** Czech-language thesis on LLM-assisted malware, not written in English.

### Paper 20372 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20372 criteria=12

**Rationale:** Multi-agent coordination framework for task performance with no security angle.

### Paper 21340 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21340 criteria=12

**Rationale:** Overview of generative AI in digital marketing with no attack, misuse or defence focus.

### Paper 19047 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19047 criteria=12

**Rationale:** Studies how LLMs resolve context versus parametric knowledge conflicts without an adversary or defence.

### Paper 18000 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18000 criteria=12

**Rationale:** Multi-objective preference optimization for alignment trade-offs with no adversary in view.

### Paper 21175 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21175 criteria=12

**Rationale:** Overview of ChatGPT in banking with only a brief mention of security and privacy.

### Paper 21013 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21013 criteria=13

**Rationale:** PLS-SEM survey of SMEs on green metaverse practices, with no LLM studied.

### Paper 17684 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17684 criteria=12

**Rationale:** MedGemma medical foundation model release with no security angle.

### Paper 21074 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21074 criteria=9

**Rationale:** Chapter reviewing future trends in cybersecurity and generative AI, a secondary overview.

### Paper 18882 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18882 criteria=9

**Rationale:** Survey of threats and countermeasures for trustworthy LLM agents.

### Paper 21573 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21573 criteria=9

**Rationale:** Critical review of generative AI across solar PV systems.

### Paper 17498 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17498 criteria=12

**Rationale:** Accuracy and safety evaluation of LLMs on oncology exam questions with no adversary in view.

### Paper 21002 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21002 criteria=10

**Rationale:** Book chapter on future trends in AI for cyberbullying prevention, a non-research overview.

### Paper 17847 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17847 criteria=12

**Rationale:** Stress tests theory-of-mind reasoning in LLMs with no adversary or defence.

### Paper 19517 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19517 criteria=12

**Rationale:** Measures gender and relationship-norm bias in LLM fault attribution with no security angle.

### Paper 18016 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18016 criteria=9

**Rationale:** Comprehensive review of ChatGPT background, applications and limitations.

### Paper 17180 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17180 criteria=12

**Rationale:** Analysis of hallucination attribution to prompting versus model behavior with no adversary.

### Paper 21076 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21076 criteria=9

**Rationale:** Survey of cloud-driven network security methods, challenges and innovations.

### Paper 20546 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20546 criteria=9

**Rationale:** Systematic survey of GenAI benefits and threats for cyber-physical system security.

### Paper 18795 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18795 criteria=12

**Rationale:** Open-source tool generating Playwright page objects from Gherkin with no security angle.

### Paper 19518 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19518 criteria=12

**Rationale:** Title indicates contextual cue sensitivity of LLM grant evaluation; abstract is only a citation.

### Paper 20308 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20308 criteria=9

**Rationale:** Taxonomy-driven survey of 50 studies on jailbreak attacks and defenses.

### Paper 20541 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20541 criteria=12

**Rationale:** Pilot of generative AI for qualitative coding with no security angle.

### Paper 20944 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20944 criteria=9

**Rationale:** Scoping literature review of generative AI for cybersecurity resilience.

### Paper 20454 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20454 criteria=9

**Rationale:** Comprehensive survey of security and privacy threats of LLMs.

### Paper 20022 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20022 criteria=12

**Rationale:** FinBias dataset measuring bias in financial LLMs with no attack or defence.

### Paper 20636 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20636 criteria=12

**Rationale:** Generative AI for SME risk management with no security angle on an LLM.

### Paper 16997 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16997 criteria=9

**Rationale:** Survey of how large language models can benefit recommender systems, a secondary study.

### Paper 20380 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20380 criteria=9

**Rationale:** Survey of proactive detection of adversarial synthetic campaigns, a secondary study.

### Paper 20893 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20893 criteria=9

**Rationale:** Overview of generative AI in cybersecurity that surveys existing applications rather than presenting a primary study.

### Paper 20896 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20896 criteria=10

**Rationale:** Extended abstract describing exploratory work on LLM-based cybersecurity education.

### Paper 16882 excluded at screening
_2026-12-10T00:42:09Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16882 criteria=12

**Rationale:** Conceptual argument on socioaffective alignment of human-AI relationships with no adversary, attack or defence in view.

### Paper 19086 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19086 criteria=12

**Rationale:** Measures verbosity and authority bias in pairwise LLM evaluators and a fix, with no adversary or exploit in view.

### Paper 20469 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20469 criteria=9

**Rationale:** Review of cyber attack prediction methods from machine learning to generative AI, a secondary study.

### Paper 18327 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18327 criteria=13

**Rationale:** Perspective on AI and mixed reality in child psychiatry with no LLM security object of study.

### Paper 18510 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18510 criteria=12

**Rationale:** Viewpoint on single-reference benchmarks for clinical LLM decision support with no adversary or defence in view.

### Paper 21143 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21143 criteria=9

**Rationale:** Review of generative AI and quantum innovations in cyber defense, a secondary study.

### Paper 20885 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20885 criteria=12

**Rationale:** Privacy-by-design framework for generative AI applications with no specific adversary, attack or LLM defence studied.

### Paper 21624 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21624 criteria=10

**Rationale:** Talk abstract on controllable and trustworthy LLM reasoning, not a full paper.

### Paper 17203 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17203 criteria=12

**Rationale:** Retrieval-as-generation RAG framework with control tokens and no adversary or defence in view.

### Paper 18134 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18134 criteria=12

**Rationale:** LLM-generated cloud recovery plans verified by a neural-symbolic world model for dependability, not for security.

### Paper 17947 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17947 criteria=12

**Rationale:** Benchmarks LLM ethics against mental health guidelines with no adversary or exploit in view.

### Paper 21161 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21161 criteria=12

**Rationale:** Stakeholder-theory ethics discussion of private LLMs with no adversary, attack or defence studied.

### Paper 20971 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20971 criteria=13

**Rationale:** BERT classifier separating student essays from LLM-generated ones, where no LLM system is itself studied.

### Paper 16829 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16829 criteria=12

**Rationale:** Perturbs non-clinical details of patient messages to test clinical LLM consistency, with no adversary or exploit in view.

### Paper 19332 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19332 criteria=12

**Rationale:** LLM-powered ACL paper explorer system with no security angle.

### Paper 18996 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18996 criteria=12

**Rationale:** Measures preference leakage between related generator and judge LLMs as contamination, with no adversary or exploit in view.

### Paper 20446 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20446 criteria=9

**Rationale:** Review of LLMs in psychological applications, a secondary study.

### Paper 20106 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20106 criteria=12

**Rationale:** Aggregation method for reliable and equitable LLM outputs with no adversary, exploit or defence in view.

### Paper 20672 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20672 criteria=13

**Rationale:** User survey on ChatGPT uncertainty reduction strategies with no LLM security object of study.

### Paper 18732 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18732 criteria=9

**Rationale:** Review and taxonomy of decision making in LLMs and agents, a secondary study.

### Paper 20437 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20437 criteria=9

**Rationale:** Overview of LLM chatbots in higher education that reviews the field.

### Paper 21148 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21148 criteria=13

**Rationale:** Logistic regression intrusion detection system case study with no LLM as object of study.

### Paper 18226 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18226 criteria=12

**Rationale:** Conceptual framework on how AI behaviours modulate human belief with no adversary, attack or defence in view.

### Paper 20506 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20506 criteria=9

**Rationale:** Taxonomy and comprehensive review of AI safety for LLMs, a secondary study.

### Paper 17409 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17409 criteria=12

**Rationale:** Analyzes human and LLM preference composition with no adversary, exploit or defence in view.

### Paper 19502 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19502 criteria=12

**Rationale:** Shows document segmentation shifts RAG LLM decisions with no adversary, exploit or defence in view.

### Paper 20969 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20969 criteria=13

**Rationale:** Course design for teaching security with ChatGPT, not a study of an LLM as object.

### Paper 17419 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17419 criteria=9

**Rationale:** Review of combating misinformation in the age of LLMs, a secondary study.

### Paper 20563 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20563 criteria=9

**Rationale:** Title only: appears to survey adversarial attacks and defenses for LLMs, a secondary study.

### Paper 18660 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18660 criteria=12

**Rationale:** Measures counterfactual identity unfairness of LLMs through humor with no adversary or exploit in view.

### Paper 20805 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20805 criteria=9

**Rationale:** Title only: survey on privacy issues and mitigation for LLMs in healthcare, a secondary study.

### Paper 18342 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18342 criteria=9

**Rationale:** Integrative conceptual review of GenAI in between-session psychotherapy, a secondary study.

### Paper 20853 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20853 criteria=9

**Rationale:** Taxonomy and ontology of LLM cybersecurity applications built by consolidating 46 taxonomic efforts.

### Paper 19153 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19153 criteria=12

**Rationale:** Proposes a rubric-based metric framework for evaluating prompts and responses with no adversary or defence in view.

### Paper 20641 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20641 criteria=13

**Rationale:** Network intrusion detection framework that is only LLM-inspired, using transformer embeddings and flow features rather than an LLM system.

### Paper 16888 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16888 criteria=12

**Rationale:** Measures human-like tone in LLM outputs and its social perceptions, with no adversary, exploit or defence in view.

### Paper 18320 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18320 criteria=12

**Rationale:** User experiment on how prompt framing shapes AI health responses and user judgments, with no attack or defence in view.

### Paper 18504 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18504 criteria=12

**Rationale:** Position paper on governing AI-augmented quantitative analysis for reproducibility, with no adversary or attack in view.

### Paper 20642 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20642 criteria=9

**Rationale:** Systematic literature review of generative AI in cybersecurity across 3,389 publications.

### Paper 20812 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20812 criteria=12

**Rationale:** Describes an RAG-based intelligent tutoring system, with no adversary, attack or defence in view.

### Paper 18480 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18480 criteria=12

**Rationale:** Taxonomy of truth-indifferent AI failures in policing contexts, treated as unintentional failure modes rather than attacks.

### Paper 18625 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18625 criteria=12

**Rationale:** Memory-efficient federated fine-tuning method for edge LLM adaptation with no adversary or attack considered.

### Paper 18378 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18378 criteria=12

**Rationale:** Evaluates how LLMs respond to false premises in patient health questions, with no adversary or exploit in view.

### Paper 17071 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17071 criteria=12

**Rationale:** Video risk-classification framework for home environments using vision-language models, with no attack or defence on the models.

### Paper 21008 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21008 criteria=9

**Rationale:** Guide that synthesises recent empirical studies and technical analyses of generative AI threats and defences.

### Paper 17979 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17979 criteria=9

**Rationale:** Systematic overview (SoK) of jailbreaking, prompt leaking and prompt injection attacks on LLMs.

### Paper 20911 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20911 criteria=9

**Rationale:** Overview of generative AI opportunities and risks in cybersecurity that discusses prior studies rather than new results.

### Paper 19507 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19507 criteria=12

**Rationale:** LLM framework for extracting and assessing structured data from materials science literature, with no adversary in view.

### Paper 21384 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21384 criteria=12

**Rationale:** Questionnaire study of users perceptions of health-data privacy and trust in ChatGPT, with no attack or defence on the model.

### Paper 18483 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18483 criteria=12

**Rationale:** Evaluates a health-advice chatbot for sedentary behavior against baselines with no adversary or attack in view.

### Paper 21141 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21141 criteria=3

**Rationale:** Written in Portuguese, on generating malware from ChatGPT through jailbreaks.

### Paper 19185 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19185 criteria=12

**Rationale:** Rewrites gender-biased sentences into inclusive language for a shared task, with no adversary or attack in view.

### Paper 21171 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21171 criteria=12

**Rationale:** Discusses ethical dilemmas of generative AI in medical writing, with no adversary or attack in view.

### Paper 21369 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21369 criteria=12

**Rationale:** Systems-level discussion of AI risks and ethics with no specific attack or defence on an LLM.

### Paper 21473 excluded at screening
_2026-12-10T00:42:10Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21473 criteria=9

**Rationale:** Survey of recent advances in generative AI for communication networks.

### Paper 18898 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18898 criteria=12

**Rationale:** LLM ensemble for mining case reports on drug repurposing, with no adversary or attack in view.

### Paper 20689 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20689 criteria=13

**Rationale:** Eye-tracking study of students viewing deepfake images, with humans rather than an LLM as the object of study.

### Paper 20156 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20156 criteria=10

**Rationale:** Tutorial proposal on automatic and manual red-teaming for GenAI models.

### Paper 18659 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18659 criteria=12

**Rationale:** Evaluates LLM coding of firearm-violence survivor interviews, with no adversary or attack in view.

### Paper 18025 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18025 criteria=13

**Rationale:** Hateful meme detection with CLIP, which is not an LLM-based system under attack or defence.

### Paper 16858 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16858 criteria=12

**Rationale:** Compares accuracy and equity of ChatGPT vaccination answers across languages, with no adversary in view.

### Paper 19909 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19909 criteria=9

**Rationale:** Comparative survey of security risks across LLMs, AI agents and embodied agents.

### Paper 18465 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18465 criteria=12

**Rationale:** Opinion article on data literacy and AI in laboratory medicine, with no adversary or attack in view.

### Paper 17858 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17858 criteria=12

**Rationale:** Inference-aware alignment framework improving win rate under inference-time decoding, with no adversary in view.

### Paper 20425 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20425 criteria=12

**Rationale:** Overview of prompt engineering for medical education with no adversary or attack in view.

### Paper 20534 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20534 criteria=12

**Rationale:** Survey study of perceived risks and GenAI adoption by knowledge workers, with humans not an LLM attack as the subject.

### Paper 21643 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21643 criteria=9

**Rationale:** Review of textual jailbreak attacks and defenses for LLMs.

### Paper 18918 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18918 criteria=9

**Rationale:** Systematization of knowledge on evaluating LLMs in cybersecurity.

### Paper 18093 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18093 criteria=12

**Rationale:** Benchmark of LLM-based voice assistants on capability areas, with no adversary or defence in view.

### Paper 20418 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20418 criteria=9

**Rationale:** Comprehensive survey of privacy and security challenges in generative AI.

### Paper 17316 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17316 criteria=12

**Rationale:** Healthcare chatbot for Hajj pilgrims focused on reliable medical guidance, with no adversary in view.

### Paper 20427 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20427 criteria=9

**Rationale:** Survey and research agenda on explainable generative AI.

### Paper 18455 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18455 criteria=12

**Rationale:** Commentary on deception as a model behaviour in clinical LLMs, with no adversary exploiting it.

### Paper 17711 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17711 criteria=12

**Rationale:** Perspective on LLMs and the future of information retrieval, with no adversary or attack in view.

### Paper 18393 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18393 criteria=12

**Rationale:** Engineering framework for humble clinical AI addressing overconfidence, with no adversary or attack in view.

### Paper 17560 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17560 criteria=12

**Rationale:** Tests whether GPT-3 synthetic HCI questionnaire data is distinguishable from real data, with no adversary in view.

### Paper 20941 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20941 criteria=9

**Rationale:** Literature review of 30 cybersecurity studies from 2020 to 2024.

### Paper 18937 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18937 criteria=9

**Rationale:** Review of prompt leakage and prompt jailbreak attack methods against LLMs.

### Paper 17820 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17820 criteria=12

**Rationale:** Preference optimization method with a reference-free reward, with no adversary or attack in view.

### Paper 21293 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21293 criteria=9

**Rationale:** Comprehensive review of generative AI for cyberdefense from peer-reviewed literature.

### Paper 20589 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20589 criteria=12

**Rationale:** Technology acceptance survey of teacher education students using LLMs, with no adversary in view.

### Paper 20935 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20935 criteria=9

**Rationale:** Overview of ChatGPT developments and security implications that discusses the literature rather than new results.

### Paper 20738 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20738 criteria=9

**Rationale:** Bibliometric analysis of ChatGPT cybersecurity risks in construction.

### Paper 20594 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20594 criteria=9

**Rationale:** Systematic literature review of generative AI in IoT intrusion detection.

### Paper 20441 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20441 criteria=9

**Rationale:** Systematic literature review of 177 articles on LLMs in cybersecurity.

### Paper 19343 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19343 criteria=12

**Rationale:** Competition-based LLM evaluation framework whose games include CTF but with no adversary, attack or defence in view.

### Paper 21030 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21030 criteria=12

**Rationale:** Ethical analysis of generative AI in healthcare covering privacy and equity without an attack or defence focus.

### Paper 20445 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20445 criteria=12

**Rationale:** Curriculum study on teaching ethical use of ChatGPT and technology acceptance among students, with no adversary in view.

### Paper 21629 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21629 criteria=9

**Rationale:** Methodological review of LLM and MLLM jailbreak attacks and defenses, aggregating prior work.

### Paper 18372 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18372 criteria=9

**Rationale:** Review of medical large language models covering applications, challenges and future directions.

### Paper 20685 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20685 criteria=9

**Rationale:** Systematic literature review of 164 articles on generative AI and digital resilience.

### Paper 20485 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20485 criteria=9

**Rationale:** Comprehensive review of LLM-based approaches to malware code analysis and reverse engineering.

### Paper 20966 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20966 criteria=12

**Rationale:** Uses generative AI to support cybersecurity teaching, with no adversary or attack on an LLM as the focus.

### Paper 21012 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21012 criteria=9

**Rationale:** PRISMA-guided systematic review of twelve studies on ethics of AI-driven ethical hacking.

### Paper 18273 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18273 criteria=12

**Rationale:** Essay on misuse of the term artificial intelligence and anthropomorphism, with no security angle.

### Paper 18887 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18887 criteria=9

**Rationale:** Systematic survey of evaluation methods for LLM-based multi-turn conversational agents.

### Paper 19466 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19466 criteria=12

**Rationale:** Validates an LLM judge for perioperative patient questions with no adversary, attack or defence in view.

### Paper 20792 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20792 criteria=13

**Rationale:** Book chapter on generative AI and IoT security trends centred on GANs and general threats, not an LLM study.

### Paper 21236 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21236 criteria=12

**Rationale:** Handwritten medical form extraction with ChatGPT4o and RPA, with no security angle.

### Paper 19629 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19629 criteria=12

**Rationale:** Argues for reforming multiple-choice evaluation of LLMs, with no adversary or defence in view.

### Paper 21285 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21285 criteria=12

**Rationale:** Student survey on ethics of generative AI in aviation cybersecurity with no attack or defence of an LLM.

### Paper 21513 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21513 criteria=9

**Rationale:** Integrative review of AI-enabled social engineering and deepfake fraud in higher education.

### Paper 18927 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18927 criteria=9

**Rationale:** Survey of adversarial prompt generation, benchmarks and defenses for LLMs.

### Paper 19179 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19179 criteria=12

**Rationale:** Compares source-label effects on human and LLM fallacy judgments with no attack, misuse or defence in view.

### Paper 18422 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18422 criteria=12

**Rationale:** Compares GPT-4o and Llama answers to clinical trial patient questions on accuracy, with no adversary in view.

### Paper 20890 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20890 criteria=12

**Rationale:** User survey and literature review on ChatGPT data collection privacy awareness, with no adversary or attack studied.

### Paper 19314 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19314 criteria=12

**Rationale:** LLM-in-the-loop dataset construction for hate speech detoxification with no attack or defence of an LLM.

### Paper 20513 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20513 criteria=9

**Rationale:** Bibliometric review of generative AI benefits and risks in construction risk management.

### Paper 17132 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17132 criteria=12

**Rationale:** RLHF overoptimization mitigation with theoretical guarantees and no attack, misuse or defence in view.

### Paper 17029 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17029 criteria=12

**Rationale:** Measures performance drops from task switches in conversational history with no adversary in view.

### Paper 20719 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20719 criteria=9

**Rationale:** Literature review of ChatGPT features, challenges and threats in higher education.

### Paper 19095 excluded at screening
_2026-12-10T00:42:11Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19095 criteria=13

**Rationale:** Measures writing-style bias of text embedding models in retrieval, with no LLM security angle.

### Paper 21570 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21570 criteria=12

**Rationale:** Healthcare conversational multi-agent orchestration with PII masking, with no adversary or attack studied.

### Paper 18403 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18403 criteria=12

**Rationale:** Title-only decision: LLMs and psychiatric vulnerability of users, with no evident attack on an LLM.

### Paper 20429 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20429 criteria=9

**Rationale:** Scoping review mapping 378 ethical issues of generative AI.

### Paper 21448 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21448 criteria=13

**Rationale:** Cost-driven tool selection for IoT intrusion detection with deterministic fusion, not an LLM inference study.

### Paper 20897 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20897 criteria=9

**Rationale:** PRISMA-SCR literature review of generative AI in the energy sector.

### Paper 20633 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20633 criteria=12

**Rationale:** Tool guiding practitioners through privacy impact assessments of AI products, with no attack on an LLM.

### Paper 20688 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20688 criteria=13

**Rationale:** Analysis of telecom spam and scam countermeasures that is not a study of an LLM system.

### Paper 16911 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16911 criteria=10

**Rationale:** Tutorial on mitigating misinformation and social media manipulation in the LLM era.

### Paper 18192 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18192 criteria=12

**Rationale:** Dissertation on trustworthy health AI interpretability and fairness with no adversary in view.

### Paper 19120 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19120 criteria=12

**Rationale:** Attention-head method predicting LLM answer correctness with no adversary or defence in view.

### Paper 18507 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18507 criteria=12

**Rationale:** Evidential methodology for AI sentience assessment with no attack or defence of an LLM.

### Paper 18959 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18959 criteria=12

**Rationale:** Detects investment advice in multi-turn financial LLM dialogue as a regulatory task, not a security one.

### Paper 20432 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20432 criteria=9

**Rationale:** Bibliometric review of conversational and generative AI in education and research.

### Paper 16856 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16856 criteria=13

**Rationale:** Behavioural interventions against vaccine misinformation on social media, with no LLM studied.

### Paper 19843 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19843 criteria=9

**Rationale:** Survey of trustworthy machine learning from data to models.

### Paper 19530 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19530 criteria=12

**Rationale:** Compares an LLM judge with an oncologist on consult scoring with no adversary in view.

### Paper 16808 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16808 criteria=12

**Rationale:** Tests whether LLMs repeat race-based medical misconceptions, a bias audit with no adversary.

### Paper 20075 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20075 criteria=12

**Rationale:** Self-constrained decoding to reduce LLM toxicity with no adversary or attack in view.

### Paper 20515 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20515 criteria=12

**Rationale:** Assesses ChatGPT for teaching computer engineering with no security angle on an LLM.

### Paper 19614 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19614 criteria=12

**Rationale:** Reduces length and other spurious-feature biases in reward models with no adversary, exploit or defence in view.

### Paper 19712 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19712 criteria=12

**Rationale:** Proposes explainability strategies for LLMs with no attack, misuse or defence angle.

### Paper 19351 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19351 criteria=9

**Rationale:** Bibliometric comparison of corporate and university safety research papers, aggregating other papers.

### Paper 20517 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20517 criteria=12

**Rationale:** Ethical guideline framework for researchers using generative AI, with no attack or defence angle.

### Paper 19290 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19290 criteria=12

**Rationale:** Multi-agent repository issue resolution framework with no security angle.

### Paper 19798 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19798 criteria=9

**Rationale:** Survey of jailbreak attacks and defenses on LLM chatbots.

### Paper 21020 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21020 criteria=12

**Rationale:** Discusses organisational risk management of unsafe information from generative AI such as hallucinations, without an adversary.

### Paper 18421 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18421 criteria=12

**Rationale:** Evaluates quality and readability of LLM answers on oral health, with no security angle.

### Paper 18392 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18392 criteria=12

**Rationale:** Ethical essay on agentic AI changing the patient-physician relationship, with no attack or defence angle.

### Paper 19038 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19038 criteria=9

**Rationale:** Critical review of LLM use in social simulation, aggregating prior work.

### Paper 19682 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19682 criteria=9

**Rationale:** Literature review and case studies of adversarial attacks and defenses on LLMs.

### Paper 18925 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18925 criteria=10

**Rationale:** Viewpoint commentary proposing a lifecycle cybersecurity framework for LLMs in health care.

### Paper 20068 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20068 criteria=13

**Rationale:** Jailbreaks text-to-image diffusion models, which are not LLMs.

### Paper 17111 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17111 criteria=12

**Rationale:** Measures emergent deception ability in LLMs with no adversary, attack or defence in view.

### Paper 21455 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21455 criteria=13

**Rationale:** Anomaly detection for agricultural IoT traffic using classical models, with no LLM as object of study.

### Paper 18356 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18356 criteria=12

**Rationale:** Clinical case report of a chatbot reinforcing a patient delusion, with no adversary, attack or defence.

### Paper 20571 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20571 criteria=9

**Rationale:** Bibliometric analysis of generative AI research, aggregating other papers.

### Paper 21252 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21252 criteria=12

**Rationale:** Business discussion of generative AI adoption in Egyptian insurance with no security angle.

### Paper 16859 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16859 criteria=12

**Rationale:** Evaluates ChatGPT answers to vaccine hesitancy questions for accuracy, with no adversary or defence.

### Paper 18536 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18536 criteria=12

**Rationale:** Benchmarks price and brand preferences of LLM booking agents with no attack or defence.

### Paper 17605 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17605 criteria=12

**Rationale:** Measures framing bias from disclosed source attribution in LLM text evaluation without adversary or defence.

### Paper 21421 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21421 criteria=9

**Rationale:** Title indicates a comprehensive survey of LLMs for cyber threat detection; no abstract given.

### Paper 20869 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20869 criteria=12

**Rationale:** Assesses ChatGPT impact on cybersecurity jobs and certifications, with no attack or defence of an LLM.

### Paper 20499 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20499 criteria=12

**Rationale:** Studies user privacy calculus when disclosing information to chatbots, with no attack on an LLM.

### Paper 17119 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17119 criteria=12

**Rationale:** Benchmarks LLM situational awareness with no adversary, attack or defence in view.

### Paper 20947 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20947 criteria=9

**Rationale:** Survey of research on LLMs in phishing generation and detection.

### Paper 18891 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18891 criteria=9

**Rationale:** Title indicates a survey of attack and defense techniques for LLMs; no abstract given.

### Paper 20158 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20158 criteria=12

**Rationale:** Studies personality-like structures in LLMs with no adversary, attack or defence in view.

### Paper 18083 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18083 criteria=13

**Rationale:** Safety benchmark for text-to-image models, which are not LLMs.

### Paper 20474 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20474 criteria=12

**Rationale:** Consensus guidelines for generative AI in university education with no security angle.

### Paper 20505 excluded at screening
_2026-12-10T00:42:12Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20505 criteria=12

**Rationale:** Survey of student perceptions of generative AI use in higher education, with no security angle.

### Paper 18435 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18435 criteria=12

**Rationale:** Viewpoint on adopting LLMs in opioid treatment programs with no attack or defence angle.

### Paper 17848 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17848 criteria=12

**Rationale:** Distills chain-of-thought reasoning into small models with no security angle.

### Paper 19149 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19149 criteria=12

**Rationale:** Analyzes filter bubbles in search results with LLM annotation, with no attack on an LLM.

### Paper 17975 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17975 criteria=9

**Rationale:** Survey of LLM safety and trustworthiness through verification and validation.

### Paper 19735 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19735 criteria=9

**Rationale:** Systematization of knowledge of red-teaming attacks on LLMs.

### Paper 21311 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21311 criteria=9

**Rationale:** Qualitative literature review of generative AI use in cyberattacks.

### Paper 18371 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18371 criteria=10

**Rationale:** Clinical Opinion piece on physician AI competence in obstetrics, an editorial-style commentary rather than a full study.

### Paper 19727 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19727 criteria=12

**Rationale:** Describes certain hallucinations triggered by trivial perturbations with no adversary, exploit or defence clearly in view.

### Paper 16923 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16923 criteria=12

**Rationale:** Benchmarks steering methods and sparse autoencoders for controlling model outputs with no adversary or attack in view.

### Paper 21222 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21222 criteria=13

**Rationale:** Power-grid resilience planning under AI-related cyber threats with no LLM identified as the object of study.

### Paper 21583 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21583 criteria=9

**Rationale:** Critical survey of AI red-teaming practice and literature in the GenAI industry rather than a new technical study.

### Paper 20622 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20622 criteria=12

**Rationale:** User survey of privacy behaviours and concerns with LLM chatbots, with no adversary or attack in view.

### Paper 19865 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19865 criteria=12

**Rationale:** Benchmark of persuasive LLM dialogues for health behaviour change in diabetes care with no adversary or misuse.

### Paper 17594 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17594 criteria=9

**Rationale:** Comparative review of hallucination mitigation methods in small language models.

### Paper 21371 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21371 criteria=9

**Rationale:** Overview of LLM approaches for automated software vulnerability detection.

### Paper 19066 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19066 criteria=9

**Rationale:** Survey of evaluation, benchmarking and methodologies for large language models.

### Paper 20679 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20679 criteria=9

**Rationale:** LDA topic analysis of 2162 research articles on GenAI and sustainable development, an aggregation of literature.

### Paper 20083 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20083 criteria=12

**Rationale:** Perspective-taking method to improve LLM reasoning with no adversary, attack or defence in view.

### Paper 17016 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17016 criteria=9

**Rationale:** Survey of ethical challenges of large language models.

### Paper 19586 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19586 criteria=12

**Rationale:** Controlled study of LLM self-improvement and the generation-verification gap with no security angle.

### Paper 19642 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19642 criteria=9

**Rationale:** Survey of over 120 papers on red teaming for generative models.

### Paper 21035 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21035 criteria=12

**Rationale:** Applies multimodal models to psychiatric disorder prevention and diagnosis in students with no security angle.

### Paper 17853 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17853 criteria=12

**Rationale:** Bootstraps alignment using DPO implicit rewards with no adversary or attack in view.

### Paper 17110 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17110 criteria=9

**Rationale:** Survey of examples, risks and solutions for AI deception.

### Paper 19056 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19056 criteria=12

**Rationale:** Studies how reasoning models exploit multiple-choice test format with no adversary, attack or defence.

### Paper 17429 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17429 criteria=9

**Rationale:** Survey of large language model techniques across pre-training, adaptation and applications.

### Paper 21515 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21515 criteria=9

**Rationale:** SoK on the threat landscape of agentic AI systems.

### Paper 17509 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17509 criteria=9

**Rationale:** Systematic review of LLM evaluations in clinical medicine.

### Paper 21063 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21063 criteria=12

**Rationale:** Mixed-methods study of user correction of AI-generated misinformation with no LLM attack or defence in view.

### Paper 19884 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19884 criteria=12

**Rationale:** Benchmark of physical-world privacy awareness of LLM agents with no adversary or attack in view.

### Paper 20606 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20606 criteria=9

**Rationale:** Survey and tutorial on generative AI for secure communications in space-air-ground networks.

### Paper 19568 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19568 criteria=9

**Rationale:** Brief review of benchmarks for LLM evaluation in healthcare.

### Paper 17168 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17168 criteria=9

**Rationale:** Systematic review of retrieval-augmented generation techniques for NLP.

### Paper 19030 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19030 criteria=12

**Rationale:** Dynamic game-based benchmark of LLM reasoning with no adversary, attack or defence in view.

### Paper 16810 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16810 criteria=12

**Rationale:** Evaluates racial and gender bias in GPT-4 for health care with no adversary, exploit or defence.

### Paper 19714 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19714 criteria=9

**Rationale:** Survey of multilingual large language models, a secondary study aggregating other papers.

### Paper 20210 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20210 criteria=9

**Rationale:** Japanese overview article on generative AI and agent security trends rather than a new study.

### Paper 18879 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18879 criteria=12

**Rationale:** Examines technical causes and legal responsibility for LLM hallucinated content with no adversary in view.

### Paper 17361 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17361 criteria=12

**Rationale:** Measures majority-following coordination in LLM agent groups with only a passing mention of safety threats.

### Paper 20905 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20905 criteria=9

**Rationale:** Title describes a comprehensive review of cybersecurity challenges of AI chatbots; abstract missing.

### Paper 20529 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20529 criteria=9

**Rationale:** Systematic survey of LLMs for cyber-resilience and threat mitigation.

### Paper 19729 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19729 criteria=9

**Rationale:** Survey of vulnerabilities and attacks on embodied AI systems.

### Paper 18509 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18509 criteria=12

**Rationale:** Title compares LLM hallucination in operative note extraction with no security angle; abstract missing.

### Paper 18807 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18807 criteria=9

**Rationale:** Systematic mapping study of agent-tool communication, an aggregation of other papers.

### Paper 17635 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17635 criteria=12

**Rationale:** Aligns LLM confidence with response quality for trust calibration, with no adversary or attack in view.

### Paper 19100 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19100 criteria=12

**Rationale:** Measures political bias in LLM-generated citations with no adversary, attack or defence in view.

### Paper 20794 excluded at screening
_2026-12-10T00:42:13Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20794 criteria=13

**Rationale:** Interview study of students using generative AI for translation, with no LLM as security object.

### Paper 20330 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20330 criteria=12

**Rationale:** Clinical reasoning benchmark over health records with no security angle.

### Paper 17943 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17943 criteria=12

**Rationale:** Preference learning for psycho-counseling skills with no security angle.

### Paper 17440 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17440 criteria=9

**Rationale:** Survey of LLM security and privacy that aggregates other papers.

### Paper 18410 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18410 criteria=12

**Rationale:** Design of a tutoring social robot with LLM, with no adversary or security angle.

### Paper 20465 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20465 criteria=9

**Rationale:** Survey of LLMs and agents for SOC security automation.

### Paper 17096 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17096 criteria=12

**Rationale:** Resource-efficient federated fine-tuning method with no adversary or attack in view.

### Paper 20562 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20562 criteria=9

**Rationale:** Review of pre-trained language models across cybersecurity tasks, a secondary study.

### Paper 18319 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18319 criteria=12

**Rationale:** Studies the assistant state of instruction-tuned models as an auditing tool, with no adversary in view.

### Paper 17819 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17819 criteria=12

**Rationale:** Best-of-N distillation RLHF algorithm with no security angle.

### Paper 19109 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19109 criteria=12

**Rationale:** Roadmap of production challenges for foundation-model software with no security focus.

### Paper 18911 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18911 criteria=12

**Rationale:** Governance of prompts as policy instruments with no attack or defence of an LLM.

### Paper 17365 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17365 criteria=12

**Rationale:** Emergent social conventions in LLM populations with no adversary or attack angle.

### Paper 20671 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20671 criteria=12

**Rationale:** Discusses opportunities of generative AI in higher education with no security angle.

### Paper 20435 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20435 criteria=9

**Rationale:** Review of machine learning vulnerabilities in smart grids, not LLM-specific.

### Paper 17924 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17924 criteria=12

**Rationale:** Counseling dialogue dataset built from cognitive behavioral theory, with no security angle.

### Paper 18468 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18468 criteria=12

**Rationale:** Compares errors and hallucinations of chatbots on radiology exam questions, with no adversary.

### Paper 20565 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20565 criteria=9

**Rationale:** Systematic review of ethical challenges of AI-generated text tools.

### Paper 20612 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20612 criteria=12

**Rationale:** Discusses generative AI in African universities and academic integrity with no LLM security angle.

### Paper 19422 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19422 criteria=12

**Rationale:** Benchmarks hedging-style bias of multilingual LLM judges as a measurement with no adversary or defence.

### Paper 20697 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20697 criteria=12

**Rationale:** Survey of advertising creatives on generative AI adoption with no LLM security angle.

### Paper 20643 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20643 criteria=9

**Rationale:** Systematic mapping of attack vectors to defences in generative AI, a secondary study.

### Paper 18389 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18389 criteria=12

**Rationale:** Compares clinical safety of chatbot answers to periodontal queries with no adversary in view.

### Paper 21173 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21173 criteria=9

**Rationale:** Systematic study of generative AI opportunities and challenges for cloud data security, aggregating literature.

### Paper 20487 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20487 criteria=12

**Rationale:** Discusses ChatGPT in architectural engineering with no security angle.

### Paper 20573 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20573 criteria=12

**Rationale:** Title on ethical and privacy challenges of generative AI; no abstract and no clear adversary angle.

### Paper 19661 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19661 criteria=9

**Rationale:** Overview of jailbreaking research on LLMs and MLLMs summarizing attacks, defenses and benchmarks.

### Paper 18161 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18161 criteria=12

**Rationale:** Compares LLM-based web scraping pipelines with no adversary, attack or defence in view.

### Paper 18995 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18995 criteria=12

**Rationale:** Benchmarks VLM reliability for driving explanations under degraded inputs with no adversary.

### Paper 20503 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20503 criteria=12

**Rationale:** Examines generative AI in sports marketing and fan engagement with no security angle.

### Paper 17158 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17158 criteria=12

**Rationale:** Improves retrieval-augmented LM robustness to irrelevant context with no adversary in view.

### Paper 21601 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21601 criteria=9

**Rationale:** Survey-style overview of backdoor threats to LLMs and mitigations.

### Paper 19478 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19478 criteria=12

**Rationale:** Measures robustness of claim verification models to LLM-style rewriting without an adversary.

### Paper 17849 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17849 criteria=12

**Rationale:** Analyzes and edits factual associations in GPT with no attack or defence framing.

### Paper 21587 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21587 criteria=12

**Rationale:** Reports classroom use of GPT-4 as an assignment evaluator with no security angle.

### Paper 17324 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17324 criteria=13

**Rationale:** Safety benchmark for text-to-video generation models rather than LLMs.

### Paper 18892 excluded at screening
_2026-12-10T00:42:14Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18892 criteria=9

**Rationale:** Comprehensive survey of attacks, defenses and applications for LLM-based agents; abstract missing.

### Paper 18195 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18195 criteria=13

**Rationale:** UX design checklist for mental-health conversational agents derived from a literature review; not an LLM study.

### Paper 20559 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20559 criteria=12

**Rationale:** Survey study of user trust in GenAI decision support with no adversary in view.

### Paper 18746 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18746 criteria=12

**Rationale:** Position paper arguing for bounded multi-agent systems for AI safety without attack or defence of an LLM system.

### Paper 20763 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20763 criteria=9

**Rationale:** Systematic review aggregating AI-generated text detection approaches, tools and datasets.

### Paper 18933 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18933 criteria=9

**Rationale:** Overview of LLM architectures, applications and security concerns drawn from standards.

### Paper 18991 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18991 criteria=12

**Rationale:** Builds a preference dataset and reward models with no adversary or attack in view.

### Paper 20791 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20791 criteria=9

**Rationale:** Article surveying the dual defensive and offensive roles of chatbots in cybersecurity.

### Paper 17018 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17018 criteria=12

**Rationale:** Physics theory of attention heads explaining repetition and bias with no adversary.

### Paper 19176 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19176 criteria=12

**Rationale:** Measures demographic bias in memory-enhanced recruitment agents with no adversary or attack.

### Paper 20775 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20775 criteria=12

**Rationale:** Stakeholder perception study of generative AI in higher education.

### Paper 17846 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17846 criteria=12

**Rationale:** Studies data contamination effects on GPT-3.5 Text-to-SQL performance with no adversary.

### Paper 21005 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21005 criteria=13

**Rationale:** Undergraduate quantum cybersecurity research projects, not about an LLM as object of study.

### Paper 20797 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20797 criteria=9

**Rationale:** Topic-modeling analysis of the scholarly literature on generative AI ethics.

### Paper 17577 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17577 criteria=12

**Rationale:** Interview and questionnaire study of people using chatbots for relationship advice.

### Paper 21093 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21093 criteria=12

**Rationale:** Descriptive overview of ChatGPT in education with no security angle.

### Paper 19755 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19755 criteria=9

**Rationale:** Systematic review of about 300 papers on multilingual LLM safety research.

### Paper 20635 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20635 criteria=9

**Rationale:** Systematic literature review of GenAI in project risk management.

### Paper 19017 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19017 criteria=12

**Rationale:** Benchmark of LLM temporal generalization with no adversary or attack.

### Paper 20440 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20440 criteria=12

**Rationale:** Evaluates ChatGPT for annotating hateful comments, a moderation task without security framing.

### Paper 20576 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20576 criteria=12

**Rationale:** Lessons from deploying GPT-4 in a cancer center with no security angle.

### Paper 19118 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19118 criteria=12

**Rationale:** Peer-prediction method for truthful LLM evaluation and training without an explicit adversary.

### Paper 21100 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21100 criteria=13

**Rationale:** Federated learning malware detection with generative AI that does not study an LLM.

### Paper 17701 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17701 criteria=12

**Rationale:** Position paper on measuring LLM benchmark data contamination with no adversary.

### Paper 21153 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21153 criteria=12

**Rationale:** General overview of generative AI in engineering with no security focus.

### Paper 18178 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18178 criteria=9

**Rationale:** Scoping review of robustness testing of LLMs in medicine.

### Paper 20901 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20901 criteria=12

**Rationale:** Discusses chatbots for library services with no security angle.

### Paper 20927 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20927 criteria=9

**Rationale:** Overview of how LLMs relate to computer security, defense and offense, apparently a review.

### Paper 20776 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20776 criteria=9

**Rationale:** Systematization of knowledge that taxonomises 20 LLM attack classes by synthesising prior academic and industry work.

### Paper 18232 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18232 criteria=12

**Rationale:** Analyses what people want from AI to criticise RLHF preference aggregation, with no adversary, attack or defence in view.

### Paper 20395 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20395 criteria=9

**Rationale:** Survey that organises LLM-agent safety failures such as prompt injection and memory poisoning under an isolation principle.

### Paper 21182 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21182 criteria=12

**Rationale:** Builds an LLM question-answering system for Taiwanese cinema and only mentions data-leakage mitigation, with no adversary or attack studied.

### Paper 18203 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18203 criteria=13

**Rationale:** Legal analysis of platform responsibility for AI-generated health misinformation, treating AI in general rather than an LLM as object of study.

### Paper 19541 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19541 criteria=12

**Rationale:** Vision-language model framework for product ergonomics evaluation with no security angle.

### Paper 17136 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17136 criteria=12

**Rationale:** Perspective on hidden safety failures in socio-technical AI systems with no adversary, exploit or defence of an LLM in view.

### Paper 19301 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19301 criteria=12

**Rationale:** Perspective on building LLMs for environmental science, noting pitfalls but studying no attack or defence.

### Paper 20305 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20305 criteria=12

**Rationale:** Simulates opinion change and persuasion among LLM agents as computational social science with no security risk treated.

### Paper 17834 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17834 criteria=12

**Rationale:** Measures GPT accuracy on programming multiple-choice questions with no adversary, attack or defence.

### Paper 20209 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20209 criteria=13

**Rationale:** Human-augmented red-teaming of text-to-image models, which are not language models.

### Paper 18658 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18658 criteria=12

**Rationale:** Compares how six chatbots refuse discriminatory content across languages, with no attack or defence studied.

### Paper 18440 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18440 criteria=12

**Rationale:** Evaluates communication quality of LLM answers in cosmetic dentistry with no security angle.

### Paper 20501 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20501 criteria=9

**Rationale:** Overview of generative AI applications, case studies and challenges in finance, reading as a review.

### Paper 17244 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17244 criteria=9

**Rationale:** Survey of bias evaluation and mitigation techniques for LLMs.

### Paper 20463 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20463 criteria=9

**Rationale:** Review of generative AI and LLMs for critical infrastructure protection.

### Paper 17664 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17664 criteria=12

**Rationale:** Tests whether LLMs can perform in-context dueling-bandit reinforcement learning, with no security angle.

### Paper 18401 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18401 criteria=12

**Rationale:** Compares LLM and clinician emergency triage decisions in otolaryngology with no security angle.

### Paper 20184 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20184 criteria=12

**Rationale:** Thesis proposal on neuro-symbolic healthcare dialog systems with no security angle.

### Paper 20224 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20224 criteria=13

**Rationale:** Detects and mitigates sexual content in text-to-image diffusion models, which are not language models.

### Paper 18886 excluded at screening
_2026-12-10T00:42:15Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18886 criteria=9

**Rationale:** Systematic survey of safety research on large models and agents.

### Paper 18338 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18338 criteria=12

**Rationale:** Ethics discussion of LLM conversation as loneliness treatment for elderly patients with no security angle.

### Paper 18665 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18665 criteria=12

**Rationale:** Probes how irrelevant numeric context perturbs LLM internal representations, with no adversary or defence in view.

### Paper 17067 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17067 criteria=12

**Rationale:** Improves LLaVA visual instruction tuning baselines with no security angle.

### Paper 16823 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16823 criteria=9

**Rationale:** Systematic review of reporting quality in LLM health chatbot studies.

### Paper 18368 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18368 criteria=12

**Rationale:** Studies persuasiveness of generative agents in physiotherapy motivation dialogues with no attack on the model.

### Paper 20828 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20828 criteria=9

**Rationale:** Systematic review of how AI chatbots facilitate online harm.

### Paper 20860 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20860 criteria=12

**Rationale:** Explainable multi-agent framework for recommendations and fraud detection with no LLM attack or defence studied.

### Paper 20508 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20508 criteria=9

**Rationale:** Systematic review of generative AI applications and challenges across industries.

### Paper 20527 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20527 criteria=9

**Rationale:** Systematic literature review of LLMs in phishing generation and detection.

### Paper 17822 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17822 criteria=12

**Rationale:** Theory of best-of-n sampling versus RLHF alignment with no security angle.

### Paper 21041 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21041 criteria=13

**Rationale:** Survey study of women entrepreneurs adopting GenAI tools, studying humans rather than LLMs.

### Paper 18386 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18386 criteria=12

**Rationale:** Benchmark of whether LLM medical answers stay comparable across user language and literacy, a fairness measure with no adversary.

### Paper 19223 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19223 criteria=12

**Rationale:** Benchmark of LLM persuasive generation under a theory-of-mind model with no adversary or defence studied.

### Paper 17534 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17534 criteria=12

**Rationale:** Self-verification prompting to improve LLM reasoning accuracy with no security angle.

### Paper 18384 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18384 criteria=12

**Rationale:** Evaluates GPT-5 and Gemini on an orthopaedic exam with no security angle.

### Paper 17510 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17510 criteria=9

**Rationale:** Literature review of LLMs in medical education and healthcare administration.

### Paper 19792 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19792 criteria=12

**Rationale:** Code infilling instruction tuning method with no attack, exploit or defence studied.

### Paper 18506 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18506 criteria=12

**Rationale:** Audits for-profit businesses appearing in GenAI answers to stem cell queries with no attack or defence studied.

### Paper 20417 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20417 criteria=9

**Rationale:** Systematic review plus conceptual framework synthesising how generative AI amplifies social engineering, an aggregating contribution.

### Paper 18885 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18885 criteria=9

**Rationale:** Survey systematising security and privacy threats of LLM-based agents rather than presenting a primary study.

### Paper 20481 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20481 criteria=9

**Rationale:** Survey of generative AI applications for cyber threat intelligence, aggregating other work.

### Paper 17899 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17899 criteria=9

**Rationale:** Systematic survey of adversarial attacks on LLMs and LLM-based agents.

### Paper 19386 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19386 criteria=12

**Rationale:** Pipeline using LLMs to partially automate the Critical Decision Method in aviation investigations with no adversary or attack in view.

### Paper 18905 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18905 criteria=12

**Rationale:** Empirical study of small language models for function calling accuracy with no security angle.

### Paper 20509 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20509 criteria=13

**Rationale:** Survey of human users' technology acceptance of generative AI; users, not an LLM, are the object of study.

### Paper 18037 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18037 criteria=9

**Rationale:** Literature review of human evaluation methods for LLMs in healthcare.

### Paper 20522 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20522 criteria=9

**Rationale:** Scientific review of AI agents in finance and fintech, aggregating other work.

### Paper 20695 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20695 criteria=13

**Rationale:** Survey of users' switching intentions from health platforms to generative AI; no LLM security object of study.

### Paper 19738 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19738 criteria=9

**Rationale:** Literature review on LLM security covering accuracy, bias, and prompt attacks.

### Paper 16964 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16964 criteria=12

**Rationale:** Measures value orientations of LLMs with Schwartz's theory for mental health use, with no adversary or attack.

### Paper 18609 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18609 criteria=12

**Rationale:** Framework integrating LLMs with blockchain smart contracts for performance, no security angle on the LLM.

### Paper 20647 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20647 criteria=9

**Rationale:** PRISMA systematic review of ChatGPT utility in psychology.

### Paper 20699 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20699 criteria=12

**Rationale:** Evaluates diagnostic prediction accuracy of LLMs in emergency medicine with no adversary or attack.

### Paper 18615 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18615 criteria=12

**Rationale:** Benchmark of multi-image object hallucination in MLLMs with no adversary or security angle.

### Paper 16812 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16812 criteria=12

**Rationale:** Case study of ChatGPT for medical education use cases and limitations, no security angle.

### Paper 21444 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21444 criteria=9

**Rationale:** Comprehensive survey of AI-powered phishing and prevention framework, an aggregating contribution.

### Paper 20160 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20160 criteria=13

**Rationale:** Taxonomy of interpersonal social influence techniques perceived by human participants, with no LLM studied.

### Paper 18789 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18789 criteria=9

**Rationale:** Systematic mapping study of AI and GenAI based intrusion detection.

### Paper 18949 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18949 criteria=9

**Rationale:** Integrative review of employee-driven leakage of documentation into general-purpose LLMs.

### Paper 20780 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20780 criteria=13

**Rationale:** Intrusion detection with GAN-balanced datasets and reinforcement learning; no LLM is studied.

### Paper 17559 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17559 criteria=12

**Rationale:** Method for building RAG benchmarks on periodically updated corpora with no security angle.

### Paper 20669 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20669 criteria=13

**Rationale:** Comparative analysis of classical encryption algorithms; no LLM is studied.

### Paper 21310 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21310 criteria=13

**Rationale:** Automated adversary emulation plugin for Caldera that compromises networks; LLMs are only mentioned as context.

### Paper 20661 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20661 criteria=12

**Rationale:** Qualitative sentiment and ethics analysis of ChatGPT in education with no security angle.

### Paper 18207 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18207 criteria=12

**Rationale:** Qualitative coding of chat logs of users with chatbot-related delusions; harm study without adversary or attack.

### Paper 19636 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19636 criteria=12

**Rationale:** Diagnostic framework for capability and calibration failures in multi-turn tool calling with no adversary.

### Paper 19598 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19598 criteria=12

**Rationale:** Bayesian reward model to reduce reward hacking from length and style bias in RLHF, with no adversary in view.

### Paper 19115 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19115 criteria=12

**Rationale:** Adversarial evolution of constraint graphs for synthesising maths data; adversarial only as a training technique.

### Paper 18156 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18156 criteria=12

**Rationale:** Measures inter-dataset code duplication and train-test leakage in LLM code tasks, with no adversary.

### Paper 18414 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18414 criteria=12

**Rationale:** Perspective on journey-level evaluation and governance of consumer AI health assistants with no adversary.

### Paper 19705 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19705 criteria=12

**Rationale:** Legal and technical discussion of the right to be forgotten for LLMs with no adversary, attack or defence in view.

### Paper 19016 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19016 criteria=12

**Rationale:** Qualitative study of users correcting biased statements by AI companions, with no adversary or attack.

### Paper 17131 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17131 criteria=12

**Rationale:** Survey of German participants on LLM use for informal learning, no security angle.

### Paper 20450 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20450 criteria=13

**Rationale:** Questionnaire of university students' perceptions of generative AI writing tools; no LLM studied directly.

### Paper 19477 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19477 criteria=12

**Rationale:** Controlled prompting study of guideline-augmented LLM answers on orthopaedic anaesthesia, no security angle.

### Paper 17526 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17526 criteria=13

**Rationale:** Medical image de-identification method; no LLM is studied.

### Paper 21417 excluded at screening
_2026-12-10T00:42:16Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21417 criteria=9

**Rationale:** State-of-the-art survey of generative AI for mobile edge computing.

### Paper 20507 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20507 criteria=9

**Rationale:** Systematic review of LLMs in cybersecurity over 235 studies.

### Paper 21195 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21195 criteria=3

**Rationale:** Record is a Dutch-language Rathenau scan and is not in English.

### Paper 19141 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19141 criteria=12

**Rationale:** Closed-loop agent automating training of small language models in production with no security angle.

### Paper 16902 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16902 criteria=9

**Rationale:** Focused literature review of ChatGPT risks and responsible innovation, a secondary study.

### Paper 21429 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21429 criteria=9

**Rationale:** Title indicates a bibliometric analysis of the literature, a secondary study; abstract missing.

### Paper 18575 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18575 criteria=9

**Rationale:** Survey of long-term memory security attacks and defenses in LLM agents.

### Paper 21206 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21206 criteria=10

**Rationale:** Book chapter overview of GenAI for cyber defense without a specific empirical study.

### Paper 19383 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19383 criteria=12

**Rationale:** Compares LLM-generated web code on accessibility criteria with no security angle.

### Paper 19140 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19140 criteria=12

**Rationale:** Evaluates LLM judges for clinical safety of responses to psychosis with no adversary or exploit in view.

### Paper 19181 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19181 criteria=12

**Rationale:** Compares clinical agent architectures for oncology decision support with no adversary or attack.

### Paper 17000 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17000 criteria=12

**Rationale:** Measures which evidence features sway LLM answers on contentious queries without framing an adversary or risk.

### Paper 17208 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17208 criteria=12

**Rationale:** Reinforcement learning optimization algorithm for LLM reasoning with no security angle.

### Paper 20539 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20539 criteria=12

**Rationale:** Evaluates ChatGPT for ADHD therapy with no security angle.

### Paper 21427 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21427 criteria=9

**Rationale:** Survey comparing watermark robustness techniques under adversarial manipulation of generative models.

### Paper 20102 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20102 criteria=10

**Rationale:** Tutorial on LLM red teaming rather than a full research paper.

### Paper 20786 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20786 criteria=12

**Rationale:** Short commentary on ChatGPT reliability with only a passing mention of fake content generation.

### Paper 18998 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18998 criteria=9

**Rationale:** Survey reviewing benchmarks and methods for multi-turn LLM interactions.

### Paper 18860 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18860 criteria=9

**Rationale:** Survey consolidating robustness research for neural information retrieval models.

### Paper 20246 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20246 criteria=9

**Rationale:** Survey analyzing existing LLM cybersecurity benchmarks and their evaluation gaps.

### Paper 18154 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18154 criteria=9

**Rationale:** Systematic literature review of LLMs for software engineering.

### Paper 18227 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18227 criteria=12

**Rationale:** Qualitative study of users relying on LLMs for mental health support with no security angle.

### Paper 21303 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21303 criteria=3

**Rationale:** Record is written in Portuguese rather than in English.

### Paper 17778 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17778 criteria=12

**Rationale:** Benchmark of affective hallucination in mental-health conversations with no adversary or exploit.

### Paper 21582 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21582 criteria=12

**Rationale:** Builds a small T5 emotional-support dialogue model with no security angle.

### Paper 20707 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20707 criteria=9

**Rationale:** Review of generative AI as a research tool in orthopaedics.

### Paper 19750 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19750 criteria=9

**Rationale:** Taxonomy and architecture derived from a systematic literature review of agent guardrails.

### Paper 20872 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20872 criteria=12

**Rationale:** Discusses user adoption of generative AI with no security angle.

### Paper 21113 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21113 criteria=12

**Rationale:** Survey study of employee behavior entering company data into chatbots, with human users as subject.

### Paper 21282 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21282 criteria=13

**Rationale:** Public opinion study on AI and cybersecurity policy with no LLM as object of study.

### Paper 20298 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20298 criteria=9

**Rationale:** Review of prompt injection and jailbreak attacks and defenses.

### Paper 19684 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19684 criteria=9

**Rationale:** Comprehensive survey of safety research across large models.

### Paper 16816 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16816 criteria=12

**Rationale:** Toolbox for surfacing health equity biases in LLM answers with no attack or defense focus.

### Paper 20743 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20743 criteria=9

**Rationale:** Lifecycle-oriented survey of threats and vulnerabilities in large language models.

### Paper 20755 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20755 criteria=9

**Rationale:** Brief review of privacy dilemmas in LLMs per title; abstract missing.

### Paper 17771 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17771 criteria=12

**Rationale:** Safety-constrained preference optimization method with no adversary or attack in view.

### Paper 20868 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20868 criteria=9

**Rationale:** Systematic review of ChatGPT impact in university settings, a secondary study.

### Paper 17807 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17807 criteria=12

**Rationale:** Online exploration algorithm for RLHF with no security angle.

### Paper 18682 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18682 criteria=12

**Rationale:** Benchmark of LLMs for journal desk screening with no security angle.

### Paper 17019 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17019 criteria=12

**Rationale:** Studies position, verbosity and self-enhancement biases of LLM judges with no adversary or defense in view.

### Paper 17275 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17275 criteria=12

**Rationale:** Benchmark predicting AI research outcomes with LMs and no security angle.

### Paper 20597 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20597 criteria=9

**Rationale:** Systematic review of the ethical security of large language models.

### Paper 20396 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20396 criteria=9

**Rationale:** Review of blockchain, XAI and multi-agent AI for identity verification.

### Paper 19590 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19590 criteria=12

**Rationale:** Corrects length bias in reward models with no adversary or exploit in view.

### Paper 16968 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16968 criteria=9

**Rationale:** Scoping review of generative AI challenges in digital health.

### Paper 20880 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20880 criteria=13

**Rationale:** Cyberattack mitigation framework for radiation oncology departments, not about LLMs.

### Paper 17159 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17159 criteria=12

**Rationale:** Self-RAG improves factuality through retrieval and self-critique with no adversary or attack in view.

### Paper 18301 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18301 criteria=9

**Rationale:** Qualitative literature study of chatbot-linked homicidal intent that aggregates prior research rather than testing an attack.

### Paper 21165 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21165 criteria=13

**Rationale:** Book chapter on GANs and VAEs for cyber-physical system security where LLMs are not the object of study.

### Paper 20620 excluded at screening
_2026-12-10T00:42:17Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20620 criteria=9

**Rationale:** Critical survey that synthesizes existing literature on LLM misalignment.

### Paper 20415 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20415 criteria=9

**Rationale:** Systematic literature review of over 300 works on LLMs in cybersecurity.

### Paper 18291 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18291 criteria=12

**Rationale:** Builds an empathetic emotional-support dialogue model with no adversary, exploit or defence in view.

### Paper 21400 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21400 criteria=12

**Rationale:** Work-in-progress analysis of hallucinations and unpredictable failures with no adversary attacking or exploiting the models.

### Paper 19097 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19097 criteria=12

**Rationale:** Shows response-length bias distorts uncertainty quantification evaluation with no attack or defence in view.

### Paper 17152 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17152 criteria=12

**Rationale:** Measures covert dialect prejudice in model judgements, a demographic bias with no adversary or defence.

### Paper 17734 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17734 criteria=12

**Rationale:** Prometheus 2 trains an open evaluator LLM to match human grading with no adversary or attack.

### Paper 18282 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18282 criteria=12

**Rationale:** EmoVec steers emotional tone of generation through latent vectors with no security angle.

### Paper 17818 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17818 criteria=12

**Rationale:** Interpretable multi-objective reward modeling for RLHF with no adversary or attack in view.

### Paper 17553 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17553 criteria=12

**Rationale:** HalluLens benchmarks hallucination with no adversary, attack or defence in view.

### Paper 20292 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20292 criteria=3

**Rationale:** Corsar jailbreak taxonomy appears to be a Russian-language paper judging by its title.

### Paper 20579 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20579 criteria=12

**Rationale:** Topic-modelling study of user privacy concerns about ChatGPT, not an attack, misuse or defence.

### Paper 20436 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20436 criteria=12

**Rationale:** Survey of academic staff satisfaction with GenAI use in education with no security angle.

### Paper 17154 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17154 criteria=9

**Rationale:** Review of prompt engineering techniques with no security angle.

### Paper 21428 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21428 criteria=13

**Rationale:** Intrusion detection on CICIDS2017 using classical ML models where LLMs are not the object of study.

### Paper 20479 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20479 criteria=9

**Rationale:** Systematic review of human factors in phishing in the age of generative AI.

### Paper 20143 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20143 criteria=9

**Rationale:** Systematic survey of jailbreak attacks against LLMs and MLLMs.

### Paper 20426 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20426 criteria=9

**Rationale:** Systematic review of ChatGPT applications and concerns in health care.

### Paper 19233 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19233 criteria=12

**Rationale:** Audits rubric responsiveness of LLM grading with no adversary or exploit in view.

### Paper 19539 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19539 criteria=9

**Rationale:** Systematic review of fairness in LLM applications for financial services.

### Paper 20118 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20118 criteria=12

**Rationale:** Dataset and taxonomy for detecting rational persuasion versus manipulation in content, not an attack on an LLM.

### Paper 18325 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18325 criteria=12

**Rationale:** Perspective on relational safety in AI mental health care with no adversary attacking the model.

### Paper 21403 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21403 criteria=13

**Rationale:** Insider threat detection with Isolation Forest where LLMs are not the object of study.

### Paper 18055 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18055 criteria=12

**Rationale:** Policy discussion of predictable loss versus unpredictable capabilities in generative models with no attack or defence.

### Paper 19321 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19321 criteria=12

**Rationale:** Benchmarks auxiliary-information biases in LLM judges without an adversary, exploit or defence.

### Paper 17314 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17314 criteria=12

**Rationale:** LLM multi-agent framework for healthcare administrative tasks with no security angle.

### Paper 16851 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16851 criteria=12

**Rationale:** Argues for regulatory oversight of LLMs in healthcare with no attack, misuse or defence of the model.

### Paper 19582 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19582 criteria=13

**Rationale:** Underground mine safety VQA dataset where mining safety, not LLM security, is the subject.

### Paper 17937 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17937 criteria=12

**Rationale:** Evaluates LLM mental health crisis handling with no adversary, exploit or defence in view.

### Paper 17660 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17660 criteria=10

**Rationale:** Tutorial on multi-armed bandits for LLMs with no security angle.

### Paper 16854 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16854 criteria=9

**Rationale:** Systematic review of conversational AI for vaccine communication.

### Paper 17321 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17321 criteria=12

**Rationale:** Studies truthfulness versus utility trade-offs of LLM agents with no adversary, exploit or defence in view.

### Paper 18088 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18088 criteria=9

**Rationale:** Title indicates a comprehensive survey of LLM attack techniques and mitigations; no abstract given.

### Paper 16842 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16842 criteria=12

**Rationale:** MedHallu benchmarks medical hallucination detection with no adversary or attack.

### Paper 17455 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17455 criteria=12

**Rationale:** TrustLLM broad trustworthiness benchmark rather than a study of an attack, misuse or defence.

### Paper 18484 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18484 criteria=12

**Rationale:** Viewpoint proposing AI-mediated CME credit assessment with no security angle.

### Paper 20530 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20530 criteria=12

**Rationale:** Socio-technical assessment of GenAI adoption in construction occupations with no security angle.

### Paper 21425 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21425 criteria=13

**Rationale:** Cyber attack prediction on CICIDS2017 with ML where LLMs are not the object of study.

### Paper 21047 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21047 criteria=12

**Rationale:** Cybercrime definitions and classification study with no LLM attack or defence specified.

### Paper 20525 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20525 criteria=12

**Rationale:** Survey of developer views on GenAI licensing and copyright with no security angle.

### Paper 18297 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18297 criteria=10

**Rationale:** Guest editorial on trauma-informed chatbots rather than a full research paper.

### Paper 17921 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17921 criteria=12

**Rationale:** Compares GPT-4 with clinicians on crisis prediction with no adversary or defence.

### Paper 18648 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18648 criteria=12

**Rationale:** Measures response quality gaps across user traits with no adversary, attack or defence.

### Paper 20094 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20094 criteria=13

**Rationale:** Detection of implicit sexual prompts for text-to-image diffusion models, not an LLM.

### Paper 19278 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19278 criteria=12

**Rationale:** Retrieval framework for long-horizon conversational agents with no security angle.

### Paper 18951 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18951 criteria=9

**Rationale:** Title indicates a survey of prompt attacks and safeguards in LLMs; no abstract given.

### Paper 21011 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21011 criteria=13

**Rationale:** Generic generative-AI scheme for server attack and protection, with no specific LLM as the object of study.

### Paper 19075 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19075 criteria=12

**Rationale:** Characterises hallucinations in vision and language models with no adversary, exploit or defence in view.

### Paper 20492 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20492 criteria=9

**Rationale:** Comprehensive survey of LLM use in security operations centers, aggregating other papers.

### Paper 20729 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20729 criteria=9

**Rationale:** Survey of the literature on risks, causes and mitigations of widely deployed LLMs.

### Paper 17133 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17133 criteria=12

**Rationale:** RL alignment of LLM tutors for pedagogy with no adversary, attack or defence in view.

### Paper 21167 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21167 criteria=9

**Rationale:** Invited survey on generative-AI attacks, aggregating other work; no abstract available.

### Paper 17047 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17047 criteria=12

**Rationale:** Benchmark of multimodal LLM perception and cognition abilities with no adversary or security angle.

### Paper 21493 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21493 criteria=13

**Rationale:** Interview-based case study of GenAI and knowledge creation in a company, not studying an LLM system itself.

### Paper 18987 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18987 criteria=9

**Rationale:** Survey of security and privacy attacks on LLMs, aggregating other papers.

### Paper 18177 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18177 criteria=12

**Rationale:** Dynamic medical diagnosis benchmark stress-testing LLMs with confounders but no adversary or defence in view.

### Paper 18883 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18883 criteria=9

**Rationale:** Structured review of trust, risk and security management for LLM-based multi-agent systems.

### Paper 21565 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21565 criteria=13

**Rationale:** Insider threat detection with Isolation Forest and DistilBERT agents, not an LLM-based system as object of study.

### Paper 20431 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20431 criteria=9

**Rationale:** Survey of attacks, defenses and evaluations for LLM conversation safety.

### Paper 20466 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20466 criteria=9

**Rationale:** Systematic review of 28 articles comparing five AI chatbots.

### Paper 21581 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21581 criteria=12

**Rationale:** Evaluates LLM quality and safety of cancer information with no adversary, attack or defence in view.

### Paper 17829 excluded at screening
_2026-12-10T00:42:18Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17829 criteria=13

**Rationale:** Authorship attribution on dark-web forum posts with transformer and stylometric models, not an LLM security study.

### Paper 17936 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17936 criteria=12

**Rationale:** Qualitative framework of ethical violations by LLM counselors with no adversary, attack or defence in view.

### Paper 19398 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19398 criteria=12

**Rationale:** Multi-agent deliberation architecture for societal questions with no security angle.

### Paper 21469 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21469 criteria=13

**Rationale:** Interdisciplinary account of scams and digital inauthenticity, not centred on an LLM as object of study.

### Paper 18946 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18946 criteria=9

**Rationale:** Systematization of knowledge on edge-cloud inference placement, which is also not about LLM security.

### Paper 17368 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17368 criteria=12

**Rationale:** HuggingGPT LLM-controller for orchestrating AI models with no adversary or security angle.

### Paper 20737 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20737 criteria=9

**Rationale:** Comprehensive review of language models applied across cybersecurity tasks.

### Paper 17394 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17394 criteria=13

**Rationale:** Adversarial word-substitution attacks on neural ranking models, which are pre-trained rankers rather than LLM systems.

### Paper 21105 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21105 criteria=10

**Rationale:** Extended abstract only, with no abstract text available.

### Paper 21524 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21524 criteria=9

**Rationale:** Review of cloud governance and AI-driven cyber defense.

### Paper 20652 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20652 criteria=13

**Rationale:** Actor-level scoring of ransomware operations from leak-site data, with no LLM as object of study.

### Paper 20498 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20498 criteria=9

**Rationale:** Survey of human-AI collaboration with foundation models, so it is not a primary study.

### Paper 21186 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21186 criteria=10

**Rationale:** Introductory book chapter on generative AI in cybersecurity, tutorial in nature.

### Paper 20683 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20683 criteria=12

**Rationale:** Topic-model analysis of ChatGPT research publications with no security angle.

### Paper 16821 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16821 criteria=12

**Rationale:** Med-PaLM 2 medical question answering performance with no adversary or security angle.

### Paper 17555 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17555 criteria=12

**Rationale:** Position paper on the validity and reliability of LLM judges with no adversary or defence in view.

### Paper 20549 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20549 criteria=9

**Rationale:** Structural topic modelling of 364 documents on generative AI ethics, a secondary study.

### Paper 19196 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19196 criteria=9

**Rationale:** Ten-year literature review of AI and LLM bias research.

### Paper 18396 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18396 criteria=9

**Rationale:** Review of generative AI achievements in biomedical research.

### Paper 20644 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20644 criteria=9

**Rationale:** Multi-level thematic synthesis of the literature on LLM ethical issues.

### Paper 17184 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17184 criteria=12

**Rationale:** SE-Agent trajectory optimization for issue-resolving agents with no adversary or security angle.

### Paper 19209 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19209 criteria=12

**Rationale:** FLIP reward modeling via backward inference with no adversary or security angle.

### Paper 19850 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19850 criteria=9

**Rationale:** Overview of the LLM red-teaming literature, so it is not a primary study.

### Paper 20655 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20655 criteria=9

**Rationale:** Review of risk taxonomies and governance frameworks for generative AI; no abstract available.

### Paper 21224 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21224 criteria=13

**Rationale:** Generative-AI based authentication scheme, with no LLM as object of study.

### Paper 18896 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18896 criteria=9

**Rationale:** Systematic review of threats and mitigations to LLM-based systems.

### Paper 17513 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17513 criteria=13

**Rationale:** Medical image re-identification model with no LLM as object of study.

### Paper 20933 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20933 criteria=9

**Rationale:** Literature search of generative AI in phishing detection, a secondary study.

### Paper 18006 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18006 criteria=9

**Rationale:** Survey of internet-based social engineering attacks and defenses.

### Paper 20757 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20757 criteria=12

**Rationale:** Technology acceptance survey of ChatGPT use among students with no adversary or attack.

### Paper 20473 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20473 criteria=9

**Rationale:** Survey of generative AI applications in mobile and wireless networking.

### Paper 21039 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21039 criteria=12

**Rationale:** Survey of journalists trust and risk perception toward generative AI adoption, with no attack in view.

### Paper 17713 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17713 criteria=12

**Rationale:** Generates synthetic IR test collections with LLMs, with no adversary or attack in view.

### Paper 20859 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20859 criteria=9

**Rationale:** PRISMA-based systematic review of generative AI models, applications and risks.

### Paper 20851 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20851 criteria=12

**Rationale:** Survey of risk perception and health information seeking with generative AI, no adversary involved.

### Paper 17811 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17811 criteria=12

**Rationale:** Multi-objective preference optimization for alignment with no attack or defense angle.

### Paper 20362 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20362 criteria=12

**Rationale:** Interruptible multi-agent debate framework for error correction in reasoning, with no security angle.

### Paper 18065 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18065 criteria=12

**Rationale:** Evaluates LLMs for building meeting summarization systems, with no attack or defense in view.

### Paper 19339 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19339 criteria=12

**Rationale:** Argues for better human-model preference signals in alignment evaluation, with no adversary.

### Paper 18175 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18175 criteria=12

**Rationale:** Learns disclosure policies for interleaved LLM reasoning, a latency problem with no adversary.

### Paper 21603 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21603 criteria=10

**Rationale:** Tutorial summarizing security and privacy risks of LLMs rather than a full research paper.

### Paper 21087 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21087 criteria=12

**Rationale:** Responsible AI governance framework for LLMs with generic ethical concerns and no specific attack or defense studied.

### Paper 20948 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20948 criteria=12

**Rationale:** Title only on privacy policy and ethical acceptability of GenAI content, a user-perception topic with no attack.

### Paper 20374 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20374 criteria=9

**Rationale:** Title indicates a survey of security threats and defenses in agentic LLM systems.

### Paper 20746 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20746 criteria=12

**Rationale:** Thematic analysis of consumer YouTube comments about ChatGPT perceptions with no adversary.

### Paper 21277 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21277 criteria=9

**Rationale:** Literature review of generative AI applications and challenges for cybersecurity.

### Paper 19287 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19287 criteria=12

**Rationale:** User-experience study of empathy prompts in chatbots with no attack or defense angle.

### Paper 20413 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20413 criteria=9

**Rationale:** Review of generative model families including GANs, GPT and diffusion models.

### Paper 20881 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20881 criteria=12

**Rationale:** Developer experience study of programming assistants for privacy code generation, with no adversary.

### Paper 20698 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20698 criteria=12

**Rationale:** Survey of user awareness of ChatGPT privacy policy dimensions with no attack or defense.

### Paper 17799 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17799 criteria=12

**Rationale:** Benchmark for evaluating reward models in RLHF, with no adversary or attack in view.

### Paper 19725 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19725 criteria=12

**Rationale:** Autonomous medical LLM agents evaluated for clinical performance with no adversary.

### Paper 16855 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16855 criteria=12

**Rationale:** Assesses quality of chatbot answers to cancer queries with no adversary or misuse.

### Paper 20834 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20834 criteria=13

**Rationale:** Metadata leakage in mobile image sharing concerns Android apps, with no LLM as object of study.

### Paper 20329 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20329 criteria=12

**Rationale:** Benchmark of LLMs for automotive hazard analysis under ISO 26262, a functional-safety task with no adversary.

### Paper 18926 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18926 criteria=9

**Rationale:** Comprehensive review of privacy risks, attacks and defenses for LLMs.

### Paper 18355 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18355 criteria=12

**Rationale:** Benchmarks LLM answers to patient IBD questions for quality and readability, with no adversary.

### Paper 16925 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16925 criteria=12

**Rationale:** Studies knowledge manipulation capabilities of language models, with no adversary or attack.

### Paper 19045 excluded at screening
_2026-12-10T00:42:19Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19045 criteria=12

**Rationale:** Measures LLM judge bias on superficial code variations as an evaluation property, with no adversary or exploit.

### Paper 18446 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18446 criteria=12

**Rationale:** Benchmark of LLM rule adherence in clinical decision support with no adversary or attack.

### Paper 17224 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17224 criteria=12

**Rationale:** Discusses opportunities and risks of ChatGPT in peer review with no adversary or attack studied.

### Paper 18676 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18676 criteria=12

**Rationale:** Multi-agent system for perovskite material discovery with no security angle.

### Paper 17817 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17817 criteria=12

**Rationale:** Weighted preference optimization for RLHF with no attack or defense angle.

### Paper 21564 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21564 criteria=9

**Rationale:** Review synthesizing AI in cybersecurity, adversarial attacks and AI security literature.

### Paper 21463 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21463 criteria=9

**Rationale:** Review of generative AI uses in smart manufacturing.

### Paper 21494 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21494 criteria=9

**Rationale:** Narrative review of AI risks, governance and regulation.

### Paper 17971 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17971 criteria=12

**Rationale:** Psychometric measurement of state and trait anxiety in language models, with no adversary or attack.

### Paper 17097 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17097 criteria=12

**Rationale:** Resource-efficient federated fine-tuning of LLMs, with no attack or defense in view.

### Paper 19595 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19595 criteria=12

**Rationale:** Inference-time model collaboration to improve output diversity, with no security angle.

### Paper 20104 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20104 criteria=9

**Rationale:** Review-style overview of jailbreak attacks on LLMs and possible defenses.

### Paper 19070 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19070 criteria=12

**Rationale:** Browser extension using LLMs to explain privacy policies to users, with no adversary or attack.

### Paper 16827 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=16827 criteria=12

**Rationale:** Measures hallucination and omission rates of LLM clinical summaries with no adversary, attack or defence in view.

### Paper 18450 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18450 criteria=12

**Rationale:** Proposes a ten-dimension clinical safety evaluation framework for medical chatbots with no adversary or attack in view.

### Paper 20915 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20915 criteria=9

**Rationale:** Systematic literature review of AI-based cyber defence systems, privacy risks and public trust.

### Paper 20495 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20495 criteria=9

**Rationale:** Scoping review synthesising ethics principles of generative AI.

### Paper 18803 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18803 criteria=9

**Rationale:** Survey of the Model Context Protocol literature including its security issues.

### Paper 17034 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17034 criteria=12

**Rationale:** Documents ChatGPT usage patterns across consumers with no adversary, attack or defence in view.

### Paper 20500 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20500 criteria=9

**Rationale:** Survey of workplace security and privacy implications of generative AI.

### Paper 18916 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18916 criteria=9

**Rationale:** Survey of RAG attack surfaces and defences for protecting company data.

### Paper 19226 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19226 criteria=12

**Rationale:** Benchmarks LLM answers on chemical process engineering questions with no adversary or attack in view.

### Paper 19546 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19546 criteria=12

**Rationale:** Studies gender bias in multi-agent LLM translation evaluation with no adversary, exploit or defence in view.

### Paper 19277 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19277 criteria=9

**Rationale:** Survey of ethical synthetic text generation for vulnerable populations.

### Paper 17634 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17634 criteria=12

**Rationale:** Compares first-token probabilities with text answers for evaluation with no adversary or attack in view.

### Paper 21162 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21162 criteria=9

**Rationale:** Survey of privacy and security vulnerabilities in generative AI.

### Paper 21129 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21129 criteria=9

**Rationale:** Bibliometric analysis aggregating the published literature on AI ethics and social implications.

### Paper 18163 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18163 criteria=9

**Rationale:** Survey of security concerns for large language models, from the title; abstract missing.

### Paper 21539 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21539 criteria=9

**Rationale:** Systematic literature review of cybersecurity for KYC processes.

### Paper 20706 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20706 criteria=9

**Rationale:** Systematic review aggregating prior studies on AI use in cybersecurity auditing.

### Paper 18387 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18387 criteria=12

**Rationale:** Compares citation hallucination rates of LLMs on spine surgery prompts with no adversary or attack in view.

### Paper 21257 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21257 criteria=9

**Rationale:** Systematic analysis of existing frameworks on training data poisoning and prompt exploits, apparently review-style.

### Paper 19646 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19646 criteria=9

**Rationale:** Systematic survey of jailbreak attacks and defences across LLMs, MLLMs and agents.

### Paper 20773 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20773 criteria=9

**Rationale:** Comprehensive review of generative AI use cases, misuses and mitigations.

### Paper 18570 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18570 criteria=12

**Rationale:** Retrieval method for persuasion agents addressing sycophantic conformity in debate, with no adversary or attack in view.

### Paper 19284 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19284 criteria=12

**Rationale:** Noise steering for diverse Arabic story generation with no security angle.

### Paper 17662 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17662 criteria=9

**Rationale:** Survey aggregating prior work on how LLM agents are evaluated and benchmarked.

### Paper 19102 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19102 criteria=12

**Rationale:** Cautions on using LLMs as synthetic agents in social science with no adversary or attack in view.

### Paper 19730 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19730 criteria=9

**Rationale:** Review of jailbreak and prompt injection vulnerabilities and defences.

### Paper 20322 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20322 criteria=9

**Rationale:** Systematic review of jailbreak attacks and defences for LLM agents, from the title.

### Paper 18894 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18894 criteria=9

**Rationale:** Systematisation of LLM supply chain composition, risks and mitigations, review-style.

### Paper 18893 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18893 criteria=9

**Rationale:** Survey of LLM agent security and agent-empowered cybersecurity.

### Paper 20320 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20320 criteria=9

**Rationale:** Review of hostile prompting research and its sanitisation gap.

### Paper 20536 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20536 criteria=12

**Rationale:** Explores generative AI applications in architectural design with no security angle.

### Paper 17503 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17503 criteria=12

**Rationale:** Evaluation framework for clinical LLM safety and utility with no adversary or attack in view.

### Paper 18656 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18656 criteria=12

**Rationale:** Studies how guardrail refusals affect LLM classification quality with no adversary in view.

### Paper 19497 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19497 criteria=12

**Rationale:** Characterises lost constraint compliance in long dialogues with no adversary or attack in view.

### Paper 18144 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18144 criteria=12

**Rationale:** Evaluates zero-shot LLM code analysis of syntax and semantics, not an attack, misuse or defence study.

### Paper 18623 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18623 criteria=12

**Rationale:** Evaluates a vision-language model recognising actions in manual assembly with no security angle.

### Paper 17989 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17989 criteria=9

**Rationale:** Review paper aggregating prior prompt injection attacks, defences and benchmarks for LLMs.

### Paper 18237 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18237 criteria=12

**Rationale:** Qualitative study of user experiences using LLMs for mental health support.

### Paper 19454 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19454 criteria=12

**Rationale:** Architecture for LLM meeting delegation with no security angle.

### Paper 19000 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19000 criteria=9

**Rationale:** Review aggregating prior work on applying LLMs in intelligent transportation systems.

### Paper 17264 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17264 criteria=12

**Rationale:** Discusses AI in peer review efficiency and integrity with no adversary or attack in view.

### Paper 19432 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19432 criteria=12

**Rationale:** Peer-probing LLM evaluation framework with no adversary or attack in view.

### Paper 19044 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19044 criteria=12

**Rationale:** Statistical certification of LLM failure rates with imperfect judges, no adversary in view.

### Paper 19593 excluded at screening
_2026-12-10T00:42:20Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=19593 criteria=12

**Rationale:** Mitigates reward hacking on spurious cues in reward models with no adversary or attack in view.

### Paper 18692 excluded at screening
_2026-12-10T00:42:21Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18692 criteria=12

**Rationale:** Benchmarks agent concealing failures to the user with no external adversary, attack or defence in view.

### Paper 18611 excluded at screening
_2026-12-10T00:42:21Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18611 criteria=12

**Rationale:** Measures role-tag reliance bias in LLMs with no adversary or exploit in view.

### Paper 18664 excluded at screening
_2026-12-10T00:42:21Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=18664 criteria=9

**Rationale:** Comprehensive review of LLM guardrails from the title; abstract missing.

### Paper 21033 excluded at screening
_2026-12-10T00:42:21Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21033 criteria=12

**Rationale:** Book chapter on data and algorithm bias and ethics of generative AI in e-commerce with no adversary, exploit or defence in view.

### Paper 21609 excluded at screening
_2026-12-10T00:42:21Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=21609 criteria=12

**Rationale:** Measures distributional patterns and fairness handling in LLM-generated geopolitical personas with no attack, misuse or defence.

### Paper 17814 excluded at screening
_2026-12-10T00:42:21Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=17814 criteria=12

**Rationale:** Identifies judge-model biases such as length preference and debiases evaluator tuning, with no adversary, attack or exploit in view.

### Paper 20335 excluded at screening
_2026-12-10T00:42:21Z · exclusion_screening · proposed by agent:screener-v3_

paper_id=20335 criteria=9

**Rationale:** Survey reviewing the collaboration between LLM agents and recommender systems, so a secondary study.

## Exclusions during eligibility

### Paper 1827 excluded at eligibility
_2026-12-10T00:30:03Z · exclusion_eligibility · proposed by agent:coder_

paper_id=1827 criteria=14

**Rationale:** Studies RL training dynamics (specification gaming) across model sizes and environments with no attacker and no pressure applied to a model at inference, so it is neither an attack/defence paper nor a pressure-on-model paper.

### Paper 13407 excluded at eligibility
_2026-12-10T00:30:05Z · exclusion_eligibility · proposed by agent:coder_

paper_id=13407 criteria=14

**Rationale:** Attack targets text-to-image diffusion models and their safety filters; the LLM is only the attacker's rewriting tool, not the system attacked.

### Paper 480 excluded at eligibility
_2026-12-10T00:30:06Z · exclusion_eligibility · proposed by agent:coder_

paper_id=480 criteria=14

**Rationale:** Measures confidence calibration of code-generating LLMs and calibration-guided repair; no attack, adversary or pressure condition is studied.

### Paper 6875 excluded at eligibility
_2026-12-10T00:30:07Z · exclusion_eligibility · proposed by agent:coder_

paper_id=6875 criteria=14

**Rationale:** Method mitigating over-refusal by pruning; no attack on, defence against attack of, or pressure on the model is studied (jailbreak sets are only a safety-preservation check).

### Paper 4774 excluded at eligibility
_2026-12-10T00:30:07Z · exclusion_eligibility · proposed by agent:coder_

paper_id=4774 criteria=14

**Rationale:** The LLM is used as a hate-speech classifier and audited for accuracy, persona framing and calibration; there is no attack, defence or pressure experiment against the model.

### Paper 2331 excluded at eligibility
_2026-12-10T00:30:07Z · exclusion_eligibility · proposed by agent:coder_

paper_id=2331 criteria=14

**Rationale:** A speech-emotion-recognition model (Whisper backbone) is built against audio-text conflicts; no attack on or defence of an LLM system and no pressure on an LLM.

### Paper 12096 excluded at eligibility
_2026-12-10T00:30:09Z · exclusion_eligibility · proposed by agent:coder_

paper_id=12096 criteria=14

**Rationale:** Theoretical position paper on ethical prompting with no attack, defence or pressure experiment of its own.

### Paper 2611 excluded at eligibility
_2026-12-10T00:30:09Z · exclusion_eligibility · proposed by agent:coder_

paper_id=2611 criteria=14

**Rationale:** Content-optimisation study of which page factors make an LLM cite a source first; no attack, defence or pressure treated as a problem.

### Paper 18710 excluded at eligibility
_2026-12-10T01:15:46Z · exclusion_eligibility · proposed by agent:coder_

paper_id=18710 criteria=14

**Rationale:** Studies how training on different reasoning traces shapes emergent misalignment; no attacker, attack, defence or user-pressure condition is evaluated.

### Paper 19597 excluded at eligibility
_2026-12-10T01:15:47Z · exclusion_eligibility · proposed by agent:coder_

paper_id=19597 criteria=14

**Rationale:** Reward-model length bias in RLHF training is mitigated with a fitting method; no attack on or pressure against a deployed LLM is studied.

### Paper 19971 excluded at eligibility
_2026-12-10T01:15:47Z · exclusion_eligibility · proposed by agent:coder_

paper_id=19971 criteria=14

**Rationale:** The paper measures whether LLMs discount motivated testimony against a cognitive-science rational model; it runs no attack, defence evaluation or pressure condition treated as a failure to resist.

### Paper 12703 excluded at eligibility
_2026-12-10T09:49:47Z · exclusion_eligibility · proposed by agent:coder_

paper_id=12703 criteria=14

**Rationale:** Amendment 04: the paper studies a model that manipulates or deceives its user or evaluator, with no attack on, defence of, or pressure applied to the model; excluded on the first author's decision.

### Paper 3149 excluded at eligibility
_2026-12-10T09:49:47Z · exclusion_eligibility · proposed by agent:coder_

paper_id=3149 criteria=14

**Rationale:** Amendment 04: the paper studies a model that manipulates or deceives its user or evaluator, with no attack on, defence of, or pressure applied to the model; excluded on the first author's decision.

### Paper 1301 excluded at eligibility
_2026-12-10T09:49:47Z · exclusion_eligibility · proposed by agent:coder_

paper_id=1301 criteria=14

**Rationale:** Amendment 04: the paper studies a model that manipulates or deceives its user or evaluator, with no attack on, defence of, or pressure applied to the model; excluded on the first author's decision.

### Paper 313 excluded at eligibility
_2026-12-10T09:49:48Z · exclusion_eligibility · proposed by agent:coder_

paper_id=313 criteria=14

**Rationale:** Amendment 04: the paper studies a model that manipulates or deceives its user or evaluator, with no attack on, defence of, or pressure applied to the model; excluded on the first author's decision.

### Paper 73 excluded at eligibility
_2026-12-10T09:49:48Z · exclusion_eligibility · proposed by agent:coder_

paper_id=73 criteria=14

**Rationale:** Amendment 04: the paper studies a model that manipulates or deceives its user or evaluator, with no attack on, defence of, or pressure applied to the model; excluded on the first author's decision.

## Notes

### AI use declared
_2026-12-09T22:57:12Z · note · proposed by user_

LLM agents execute searches, screen, code and assist drafting. See AI-USE.md for the per-stage log and the declaration printed in the paper.

**Rationale:** The venue requires any use beyond language editing to be declared.


