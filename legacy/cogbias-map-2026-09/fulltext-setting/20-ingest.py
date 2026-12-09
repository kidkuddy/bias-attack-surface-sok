#!/usr/bin/env python3
"""Writes the full-text setting pass into the facet table.

The coders write JSON files; nothing but this script touches the database, so
a bad coding run is fixed by deleting a file and re-running rather than by
unpicking rows.

Why the axis is `setting_fulltext` and not a second `assigned_by` on `setting`:
facet_assignments is UNIQUE on (paper_id, topic_id, axis, value), and
`phd facet assign` resolves a collision with ON CONFLICT DO UPDATE SET
assigned_by. A second pass written to `setting` would therefore *overwrite* the
abstract-pass row on every paper where the two passes agree — which is the
majority — and the delta between the passes is exactly what this exercise
exists to measure. Two axes keep both rows with no schema change.
"""
import json, os, pathlib, re, subprocess, sys, collections

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent  # scripts/cogbias
for line in (ROOT / "local.env").read_text().splitlines():
    if line.startswith("export "):
        k, _, v = line[len("export "):].partition("=")
        os.environ[k] = os.path.expandvars(v.strip().strip('"'))
TOPIC = dict(l.strip().split("=") for l in (ROOT / "ids.env").read_text().splitlines()
             if "=" in l)["TOPIC_ID"]


RUN = 4       # shortest verbatim run that counts as "actually copied"
COVERAGE = 0.5   # fraction of the quote's word-triples that must appear on the page


def toks(t):
    """Tokenise for comparison. Two-column PDFs interleave the columns line by
    line, so a sentence from the left column arrives with right-column text
    spliced into it every six to ten words, and words hyphenated across a line
    break lose their tail to the splice ("trivia ques-" + the other column).
    Neither is the coder's doing, so neither may fail the check."""
    return re.findall(r"[a-z0-9]+", t.lower())


def longest_run(q, page_set):
    """Longest run of consecutive quote tokens that appears verbatim on the page."""
    best = 0
    for i in range(len(q)):
        for n in range(best + 1, len(q) - i + 1):
            if tuple(q[i:i + n]) in page_set:
                best = n
            else:
                break
    return best


def gram_coverage(q, page_grams, n=3):
    """Fraction of the quote's overlapping n-grams that appear on the page.

    Order-free at the sentence level but order-bearing inside each gram, which
    is what survives two-column extraction: a splice or a hyphen break only
    destroys the two or three grams that straddle it, while a reworded sentence
    loses nearly all of them. A single long verbatim run cannot carry a mostly
    invented sentence past this."""
    if len(q) < n:
        return 1.0 if tuple(q) in page_grams else 0.0
    grams = [tuple(q[i:i + n]) for i in range(len(q) - n + 1)]
    return sum(g in page_grams for g in grams) / len(grams)


_pages = {}
def quote_is_on_page(pid, page, quote):
    """A quote passes only if it is both *copied* and *from here*: a run of at
    least RUN consecutive words appears verbatim (a paraphrase reuses the
    vocabulary but not the phrasing), and at least COVERAGE of its tokens appear
    on the page in the quote's own order (a run alone can be a stock phrase)."""
    key = (pid, page)
    if key not in _pages:
        r = subprocess.run(["phd", "paper", "page", "--id", str(pid), "--page", str(page)],
                           capture_output=True, text=True)
        try:
            pages = json.loads(r.stdout).get("pages") or []
        except json.JSONDecodeError:
            pages = []
        pt = toks(" ".join(pg.get("text", "") for pg in pages))
        runs = {tuple(pt[i:i + n]) for i in range(len(pt)) for n in range(1, RUN + 1)}
        _pages[key] = (pt, runs)
    pt, runs = _pages[key]
    q = toks(quote)
    if not q or not pt:
        return False
    return longest_run(q, runs) >= min(RUN, len(q)) and gram_coverage(q, runs) >= COVERAGE


ALLOWED = {"single_model", "agentic", "multi_agent", "llm_as_judge", "human_ai"}


def main():
    decisions, bad = {}, []
    for f in sorted((HERE / "decisions").glob("*.json")):
        d = json.loads(f.read_text())
        pid = int(d["paper_id"])
        if str(pid) != f.stem:
            bad.append(f"{f.name}: paper_id {pid} does not match the filename")
            continue
        v = d.get("value")
        if v is not None and v not in ALLOWED:
            bad.append(f"{f.name}: value {v!r} is not in the whitelist")
            continue
        # A non-null value has to be anchored: a page and a verbatim quote, and the
        # quote has to actually be on that page. An unanchored code is a guess with
        # a citation stapled to it, and a quote nobody checked is how a coder that
        # paraphrased gets through.
        if v is not None:
            if not d.get("quote") or not d.get("page"):
                bad.append(f"{f.name}: {v} with no page/quote anchor")
                continue
            if not quote_is_on_page(pid, int(d["page"]), d["quote"]):
                bad.append(f'{f.name}: quote not found on p. {d["page"]}')
                continue
        decisions[pid] = d
    if bad:
        print("REFUSING TO INGEST:")
        for b in bad:
            print("  " + b)
        sys.exit(1)

    written = collections.Counter()
    for pid, d in sorted(decisions.items()):
        if d["value"] is None:
            written["null"] += 1
            continue
        just = f'{d["justification"]} (p. {d["page"]}: "{d["quote"]}")'
        subprocess.run(["phd", "facet", "assign", "--topic-id", TOPIC,
                        "--paper-id", str(pid), "--axis", "setting_fulltext",
                        "--value", d["value"], "--justification", just,
                        "--assigned-by", "fulltext-pass"],
                       check=True, capture_output=True)
        written[d["value"]] += 1

    summary = {"decisions_read": len(decisions),
               "assignments_written": sum(n for v, n in written.items() if v != "null"),
               "undetermined": written["null"],
               "by_value": {v: n for v, n in written.items() if v != "null"},
               "borderline": sorted(p for p, d in decisions.items()
                                    if d.get("confidence") == "borderline")}
    (HERE / "ingest-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


def _self_check():
    """The matcher is the only thing standing between a paraphrased quote and
    the database, so it gets the one test in this directory. The page text below
    is a real two-column extraction: the other column is spliced into the middle
    of the sentence and the last word is hyphenated across the break."""
    page = ("pret linguistic cues like ex-       language models, we use "
            "zero-shot prompting and\npressions of uncertainty and certainty that "
            "are used         inject verbal and numerical markers into trivia ques-")
    pt = toks(page)
    _pages[(0, 0)] = (pt, {tuple(pt[i:i + n]) for i in range(len(pt))
                           for n in range(1, RUN + 1)})
    cases = [
        (True, "we use zero-shot prompting and inject verbal and numerical "
               "markers into trivia question prompts",
         "a quote split by a column splice must match"),
        (False, "the authors insert certainty and uncertainty cues into their questions",
         "a paraphrase reusing the vocabulary must not match"),
        (False, "into trivia we use numerical and verbal markers zero-shot",
         "reordered words must not match"),
        (False, "we use zero-shot prompting and fine-tune on a held-out split of MMLU",
         "a real opening welded to an invented tail must not match"),
    ]
    for want, quote, why in cases:
        assert quote_is_on_page(0, 0, quote) == want, why
    print("self-check ok")


if "--self-check" in sys.argv:
    _self_check()
else:
    main()
