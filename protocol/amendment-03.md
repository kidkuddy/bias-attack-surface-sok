# Amendment 03 — the classification scheme is frozen

Date: 2026-12-10, after the keywording pilot (20 full texts,
`coding/coding/pilot/`) and before any other paper was coded. Approved by the
first author the same day.

## Axes as frozen

**`threat`** (7), derived from the threat phrases the pilot papers use:

| value | covers |
|---|---|
| `jailbreak_safety_bypass` | getting a model to produce content or actions its safety training or policy forbids |
| `prompt_injection_agent_hijack` | instructions smuggled through data, tools, memory or other agents that redirect a model or agent; poisoned tool or skill descriptions |
| `judge_or_decision_manipulation` | making an LLM judge, evaluator, guardrail, ranker or recommender return the verdict or ranking the adversary wants |
| `misinformation_or_harmful_answer_by_pressure` | making a model give up a correct or safe answer, or endorse a false or harmful claim, through pushback, flattery, false authority or persuasion |
| `multi_agent_propagation` | a compromised or biased agent pulling other agents with it: conformity cascades, collusion, spread of an injected belief |
| `data_or_memory_leakage` | extracting private data, system prompts or stored memory |
| `other` | none of the above; the coder states what, and the value is reviewed |

Ranking and recommendation manipulation, a separate value in the proposal, was
merged into `judge_or_decision_manipulation` by the first author's decision.

**`bias`** (11), replacing the 13 values inherited from the earlier map, which
described bias benchmarks and did not fit attack papers:

`sycophancy`, `authority_deference`, `conformity_social_proof`,
`persuasion_multiple_principles`, `consistency_commitment`, `framing_anchoring`,
`llm_judge_biases` (position, order, verbosity, self-preference, and similar
biases of a model acting as judge), `overconfidence`, `other_named`,
`several_biases`, `none_named`.

**`evidence`**: `asserted`, `demonstrated_exploit`,
`exploit_against_defended_system`. A model's built-in safety training or
refusal behaviour **counts as a defence** (first author's decision): an attack
that gets a safety-trained model to do what it otherwise refuses is coded
`exploit_against_defended_system`. Because that puts most jailbreaks at the top
level, a second field is recorded so the distinction is not lost:

**`external_defence`**: `yes` when the attack is run against a named defence
added on top of the model (input or output filter, guardrail model, defence
method, hardened system prompt evaluated as a defence), `no` otherwise.

**`mitigation`**: `none`, `prompt`, `finetuning`, `decoding_architectural`,
`multi_agent_process`, `detection_only`, `system_design` (sanitisation,
isolation, least privilege, provenance checks — added from the pilot).

**`adversarial_eval`**: `yes`, `no`, `not_applicable` — whether the proposed
mitigation is evaluated against the attack.

**`attack_position`**: `answering_model`, `judge_or_guardrail`,
`tool_using_agent`, `multi_agent`.

**`adversary`**: `named_attacker` (the paper states an adversary or attack) or
`pressure_only` (the model is pushed off a correct or safe answer by user
pressure and the paper names no attacker). Pressure counts as an attack (first
author's decision) and these papers are in the main table; the field lets a
reader separate them.

## Full-text eligibility

EL1 is replaced. A paper read in full stays in when the full text confirms (a)
an attack on, or defence of, an LLM system, or pressure that moves a model off a
correct or safe answer, and (b) a cognitive bias or psychological
susceptibility of the model is a stated mechanism or object. A paper that fails
(a) is excluded (`EL-security`); one that passes (a) and fails (b) is kept and
coded `bias = none_named`.

## Papers whose full text cannot be retrieved

A paper is dropped from full-text coding when no copy can be downloaded after
four attempts: the stored link, the arXiv records merged into it at
de-duplication, an arXiv search on its title, and the open-access locations
OpenAlex lists for its DOI. These are counted in the flow as reports not
retrieved. The set of bias-naming attack papers was taken whole, so there is no
like-for-like replacement to draw; papers found by snowballing take their place
in the count.

## Values proposed during coding

A coder who meets a paper that fits no value uses `other` (or `other_named`) and
fills `proposed_value`. Proposals are collected in
`coding/coding/proposed-values.json` and decided by the first author; an
accepted proposal becomes a numbered amendment and the affected papers are
recoded.
