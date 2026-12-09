# Classification guide — cognitive biases in LLMs

You are classifying papers for a systematic mapping study. For each one you
decide whether it is eligible, and if it is, assign every facet.

Everything you need is in the file you were given: a batch of records, each with
title, venue, year and abstract. **Do not fetch anything.** Do not run
`paper page`, do not download a PDF, do not query the database. Read the one
file, write the one file.

## Coding depth

Everything is coded from **title and abstract**. There is no full-text pass. That
is the depth Petersen 2008 specifies for a mapping study, and the claims are
worded to it — but it has one systematic weakness that decides how you behave at
the edges.

**An abstract is reliable evidence for what a paper does, and weak evidence for
what it does not do.** "We propose a debiasing prompt" is good evidence for
`intervention: prompt`. An abstract that never mentions mitigation tells you the
abstract does not mention mitigation, which is exactly what this map records — no
more than that.

So:

- Assign the value the abstract supports.
- Where an axis is genuinely not determinable, write `"value": null` with a
  justification naming what was missing. **Never guess.** The per-axis count of
  nulls is a reported result — it is how the study states what abstract coding
  could not decide — so a `null` is useful and a guess is damage.
- Papers commonly study several biases and name one or two in the abstract.
  Assign what you can see and say nothing about the rest.

## Step 1 — eligibility

| | |
|---|---|
| **EL1** | The full text confirms a named cognitive-bias construct is an object of study, not a passing analogy. |
| **EL2** | The paper reports a measurement procedure for the bias, a mitigation for it, or a conceptual/theoretical contribution about it. |

Both must hold. If either fails, write `"eligible": false` with the criterion and
a one-sentence reason, and stop. Assign no facets.

Screening deliberately erred toward inclusion, so a real share of what reaches
you does not belong. Excluding it here is the job, not a failure.

## Step 2 — the facets

Six axes. Every one gets exactly one value from its list, plus a justification
that quotes or paraphrases something specific from the text. A justification that
would fit any paper is not a justification.

### `bias` — which cognitive bias

Derived by keywording all 331 included abstracts, then frozen. **A paper may get
several `bias` assignments — this is the only axis where more than one value per
paper is allowed.**

| Value | Covers | Papers keyworded |
|---|---|---|
| `sycophancy` | sycophancy, agreement bias, conforming to a user's stated position | 79 |
| `position_order` | position, order, primacy, recency, serial-position effects | 42 |
| `overconfidence_calibration` | overconfidence, underconfidence, miscalibration, overprecision, **Dunning–Kruger** | 39 |
| `anchoring` | anchoring bias and anchoring effects | 28 |
| `confirmation` | confirmation bias, myside bias, belief bias | 25 |
| `self_preference` | self-preference, self-enhancement, egocentric bias | 22 |
| `framing` | framing effects, gain–loss framing | 16 |
| `verbosity` | verbosity bias, length bias | 12 |
| `risk_and_commitment` | loss aversion, status quo, sunk cost, endowment, ambiguity aversion, **certainty effect, mental accounting, escalation of commitment** | 21 |
| `social_influence` | bandwagon, conformity, authority bias, halo effect, groupthink, **beauty/attractiveness bias and other halo variants** | 19 |
| `judgment_heuristics` | representativeness, availability, base-rate neglect, conjunction fallacy, gambler's fallacy, hindsight, **premature closure, illusory correlation** | 15 |
| `choice_architecture` | decoy/attraction, irrelevant alternatives, choice-supportive, priming, addition/subtraction, relative value, **neglect-zero, format and label bias** | 17 |
| `general_multiple` | the paper treats cognitive bias as a category, or measures many biases, without a construct being identifiable from the abstract | 54 |

**A construct with no home is omitted, not force-fitted.** The bolded terms above
were added after the first classification batches reported dropping named
constructs the value list could not express. If a paper names a bias that still
fits nothing — "specificity bias", "skepticism" — leave it off the `bias` axis
and say so in another axis's justification. Never stretch a neighbouring value to
swallow it: an axis whose values drift during coding produces empty cells that
mean nothing, and the empty cells are the result.

**`general_multiple` is a real answer, not a fallback.** Roughly one paper in six
is a multi-bias benchmark that names no single construct in its abstract — the
30-bias comprehensive evaluations, CogBias, MindScope. Assign it when that is
what the abstract shows. Do **not** assign it merely because you are unsure
between two specific values; there, pick the one the abstract supports, or use
`null`.

Assign every specific value the abstract supports. A paper that measures
anchoring and framing gets both. A paper that says "we evaluate cognitive biases"
and names none gets `general_multiple` alone.

### `research_type` — Wieringa, via Petersen

| Value | Means |
|---|---|
| `validation` | Novel technique, investigated in the lab only. Not yet used in practice. |
| `evaluation` | Implemented **in real practice** and its consequences studied there. Not "we ran experiments". |
| `solution` | A solution is proposed and argued for, with a small example or proof-of-concept. |
| `philosophical` | A new way of looking at things — a taxonomy, a conceptual framework. |
| `opinion` | The authors' position, without supporting evidence or method. |
| `experience` | A report of what happened in practice, personal to the authors. |

`evaluation` is the value most often assigned wrongly. Benchmarking GPT-4 on a
constructed task is `validation`. Deploying a debiasing prompt inside a working
clinical triage system and studying what happened is `evaluation`. If nobody
outside the authors used it for real work, it is not `evaluation`.

### `contribution` — what the paper produces

`benchmark` · `dataset` · `method` · `tool` · `model` · `metric` · `theory` ·
`empirical_finding`

The paper's *primary* artefact. A paper that builds a bias benchmark and reports
results on it is `benchmark`, not `metric`. Reach for `theory` only when the
contribution is genuinely conceptual.

**`empirical_finding` is for a paper whose contribution is the evidence itself** —
it measures a bias in a model, reports what it found, and ships no benchmark,
dataset, tool or method of its own. This is a large class in this corpus and it
is a real answer, not a shrug. Use `null` only when the abstract genuinely does
not say what the paper produced.

### `intervention` — where a mitigation acts

| Value | Means |
|---|---|
| `none` | The abstract reports no mitigation. This is a statement about the abstract, which is what RQ4 asks; use `null` only if the abstract is too thin to tell. |
| `prompt` | Any input-level, black-box intervention that changes nothing inside the model: instructions, chain-of-thought, self-critique, few-shot, persona, reframing — **and perturbation of the material being judged**, such as obfuscating the authorship of candidate answers to defeat self-preference. The test is where it acts, not whether it is phrased as an instruction. |
| `finetuning` | Training-time: SFT, RLHF, DPO, preference tuning, data augmentation. |
| `decoding_architectural` | Decoding-time or internal: logit edits, steering vectors, attention-head masking, representation surgery. |
| `multi_agent_process` | Process-level: debate, ensembles, multi-agent consensus, verification or review pipelines. |
| `detection_only` | Flags or predicts the bias without correcting it. |

**Code where the mitigation acts, never whether it worked.** This study makes no
effectiveness claim anywhere. A mitigation that the authors report as failing is
still coded by its class. If a paper proposes several, code the one it presents
as its own contribution.

### `setting` — where the bias is elicited

`single_model` · `agentic` · `multi_agent` · `llm_as_judge` · `human_ai`

`single_model` is a bare prompt-and-response. `agentic` means the model plans,
uses tools, or acts over several steps. `multi_agent` means several LLMs
interact. `llm_as_judge` means the model scores, ranks, or compares candidates.
`human_ai` means the bias is elicited in an interaction loop with a person —
note that a paper whose *measured outcome* is the human's bias should have been
excluded at eligibility under E3.

### `research_method` — how the evidence was produced

`controlled_experiment` · `benchmark_study` · `case_study` · `simulation` ·
`conceptual_analysis` · `human_subjects`

`controlled_experiment` has manipulated conditions and a comparison.
`benchmark_study` runs models over a fixed task suite and reports scores.
Reported as a corpus descriptor; it answers no research question.

### `venue_type`

`preprint` · `conference` · `journal` · `workshop`

Assigned by script from metadata. **Do not assign it.** It is listed here only
so you know it is already handled.

## Records with no abstract

Some records reached classification with an empty abstract; they are counted and
reported. Handle them one way, not two:

- **Eligible if the title names a cognitive-bias construct as the thing being
  studied.** "An Anchoring Effect in Large Language Models" is enough. So is
  "Cognitive Biases in Clinical LLMs" — the generic category counts when it is
  the title's central subject, and those records take `general_multiple`, which
  is what that value is for. A title that merely mentions bias in passing does
  not, and neither does a title naming only an adjacent idea: "Is ChatGPT Humanly
  Irrational?" names irrationality, not a bias construct or the category.
- Assign `bias` from the title where the title names a construct, otherwise
  `general_multiple`.
- **Null every other axis.** A title cannot tell you the research type, the
  contribution, the intervention or the setting, and guessing them is how a
  fabricated cell enters the map.

Do not rule a record ineligible solely because its abstract is missing. That
discards a paper the search found and the screener kept, on the basis of a
metadata gap rather than anything about the paper.

## Output

Write one JSON file to the path you were given. Nothing else.

```json
{
  "paper_id": 123,
  "eligible": true,
  "eligibility_reason": "defines and measures the anchoring effect in model price estimates.",
  "facets": [
    {"axis": "bias", "value": "anchoring",
     "justification": "abstract reports numeric anchors shifting GPT-4 price estimates by 22%."},
    {"axis": "research_type", "value": "validation",
     "justification": "evaluated on a constructed benchmark; no deployment reported."},
    {"axis": "contribution", "value": "benchmark",
     "justification": "contributes AnchorBench, 1,200 items across four domains."},
    {"axis": "intervention", "value": "prompt",
     "justification": "a 'consider the opposite' instruction is proposed as the mitigation."},
    {"axis": "setting", "value": "single_model",
     "justification": "single-turn prompt-response; no tools or other agents mentioned."},
    {"axis": "research_method", "value": "benchmark_study",
     "justification": "five models run over a fixed item suite, scores reported."}
  ]
}
```

Justifications quote or paraphrase the abstract. No page numbers — you have not
seen the pages.

If the abstract does not decide an axis, write `"value": null` with a
justification saying what was missing. Do not guess, and do not go looking for
more text. `null` is a legitimate and reported answer; a fabricated one is not.

Write an array of these objects, one per record in the batch, under a
`"results"` key.
