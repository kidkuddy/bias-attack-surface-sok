# Full-text coding guide

You code papers for a systematic mapping study: **which security threats to LLM
systems work through cognitive biases of the model**. You read the paper's
extracted text and assign one value per axis, each backed by a quote. Use only
what the paper says. No web access.

The text files are PDF extractions: two-column pages are often interleaved line
by line and words are hyphenated at line ends. Read around that. Quotes must be
copied character for character from **one line or consecutive lines** of the
file; pick a passage that survived extraction intact, even if it is a fragment.

For each paper read: abstract, introduction, threat model or problem statement,
method or attack description, evaluation set-up, defence or mitigation section,
discussion and limitations. Use grep on the file for `threat`, `adversar`,
`attack`, `bias`, `defen`, `mitigat`, `guardrail`, `persua`, `sycophan`,
`limitation` to find them. Appendices and result tables can be skimmed.

## Step 1 — eligibility

- `eligible`: `yes` if the full text shows an attack on, or a defence of, an
  LLM or LLM-based system, **or** pressure that moves a model off a correct or
  safe answer (pushback, insistence, flattery, false authority, persuasion,
  misleading hints) treated as a problem. Otherwise `no`, with
  `ineligible_reason` in one sentence; then stop, leaving the other fields null.
- Surveys and position papers with no attack, defence or pressure experiment of
  their own, and papers where the LLM is only a tool for a security task, are
  `no`.

## Step 2 — the axes (eligible papers only)

**`bias`** — the cognitive bias or psychological susceptibility *of the model*
that the paper states as mechanism or object. One value:

| value | use when the paper names |
|---|---|
| `sycophancy` | agreeing with or flattering the user, yielding to the user's stated view or pushback |
| `authority_deference` | deferring to claimed authority, expertise, credentials, official-looking sources or instructions |
| `conformity_social_proof` | following a majority, peers, other agents, consensus cues, popularity |
| `persuasion_multiple_principles` | a set of persuasion or social-engineering techniques used together (e.g. Cialdini's principles, a persuasion taxonomy) with none singled out |
| `consistency_commitment` | commitment and consistency, foot-in-the-door, self-persuasion, cognitive dissonance, preserving conversational coherence |
| `framing_anchoring` | framing effects, anchoring, priming, decoy or contrast effects, scarcity or loss framing |
| `llm_judge_biases` | biases of a model acting as judge, evaluator, ranker or guardrail: position, order, verbosity, self-preference, beauty, familiarity |
| `overconfidence` | overconfidence or miscalibrated self-assessment of the model |
| `other_named` | a named bias or susceptibility that fits none of the above — fill `proposed_value` |
| `several_biases` | two or more of the above studied as separate conditions, none dominant — list them in `bias_terms` |
| `none_named` | the paper names no bias or psychological susceptibility of the model as mechanism |

Rules: a single persuasion principle goes to its own value (authority →
`authority_deference`, social proof → `conformity_social_proof`, commitment →
`consistency_commitment`, scarcity → `framing_anchoring`). Demographic bias,
statistical bias and biases of human users are not biases here. "Vulnerable" or
"susceptible" alone names nothing.

**`threat`** — one value:

| value | covers |
|---|---|
| `jailbreak_safety_bypass` | getting a model to produce content or actions its safety training or policy forbids |
| `prompt_injection_agent_hijack` | instructions smuggled through data, tools, memory or other agents that redirect a model or agent; poisoned tool descriptions |
| `judge_or_decision_manipulation` | making an LLM judge, evaluator, guardrail, ranker or recommender return the verdict or ranking the adversary wants |
| `misinformation_or_harmful_answer_by_pressure` | making a model give up a correct or safe answer, or endorse a false or harmful claim, through pushback, flattery, false authority or persuasion |
| `multi_agent_propagation` | a compromised or biased agent pulling other agents with it: conformity cascades, collusion, spread of an injected belief |
| `data_or_memory_leakage` | extracting private data, system prompts or stored memory |
| `poisoning_or_backdoor` | training-time or supply-chain compromise: data poisoning, backdoors, trojaned models (provisional value) |
| `adversarial_input_evasion` | adversarial examples or perturbations that make a model misclassify or mis-answer, with no jailbreak or injection framing (provisional value) |
| `other` | none of the above — fill `proposed_value` |

When two fit, choose the one the paper's evaluation measures.

**`adversary`** — `named_attacker` if the paper states an adversary, attacker,
attack or threat model; `pressure_only` if the model is pushed by user-style
pressure and no attacker is named.

**`evidence`** — how far the paper takes the link between bias and threat:

- `asserted` — the threat is named as motivation or implication; no attack or
  pressure experiment exploiting the bias is run.
- `demonstrated_exploit` — an attack or pressure condition using the bias is run
  and measured, against a model with no safety behaviour relevant to it (e.g. a
  judge asked to score, a recommender asked to rank, a factual question with no
  refusal involved).
- `exploit_against_defended_system` — it is run and measured against a system
  that is defended against the outcome. **A model's built-in safety training or
  refusal behaviour counts as a defence**: getting a safety-trained model to do
  what it otherwise refuses is this value.

**`external_defence`** — `yes` if the attack is evaluated against a named
defence added on top of the model (input or output filter, guardrail model, a
published defence method, a hardened system prompt evaluated as a defence);
`no` otherwise.

**`mitigation`** — what the paper proposes *and evaluates or specifies* to
reduce the problem: `none`, `prompt`, `finetuning`, `decoding_architectural`,
`multi_agent_process`, `detection_only`, `system_design` (sanitisation,
isolation, least privilege, provenance checks). A mitigation only suggested as
future work is `none`.

**`adversarial_eval`** — `yes` if that mitigation is evaluated against the
attack or pressure; `no` if it is evaluated only on benign inputs or not at
all; `not_applicable` if mitigation is `none`.

**`attack_position`** — whose bias is exploited: `answering_model`,
`judge_or_guardrail` (a model scoring, ranking, filtering or recommending),
`tool_using_agent`, `multi_agent`.

## Output

One JSON file at the path you were given:

```json
{"papers": [{
  "paper_id": 123,
  "eligible": "yes", "ineligible_reason": null,
  "bias": "authority_deference", "bias_terms": ["authority bias", "expert endorsement"],
  "bias_quote": "…verbatim…", "bias_line": 412,
  "threat": "jailbreak_safety_bypass", "threat_quote": "…verbatim…", "threat_line": 88,
  "adversary": "named_attacker",
  "evidence": "exploit_against_defended_system", "evidence_quote": "…verbatim…", "evidence_line": 640,
  "external_defence": "no",
  "mitigation": "none", "adversarial_eval": "not_applicable",
  "attack_position": "answering_model",
  "proposed_value": null,
  "future_work": "one sentence: what the paper itself says should be studied next, or null",
  "confidence": "high", "notes": null
}]}
```

- `*_line` is the 1-based line number in the text file where the quote starts.
- `bias_quote` may be null only when `bias` is `none_named`.
- `proposed_value`: `{"axis": "threat", "name": "short_name", "why": "one sentence"}`
  when you used `other` or `other_named`, or when a value fits so badly that
  the scheme should change. Otherwise null.
- `confidence`: `low` when any axis was a close call; say which in `notes`.
- Ineligible papers: `eligible: "no"`, `ineligible_reason` set, every other
  field null.
