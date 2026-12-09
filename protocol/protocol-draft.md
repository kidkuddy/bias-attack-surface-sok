# Protocol (DRAFT, not frozen)

Status: draft. No search has run. This file is frozen by a commit before the
first search, and that commit hash is recorded in the README.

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

Closed value lists. `bias`, `mitigation` are inherited frozen from the earlier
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
- `evidence`: asserted, demonstrated_exploit, exploit_against_defended_system.
- `mitigation` (frozen): none, prompt, finetuning, multi_agent_process,
  decoding_architectural, detection_only.
- `adversarial_eval`: yes, no, not_applicable.
- `attack_position`: answering_model, judge_or_guardrail, tool_using_agent,
  multi_agent, not_applicable.

## Inclusion and exclusion

Include a record when all hold:

- I1. It concerns a cognitive bias (a systematic deviation in judgement or
  choice) exhibited by an LLM or LLM-based system.
- I2. It links that bias to a security or safety threat: it exploits the bias,
  defends against its exploitation, or measures it in an adversarial setting.
  (Strand A, the earlier bias corpus, is kept without I2 and coded
  `none_stated`; it is the denominator for RQ1's empty cells.)
- I3. It is published in a peer-reviewed venue: journal, conference or workshop
  proceedings.

Exclude:

- E1. Social or demographic bias (gender, race, political leaning).
- E2. Biases of human users or operators, including automation bias. The object
  is the model's bias.
- E3. Preprint with no peer-reviewed version found on the venue-resolution date.
  These are logged, counted in the flow, and may be cited as background, but
  are not coded and do not enter any matrix.
- E4. Secondary studies; kept in a separate list for the related-work section.
- E5. Not in English, or full text not retrievable.

## Search

Window: 2022-01-01 to the search date (December 2026). The earlier map's search
closed 2026-08-29, so strand A is re-run over the full window, not topped up.

Three strategies, all executed:

1. Database search: arXiv, OpenAlex, Semantic Scholar, PubMed.
   - Strand A: the 18 bias queries of the earlier map, unchanged.
   - Strand B: attack terms crossed with bias terms (queries fixed in
     `10-search.sh` before the run).
2. Venue search: named security venues (USENIX Security, IEEE S&P, CCS, NDSS,
   ACSAC, RAID, ESORICS, AsiaCCS, SaTML) and NLP/ML venues' security tracks.
3. Backward and forward snowballing from every strand B include.

Venue resolution: every record's publication status is resolved through
Crossref, DBLP and OpenAlex on one recorded date. A preprint with a published
version is replaced by that version.

## Reliability

- Screening: blind second screening of a stratified sample by a human rater,
  Cohen's kappa reported.
- Coding: every strand B paper is read in full. The `threat` and `evidence`
  codes of a random sample are recoded blind by a human rater, kappa per axis.
- Empty cells in RQ1 are published only for bias-threat pairs where the
  full-text pass found nothing.

## Stopping rule

Strand B is expected to be small and is coded as a census. If strand B exceeds
150 eligible papers, a seeded random sample of 150 is drawn, the seed is
committed before the draw, and every count is reported as a property of the
sample.

## Reuse from the earlier map

The earlier study (336 included, 6 facets, never published) is reused as data:
its screening decisions, its frozen `bias` and `mitigation` axes and its
classifications are imported into `legacy/` with their provenance, from the
branch `study/llm-cognitive-bias-map` of the tooling repository. Records that
fail I3 are moved to the E3 list.

## Use of AI

See `AI-USE.md`. The statement there is reproduced in the paper.
