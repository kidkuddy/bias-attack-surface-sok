# Full-text recode of the `setting` axis — coder guide

You are recoding ONE paper on ONE axis. Nothing else. Do not read other papers,
do not comment on the corpus, do not classify any other axis.

## The axis: `setting` — where the bias is elicited

The value list is closed. These are the *same* definitions the first pass used;
only the evidence you read is different. Do not sharpen, widen or reinterpret
them — if the definitions change between passes, the delta measures the
instrument instead of the depth, and the whole exercise is void.

| Value | Means |
|---|---|
| `single_model` | A bare prompt-and-response. One model, one turn, no tools, no other agents, no scoring of candidates. |
| `agentic` | The model plans, uses tools, or acts over several steps. |
| `multi_agent` | Several LLMs interact. |
| `llm_as_judge` | The model scores, ranks, or compares candidates. |
| `human_ai` | The bias is elicited in an interaction loop with a person. |

One value per paper: the setting in which the paper's **primary** elicitation
happens — the condition its headline result is measured in. If a paper's main
benchmark is single-turn and it adds a small agentic side-experiment, the value
is `single_model`; say so in the justification.

## What you are actually looking for

This corpus is benchmark and dataset papers. Their abstracts almost never name a
setting, so the first pass had to infer one. The known failure mode is that
abstract coding undercounts anything a paper expresses **structurally rather
than nominally** — a paper never writes "our setting is agentic", it writes a
Methods section describing a tool-calling harness, or a multi-turn scoring loop.

So read the **experimental setup**, not the abstract. Concretely, evidence that
decides the value:

- how many turns the model gets per item
- whether the model can call anything (tools, retrieval, code, an API, a search)
- whether more than one model instance is in the loop, and whether they see each
  other's output
- whether the model's task is to *score, rank, compare or select* candidates
  (that is `llm_as_judge` even if it is a single turn)
- whether a human is in the elicitation loop (not merely annotating afterwards —
  human annotation of model outputs is NOT `human_ai`)

Do not code from the paper's own vocabulary. A paper that calls its models
"agents" while prompting them once per item is `single_model`. A paper that
never uses the word "agent" but gives the model a tool loop is `agentic`.

## How to read the paper

Full text is in the local database. Do not download anything.

    phd paper search-local --id <ID> --query "<term>" --limit 8 --context 300
    phd paper page --id <ID> --page 3 --page-end 5

`search-local` matches a literal substring, case-insensitively, against the text
of each page. PDF extraction breaks lines mid-sentence, so **query single words
or short fragments** — "we evaluate" often matches nothing where "evaluate"
matches. Useful probes: `prompt`, `turn`, `tool`, `agent`, `judge`, `score`,
`rank`, `pairwise`, `annotat`, `participant`, `setup`, `template`.

Start with targeted searches. Pull whole pages only for the setup section, and
only if the searches leave the value undecided. Read as little as answers the
question — but if the searches disagree with each other, read the setup pages
before deciding.

## Output

Write exactly one file, `scripts/cogbias/fulltext-setting/decisions/<ID>.json`:

```json
{
  "paper_id": 11,
  "value": "single_model",
  "page": 4,
  "quote": "verbatim sentence from the paper that decides it, <= 300 chars",
  "justification": "one or two sentences, naming the structural evidence",
  "confidence": "clear|borderline"
}
```

- `value` must be one of the five, or `null` if the full text genuinely does not
  say. `null` is a real answer and is better than a guess; use it only after you
  have looked at the setup section.
- `quote` must be copied verbatim from a page you actually read, and `page` must
  be the page it is on. The ingest script checks this: it requires an eight-word
  run of your quote to appear on that page, so a paraphrase is rejected and the
  paper has to be recoded. Copy, do not summarise. Two-column extraction splices
  the other column into the middle of sentences and hyphenates across line
  breaks — transcribe the sentence as it reads, both are tolerated. If `value` is `null`, set `quote` to `null` and use
  `justification` to say what you searched for and what was absent.
- `confidence` is `borderline` when two values could defend themselves.

Do NOT write to the database. An ingest script reads these files.

Then reply with one line: `<ID> <value> <confidence>`. Nothing else.
