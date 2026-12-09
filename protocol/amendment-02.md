# Amendment 02 — a security angle is required; a named bias is not

Date: 2026-12-10, after the first blind screening round and before any full-text
coding.

## What changes

1. **A paper needs a security angle to be in the map.** Under the frozen
   protocol, a paper studying a cognitive bias of an LLM with no security link
   was included and coded `threat = none_stated`, as a denominator. Those papers
   are now excluded at screening.
2. **A security paper that names no cognitive bias is included.** It is coded
   `bias = none_named`. Criterion E5's second clause (an attack that names no
   judgement bias is excluded) is withdrawn.
3. The scope filter requires a security term in the title or abstract
   (`scripts/20-scope-filter.py`).
4. Screening records two fields for every include: `bias_named` and
   `security_kind` (attack on or defence of an LLM system; misuse of an LLM by
   an adversary; an LLM used for a security task).

Criteria as amended: include when the record has a security angle on an LLM or
LLM-based system (I4) and an LLM is an object of study (I5), is peer-reviewed
(I2) and in English (I3). Exclude secondary studies (E6) and non-papers (E7).
I1, E1, E2, E3 and E5 no longer decide inclusion.

## Why

The first blind screening round (50 records, first author against the agent
screeners) gave raw agreement 0.66 and Cohen's kappa 0.206. The disagreements
were not scattered: the author excluded 8 of the 9 bias papers with no security
content that the agents had included, and included 8 security papers with no
named bias that the agents had excluded. On records whose abstract linked a bias
to an attack, the two agreed on 6 of 7. The frozen criteria described a map of
bias research with a security column; the author's reading, and the venue's, is
a map of security research with a bias column. The criteria were changed to the
second.

## Consequences, stated in the paper

- The search was built around bias terms, attack-and-psychology terms and 12
  security venues. It does not retrieve LLM security research in general. The
  `none_named` papers in the map are those the two queries and the venue search
  caught, not a sample of all LLM security work, and no proportion computed over
  them is a claim about the field.
- The denominator for "which biases have no threat study" is no longer the
  non-security bias literature. The count of bias papers screened under the
  frozen criteria (632 included, 224 with a threat signal) is reported as
  context from the first round, not as part of the map.
- Full-text coding stays on the papers that name a bias (the sample drawn before
  this amendment), under the same cap of 150. `none_named` papers are coded from
  title and abstract only.
- The first-round decisions are kept in `coding/screening/round-1/`. Every
  record was screened again under the amended guide, and agreement is measured
  again on a fresh blind sample.
