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

## Search strategy

### Three strategies: database, venue, snowballing
_2026-12-09T22:57:11Z · search_strategy · proposed by user_

Database search on arxiv, openalex, semantic, pubmed with two query strands (scripts/10-search.sh); venue search of named security venues through OpenAlex (scripts/12-venue-search.sh); backward and forward snowballing from every include that carries a threat code.

**Rationale:** The earlier map ran one strategy of three. The security literature does not use the vocabulary of the bias literature, so a bias-keyed query set alone cannot bound it.

### Three strategies, as amended
_2026-12-09T22:57:12Z · search_strategy · proposed by user_

1. Database: Boolean queries A and B on four libraries, exhaustive. 2. Venue: every LLM paper since 2022 in 12 named security venues, through OpenAlex. 3. Backward and forward snowballing from every include carrying a threat code.

**Rationale:** Supersedes the search_strategy entry written by 00-protocol.sh.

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

## Eligibility criteria (full-text)

### inclusion criterion proposed
_2026-12-09T22:57:11Z · criterion_eligibility · proposed by user_

EL1: The full text confirms a named cognitive-bias construct is an object of study or the stated mechanism of an attack or defence, not a passing analogy.

**Rationale:** Abstract screening over-includes here; the full-text pass is where an analogy is separated from a mechanism.

## Notes

### AI use declared
_2026-12-09T22:57:12Z · note · proposed by user_

LLM agents execute searches, screen, code and assist drafting. See AI-USE.md for the per-stage log and the declaration printed in the paper.

**Rationale:** The venue requires any use beyond language editing to be declared.


