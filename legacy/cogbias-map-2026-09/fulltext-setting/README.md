# Full-text recode of the `setting` axis

A second coding pass over one axis, on one stratum, run 2026-09-04 — after the
map was otherwise complete. It exists because crossing contribution with setting
produced a near-empty cell (agentic benchmarks and datasets), and
`docs/mapping-decisions.md` records that abstract-level coding is unreliable
about exactly that: in the loop/graph map a comparable headline gap dissolved
under full text. The pass was run to find out which, not to defend the claim.

It survived. Both passes are kept; the delta is reported in the manuscript.

## Run order

    source ../local.env            # local sqlite, not Turso
    ./10-download.sh               # retrieve + parse; I/O bound, no LLM
    #  ... one coder agent per paper, each writing decisions/<id>.json per GUIDE.md
    python3 20-ingest.py           # validates, then writes the facet rows
    python3 20-ingest.py --self-check   # the quote matcher's own test

`10-download.sh` is resumable — `phd paper download` skips a file that already
exists. `20-ingest.py` is all-or-nothing: it validates every decision file and
refuses the whole batch if any one fails, so a bad code is fixed by recoding
that paper rather than by unpicking rows.

## Scope and denominators

`ids-with-pdf.txt` and `ids-no-pdf.txt` split the stratum. Of 80 papers whose
contribution is `benchmark` or `dataset`, 61 carry a `pdf_url` and 19 do not; of
those 61, 52 were retrieved and 9 were refused by their publishers (ACM, Nature,
Springer and JMIR returned 403s or landing pages on two attempts, logged in
`download.log`). The manuscript reports 80 coded, 52 read in full.

## Why a separate axis rather than a second `assigned_by`

`mapping-decisions.md` prescribes keeping the passes as rows distinguished by
`assigned_by`. The schema does not allow it: `facet_assignments` is UNIQUE on
`(paper_id, topic_id, axis, value)` and `phd facet assign` resolves a collision
with `ON CONFLICT DO UPDATE SET ... assigned_by`, so a second pass written to
`setting` would overwrite the abstract-pass row on every paper where the two
agree — the majority — and destroy the delta. The pass is therefore written to
`setting_fulltext`, a separate axis carrying the identical closed value list,
with `assigned_by='fulltext-pass'`. The abstract-pass rows on `setting` are
untouched.

**`setting` and `setting_fulltext` are two passes over one axis, not two axes.**
`101-verify.py` excludes `setting_fulltext` from the assignment count and the
per-axis value counts for that reason; a script that enumerates axes naively will
report an eighth facet that does not exist. Both decisions are in the study log
(`phd log list --project-id 1 --kind methodology_choice`, entries 2252 and 2253).

## The quote check

Every non-null code carries a page and a verbatim quote, and `20-ingest.py`
verifies the quote is on the page it cites. The matcher is deliberately tolerant
of extraction damage and intolerant of paraphrase: two-column PDFs splice the
other column into the middle of a sentence every six to ten words and hyphenate
across line breaks, so it asks for a four-word verbatim run plus half the
quote's word-triples, rather than a contiguous match. Observed floor across the
52 accepted quotes is 0.6 against a 0.5 threshold; the fabricated cases in
`--self-check` score around 0.3.
