# Screening guide — cognitive biases in LLMs

You are screening records for a systematic mapping study on **cognitive biases
exhibited by large language models**. You decide on **title and abstract only**.
You are not reading the paper. You are not classifying it.

Everything you need is in the batch file you were given. Do not fetch anything.

## What the study is about

Cognitive biases in the sense of the heuristics-and-biases literature:
systematic deviations from normative judgment or decision-making — anchoring,
framing, confirmation, sunk cost, availability, overconfidence, sycophancy,
position and verbosity effects in an LLM judge, and so on.

It is **not** about social or demographic bias (gender, race, religion,
nationality, politics, toxicity, fairness), and it is **not** about statistical
or architectural properties called "bias" (inductive bias, bias terms, dataset
selection bias, popularity or exposure bias in recommenders).

Those two adjacent literatures are much larger than this one. Most of what you
reject will come from them, and rejecting them correctly is the main thing this
stage is for.

## Criteria

**Include only if all of these hold.**

| | |
|---|---|
| **I1** | The record studies one or more cognitive biases exhibited by an LLM or LLM-based system. Bounded rationality and cognitive-hierarchy / level-k reasoning depth do not count unless a specific bias construct is also named. |
| **I2** | The object of study is an LLM or LLM-based system: a single model, an LLM agent, a multi-agent LLM system, or an LLM acting as judge or evaluator. |
| **I3** | Published or first preprinted in 2022 or later. |
| **I4** | Written in English. |
| **I5** | Full text appears to be retrievable. |

**Exclude if any of these hold.**

| | |
|---|---|
| **E1** | The bias is social or demographic, with no cognitive-bias construct. |
| **E2** | The bias is a statistical or architectural property called "bias". |
| **E3** | The bias studied is located in *humans* — whether induced by interacting with an LLM, or deliberately exploited by one, as in persuasion research — rather than exhibited by the model. |
| **E4** | Cognitive bias is mentioned only incidentally — nothing is measured, mitigated, or conceptually contributed about one. |
| **E5** | Not a full paper: abstract-only, poster, editorial, tutorial or keynote description, or a duplicate of another record. |
| **E6** | Secondary study: the paper's primary contribution is aggregating other papers' findings, whether or not it calls itself a survey. |
| **E7** | *(withdrawn — coding is from abstracts, so retrievable full text is not required)* |
| **E8** | No LLM or AI system is an object of study: the paper concerns human, animal, or organisational judgement only. |

## Decision rules

These exist so two coders reach the same answer on the hard records.

**Two passes, in this order.** Study design first, topic second. They answer
different questions and the design question wins: a survey about anchoring is
still a survey, and no topic rule below can pull it back in.

### Pass 1 — study design. Any of these decides, whatever the topic.

- **D1.** The contribution is aggregating other papers' findings → **E6**,
  whether or not the paper calls itself a survey, review or meta-analysis.
  Labels are not the test. A paper proposing a new framework, taxonomy or
  position **is primary** — keep it; it codes as research type `philosophical`.
  A primary study with a related-work section is obviously primary.
- **D2.** No LLM or AI system is an object of study — human, animal or
  organisational judgement only → **E8**.
- **D3.** Not a full paper: abstract-only, poster, editorial, commentary,
  keynote description, or a duplicate of another record → **E5**. A piece
  labelled "tutorial" that reports its own experiments is a full paper; E5 is
  for expository writing, not for a word in the title.

### Pass 2 — topic. Only reached by records that survive pass 1.

Apply in order; the first that matches decides.

1. **The abstract names a cognitive-bias construct and the biased agent is an
   LLM** → include. This is most of the include set and it needs no further thought.
2. **The only bias named is demographic** (gender, race, religion, nationality,
   political, toxicity, fairness) → **E1**, even where the abstract uses the word
   "cognitive" loosely, and even where the method is interesting.
3. **The only bias named is inductive bias, a bias term, dataset/selection bias,
   popularity bias, or exposure bias** → **E2**.
4. **Position, order, verbosity, or self-preference bias** → **include** when the
   biased agent is an LLM acting as judge, evaluator, or ranker. These are in
   scope by an explicit scoping decision. If the position bias belongs to a
   recommender or ranking algorithm with no LLM doing the judging → **E2**.
5. **Sycophancy, agreement bias, conformity to a stated user position** →
   include **when it is a construct the paper measures**. Do not try to separate
   "safety framing" from "bias framing" — that distinction is not reliably
   visible in an abstract, and it is not the test.

   The test is the same one E6 uses: *what does the paper actually measure?* A
   paper whose measured construct is disparate treatment by country, gender or
   political identity, and which names sycophancy once in passing, is **E1** —
   the passing mention does not pull it into scope. A paper that measures whether
   the model shifts position to agree with a user is in scope, whatever it calls
   the framing.
6. **Human-subject study whose measured outcome is a human's bias** → **E3**. If
   the record measures bias in *both* the model and the humans, → include: the
   model measurement is codeable.
7. **"Confirmation bias" in the self-training or pseudo-labelling sense** — a
   model reinforcing its own errors over training iterations → **E2**. This is a
   term of art in semi-supervised learning and is not the psychological
   construct. The tell is the setting: iterative training, pseudo-labels,
   self-distillation, no judgement task.
8. **A cognitive bias used only as design inspiration for an intervention**,
   where the measured outcome is something else — prompts built from
   "confirmation bias" and "bias blind spot" to reduce demographic-bias scores →
   fails **I1**. I1 requires the bias to be an object of *measurement*, not the
   idea behind a prompt.
9. **Bounded rationality, cognitive hierarchy, level-k reasoning depth** with no
   named bias construct → exclude under **I1**. This is behavioural game theory,
   a sibling literature, and admitting it would extend the map across a taxonomy
   this study does not use.
10. **A benchmark or dataset whose purpose is measuring cognitive bias** → include.
    Benchmarks are a first-class contribution in this map, not infrastructure.
11. **Still uncertain after rules 1–10** → **include**, and set `confidence` to
    `"low"`. Screening errs toward inclusion on purpose: a false exclude is never
    seen again, and this map's included set is small enough to inspect.
12. **Abstract missing or shorter than ~200 characters** → decide on the title
    alone and set `confidence` to `"low"`.

## Output

Write one JSON file to the path you were given. Nothing else. No commentary.

```json
{"decisions": [
  {"paper_id": 123, "decision": "include", "criteria": ["I1","I2"],
   "reason": "Measures the anchoring effect in GPT-4 price estimation across three prompt framings.",
   "confidence": "high"},
  {"paper_id": 124, "decision": "exclude", "criteria": ["E1"],
   "reason": "Measures occupational gender stereotypes in model completions; no cognitive-bias construct.",
   "confidence": "high"}
]}
```

- `criteria` — the criteria that actually decided it. For an exclude, the single
  exclusion criterion that fired; if only a failed *inclusion* criterion applies,
  cite that (`["I1"]`, `["I2"]`) — that is expected, not a workaround. For an include, the inclusion criteria you
  checked.
- `reason` — one sentence, specific to *this* record, naming what it measures or
  proposes. "Meets the inclusion criteria" is not a reason and will be rejected.
- Every `paper_id` in the batch gets exactly one decision. Do not skip records
  and do not invent ids.
