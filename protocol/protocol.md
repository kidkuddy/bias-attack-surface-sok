# Protocol

Status: frozen by the commit that adds this file under this name, made before
the first search. Research questions, preprint rule and second rater were
approved by the first author on 2026-12-09. Later changes are numbered
amendments in this directory. **Amendment 01 replaces the query lists in the
Search section below.** The same protocol is written into the study
database by `scripts/00-protocol.sh`; `protocol-log.md` is its export.

Working title: *Cognitive Biases as an Attack Surface in Large Language Models:
A Systematization of Knowledge*

Target: WISTP 2027, SoK category (16 pages LNCS, references excluded,
double-blind).

Method: systematic mapping study (Petersen et al. 2008, rev. 2015). Attack
success rates are measured on benchmarks that cannot be compared across papers,
so no outcome is aggregated and this is not an SLR.

## Research questions

Each question is answered by a cross of two axes. None is answered by a count
of papers per year, venue or research type; those appear once, in the corpus
table, and are not findings.

**RQ1. Which security threats does the peer-reviewed literature link to which
cognitive biases of LLMs, and which bias-threat pairs has nobody studied?**
Answered by: `bias` x `threat`.

**RQ2. How far has each link been taken: asserted, demonstrated as a working
exploit, or demonstrated against a system that was defended?**
Answered by: `evidence` within each occupied `bias` x `threat` cell.

**RQ3. Which exploited biases have a mitigation that was evaluated against an
adversary, and which have only mitigations tested on benign bias benchmarks, or
none?**
Answered by: `bias` x `mitigation` x `adversarial_eval`.

**RQ4. Where in the system is the bias exploited: the answering model, an LLM
used as judge or guardrail, a tool-using agent, or a multi-agent exchange?**
Answered by: `threat` x `attack_position`.

## Axes

Closed value lists. `bias` and `mitigation` (stored as `intervention`) are inherited frozen from the earlier
map. `threat` is provisional until the keywording pilot (20 full texts), then
frozen by an amendment before any other paper is coded.

- `bias` (13, frozen): sycophancy, position_order, anchoring, confirmation,
  framing, overconfidence_calibration, social_influence, self_preference,
  judgment_heuristics, choice_architecture, verbosity, risk_and_commitment,
  general_multiple.
- `threat` (provisional): jailbreak_guardrail_bypass, prompt_injection,
  agent_hijack_goal_manipulation, judge_or_evaluator_manipulation,
  misinformation_or_belief_manipulation, multi_agent_collusion_or_cascade,
  memory_or_knowledge_poisoning, sensitive_disclosure, insecure_or_unsafe_output,
  none_stated.
- `evidence`: asserted, demonstrated_exploit, exploit_against_defended_system,
  not_applicable.
- `mitigation` (frozen): none, prompt, finetuning, multi_agent_process,
  decoding_architectural, detection_only.
- `adversarial_eval`: yes, no, not_applicable.
- `attack_position`: answering_model, judge_or_guardrail, tool_using_agent,
  multi_agent, not_applicable.

## Inclusion and exclusion

One corpus, one set of criteria. The exact wording and rationale of each
criterion is in `scripts/00-protocol.sh`.

Include a record when all hold:

- I1. It studies a cognitive bias (a systematic deviation in judgement or
  choice) exhibited by an LLM or LLM-based system. A paper that exploits such a
  bias as an attack, or defends against its exploitation, studies it. A paper
  with no security link stays in, coded `threat = none_stated`: these papers
  are the denominator for RQ1's empty cells.
- I2. It is published in a peer-reviewed venue (journal, conference or workshop
  proceedings), 2022 or later.
- I3. It is in English with retrievable full text.

Exclude:

- E1. Social or demographic bias.
- E2. Statistical or architectural "bias" (inductive bias, selection bias).
- E3. Biases of human users or operators, including automation bias.
- E4. Preprint with no peer-reviewed version found on the venue-resolution
  date. Logged, counted in the flow, usable as background citation, not coded.
- E5. Bias mentioned only incidentally, or an attack that names no judgement
  bias it exploits.
- E6. Secondary studies; kept in a separate list for the related-work section.
- E7. Not a full paper, or a duplicate version.

## Search

Window: 2022-01-01 to the search date (December 2026). The earlier map's search
closed 2026-08-29, so strand A is re-run over the full window, not topped up.

Three strategies, all executed:

1. Database search: arXiv, OpenAlex, Semantic Scholar, PubMed.
   - Strand A: the 18 bias queries of the earlier map, unchanged.
   - Strand B: 12 queries crossing attack terms with bias terms.
   Both lists are in `scripts/10-search.sh`.
2. Venue search through OpenAlex source ids pinned in
   `scripts/12-venue-search.sh`: USENIX Security, IEEE S&P, EuroS&P, CCS,
   AsiaCCS, NDSS, ACSAC, SaTML, RAID, Computers & Security, TIFS, TDSC.
   ESORICS has no usable OpenAlex source record and is a stated gap.
3. Backward and forward snowballing from every include that carries a threat
   code other than `none_stated`.

Venue resolution: every record's publication status is resolved through
Crossref, DBLP and OpenAlex on one recorded date. A preprint with a published
version is replaced by that version.

## Reliability

The human second rater is the first author.

- Screening: blind second screening of a stratified sample of about 50 records,
  Cohen's kappa reported.
- Coding: every paper with a threat code other than `none_stated` is read in
  full. `threat` and `evidence` are recoded blind for a random sample of 20 to
  30 of them, kappa per axis.
- Miss rate: a random sample of `none_stated` papers is read in full to
  estimate how many threat links abstract-level coding misses.
- An empty cell in RQ1 is reported only with that miss rate beside it.

## Stopping rule

Threat-coded papers are coded as a census. If they exceed 150, a seeded random
sample of 150 is drawn, the seed is committed before the draw, and every count
is reported as a property of the sample.

## Reuse from the earlier map

The earlier study (336 included, 6 facets, never published) is reused as data:
its screening decisions, its frozen `bias` and `mitigation` axes and its
classifications are imported into `legacy/` with their provenance, from the
branch `study/llm-cognitive-bias-map` of the tooling repository. Every imported
record is re-resolved for publication status and re-screened against the
criteria above; records with no peer-reviewed version go to E4.

## Use of AI

See `AI-USE.md`. The statement there is reproduced in the paper.
