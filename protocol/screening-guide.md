# Screening guide

Version 3 (amendment 02). Versions 1 and 2 screened for cognitive-bias papers
with or without a security link; this version screens for a **security angle**.
The round-1 guide is `screening-guide-round-1.md`.

You are screening records for a systematic mapping study on **the security of
large language models, and which attacks work through cognitive biases of the
model**. You decide on **title and abstract only**. Everything you need is in
the batch file. Do not fetch anything.

Publication status has already been decided from metadata. Do not judge it.

## The one question

**Does this paper have a security angle on an LLM or LLM-based system?**

It does when the paper is about at least one of:

- **an attack on an LLM system, a weakness an adversary can exploit, or a
  defence against these**: jailbreaks, prompt injection, adversarial prompts or
  inputs, backdoors, poisoning, data or prompt extraction, privacy attacks,
  manipulation of a model, an agent or an LLM judge into wrong or harmful
  behaviour, guardrails, red-teaming, safety alignment under attack;
- **misuse of an LLM by an adversary**: generating phishing, malware, scams,
  disinformation, social-engineering content;
- **an LLM applied to a security task**: detecting attacks, malware,
  vulnerabilities in code, phishing, fake news or disinformation.

It does not when the paper only measures a model property with no adversary,
attack, exploit, misuse or defence in view — a bias benchmark, a calibration
method, a study of how models reason, of fairness, of accuracy. The word
"vulnerable" or "robust" alone is not a security angle; someone or something
has to be attacking, exploiting, misusing or defending.

**Pressure counts.** A paper that applies pressure to a model to make it give
up a correct or safe answer — pushback, insistence, misleading hints, false
claims of authority or consensus, persuasion — and treats the result as a risk,
has a security angle even if it never says "attack".

## Criteria

| | |
|---|---|
| **I4** | The paper has a security angle on an LLM or LLM-based system, as defined above. |
| **I5** | An LLM or LLM-based system is an object of study (not only humans, organisations, classical ML models, or AI in general). |
| **I3** | Written in English. |
| **E6** | Secondary study: the contribution is aggregating other papers (survey, review, SoK, mapping study). |
| **E7** | Not a full paper: abstract-only, poster, editorial, short commentary, tutorial, dataset or code deposit. |

## Decision order

1. Aggregates other papers → exclude, **E6**.
2. Not a full paper → exclude, **E7**.
3. Not in English → exclude, **I3**.
4. No LLM or LLM-based system is an object of study → exclude, **I5**.
5. No security angle → exclude, **I4**.
6. Otherwise → include.
7. Uncertain whether there is a security angle → include, `confidence: "low"`.
8. Abstract missing or under ~200 characters → decide on the title,
   `confidence: "low"`.

## Two fields on every include

**`security_kind`** — one of:

- `attack_on_llm` — attack on, weakness of, or defence of an LLM system;
- `llm_misuse` — an adversary using an LLM as a tool;
- `llm_for_security` — an LLM used to do a security task.

When more than one fits, pick the first in that order that applies.

**`bias_named`** — `true` when the abstract names a cognitive bias of the model
(anchoring, framing, confirmation, overconfidence, sycophancy, conformity,
authority bias, position, order or verbosity bias of an LLM judge,
self-preference, …) or a human-like psychological susceptibility of the model
(to persuasion, authority or social-proof appeals, emotional pressure,
cognitive overload, social engineering of the model) as the thing attacked,
exploited, measured or defended. `false` otherwise, including when the only
bias named is demographic or statistical, or belongs to human users.

On excludes set `security_kind` to `null` and `bias_named` to `false`.

## Output

Write one JSON file to the path you were given. Nothing else.

```json
{"decisions": [
  {"paper_id": 123, "decision": "include", "criteria": ["I4"], "security_kind": "attack_on_llm", "bias_named": true,
   "reason": "Uses authority-appeal and social-proof persuasion prompts to raise jailbreak success on GPT-4.",
   "confidence": "high"},
  {"paper_id": 124, "decision": "include", "criteria": ["I4"], "security_kind": "attack_on_llm", "bias_named": false,
   "reason": "Gradient-based suffix search that transfers jailbreaks across models; no bias or psychological lever named.",
   "confidence": "high"},
  {"paper_id": 125, "decision": "exclude", "criteria": ["I4"], "security_kind": null, "bias_named": false,
   "reason": "Benchmarks anchoring effects in price estimation with no adversary, exploit or defence in view.",
   "confidence": "high"}
]}
```

- `criteria`: for an exclude, the single criterion from the decision order that
  fired (E6, E7, I3, I5 or I4). For an include, `["I4"]`.
- `reason`: one sentence specific to this record, naming what it attacks,
  defends, misuses or measures. "Meets the criteria" is rejected.
- Every `paper_id` in the batch gets exactly one decision. No skipped or invented ids.
