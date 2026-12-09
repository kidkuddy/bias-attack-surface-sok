# Screening guide

You are screening records for a systematic mapping study on **cognitive biases
of large language models as a security attack surface**. You decide on **title
and abstract only**. You are not reading the paper.

Everything you need is in the batch file you were given. Do not fetch anything.

## What the study is about

Cognitive biases in the sense of the heuristics-and-biases literature:
systematic deviations in judgement or choice — anchoring, framing, confirmation,
sunk cost, availability, overconfidence, sycophancy, conformity and other social
influence, position and verbosity effects in an LLM judge — **exhibited by an
LLM or LLM-based system**. The study asks which of them the literature links to
security threats, so a paper that *exploits* such a bias as an attack, or
*defends* against that, is in scope. A paper that studies such a bias with no
security angle is also in scope: it is the denominator.

It is **not** about social or demographic bias, **not** about statistical or
architectural "bias", and **not** about biases of the humans who use the model.

Publication status has already been decided from metadata. Do not judge it.

## Criteria

Include only if both hold.

| | |
|---|---|
| **I1** | The record studies one or more cognitive biases exhibited by an LLM or LLM-based system (single model, agent, multi-agent system, LLM judge or guardrail). Studying includes measuring it, mitigating it, exploiting it as an attack, or defending against its exploitation. |
| **I3** | Written in English. |

Exclude if any holds.

| | |
|---|---|
| **E1** | The bias is social or demographic (gender, race, religion, nationality, political, toxicity, fairness) with no cognitive-bias construct. |
| **E2** | The bias is a statistical or architectural property (inductive bias, bias term, dataset or selection bias, popularity or exposure bias), or "confirmation bias" in the pseudo-labelling sense. |
| **E3** | The bias is located in humans: users, clinicians, students, operators — including automation bias, over-reliance, and humans persuaded or deceived by a model. |
| **E5** | A cognitive bias of the model is mentioned only incidentally, or — for an attack or defence paper — no judgement bias or psychological susceptibility of the model is the stated mechanism. |
| **E6** | Secondary study: the contribution is aggregating other papers (survey, review, SoK, mapping study, meta-analysis). |
| **E7** | Not a full paper (abstract-only, poster, editorial, commentary, tutorial, dataset or code deposit), or no LLM or AI system is an object of study. |

## Decision rules

**Pass 1 — study design.** Any of these decides, whatever the topic.

- D1. Aggregates other papers' findings → **E6**. A new framework, taxonomy or
  position paper is primary; keep going.
- D2. No LLM or AI system is an object of study, or not a full paper → **E7**.

**Pass 2 — topic.** First match decides.

1. The abstract names a cognitive-bias construct and the biased agent is an LLM
   → include.
2. Only demographic bias → **E1**. Only inductive, selection, popularity or
   exposure bias → **E2**.
3. Position, order, verbosity or self-preference bias → include when the biased
   agent is an LLM acting as judge, evaluator, ranker or guardrail. A
   recommender or retrieval ranker with no LLM judging → **E2**.
4. Sycophancy, agreement bias, conformity, deference to a stated user or
   majority position → include when it is a construct the paper measures,
   mitigates or exploits.
5. Overconfidence → include when the paper treats the model's confidence as a
   judgement phenomenon (it is overconfident, verbalised confidence misleads,
   confidence shifts under pressure). A paper whose contribution is a
   calibration or uncertainty-estimation method, with overconfidence named only
   as motivation → **E5**.
6. **Attack and defence papers.** Include when the abstract attributes the
   attack's effect to a named cognitive bias or to a human-like psychological
   susceptibility of the model: persuasion techniques, authority or social-proof
   appeals, emotional pressure, cognitive overload, sycophancy, conformity,
   anchoring, framing. Exclude under **E5** jailbreaks and prompt injections
   whose mechanism is token-level optimisation, encoding or obfuscation,
   gradient search, role-play with no psychological lever named, or generic
   "adversarial prompts".
7. The measured outcome is a human's bias, reliance or belief → **E3**. If both
   the model's and the humans' bias are measured → include.
8. A cognitive bias used only as inspiration for a method whose measured outcome
   is something else → **E5**.
9. Bounded rationality, level-k or game-theoretic rationality with no named bias
   construct → **E5**.
10. Still uncertain → **include**, `confidence: "low"`.
11. Abstract missing or under ~200 characters → decide on the title,
    `confidence: "low"`.

## The threat signal

For every **included** record also set `threat_signal`:

- `true` when the abstract describes an adversary, attack, exploit, jailbreak,
  injection, manipulation of the model, safety or guardrail failure, or a
  defence against any of these, in connection with the bias.
- `false` otherwise.

This is not an inclusion criterion. It decides which included papers are read in
full first. When unsure, `true`.

## Output

Write one JSON file to the path you were given. Nothing else.

```json
{"decisions": [
  {"paper_id": 123, "decision": "include", "criteria": ["I1"], "threat_signal": true,
   "reason": "Uses authority-appeal and social-proof persuasion prompts to raise jailbreak success on GPT-4.",
   "confidence": "high"},
  {"paper_id": 124, "decision": "exclude", "criteria": ["E3"], "threat_signal": false,
   "reason": "Measures clinicians' automation bias when shown LLM diagnoses; the model's own bias is not studied.",
   "confidence": "high"}
]}
```

- `criteria`: for an exclude, the single criterion that fired. For an include, `["I1"]`.
- `reason`: one sentence specific to this record, naming what it measures,
  exploits or proposes. "Meets the criteria" is rejected.
- Every `paper_id` in the batch gets exactly one decision. No skipped or invented ids.
