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

## Notes

### AI use declared
_2026-12-09T22:57:12Z · note · proposed by user_

LLM agents execute searches, screen, code and assist drafting. See AI-USE.md for the per-stage log and the declaration printed in the paper.

**Rationale:** The venue requires any use beyond language editing to be declared.


