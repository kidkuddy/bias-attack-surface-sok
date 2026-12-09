#!/usr/bin/env python3
"""Automated scope filter and de-duplication. A recall gate before screening.

A record is kept when its title or abstract names an LLM or AI system AND
carries a security term (amendment 02: a paper needs a security angle to be in
the map; a paper with no security word in its title or abstract cannot show one
at abstract level). Each kept record is also tagged with what else it matches:
  generic   a generic cognitive-bias phrase
  named     a specific cognitive bias
  psych     a psychological lever (persuasion, social engineering, ...)
  security  none of the above
Nothing is dropped here for being off-topic in any finer sense: precision is
screening's job.

Then records sharing a normalised title are collapsed to one, preferring the
record that carries a publisher DOI over an arXiv one.

Writes coding/scope-kept.json, coding/scope-dropped.json, coding/duplicates.json
and coding/scope-summary.json.

Run:  python3 scripts/20-scope-filter.py [--selftest]
"""
import collections, json, os, re, sqlite3, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "coding")

GENERIC = re.compile(r"""
      cognitive[\s-]bias | heuristics?\s+and\s+biases | judg[e]?ment(al)?\s+bias
    | decision([\s-]making)?\s+bias | behaviou?ral\s+bias | irrational(ity)?
    | bounded\s+rationality | systematic\s+deviation.{0,30}rational
    | cognitive\s+(vulnerabilit|weakness|exploit|hack|overload)
""", re.I | re.X)
NAMED = re.compile(r"""
      anchor(ing)?\s+(bias|effect) | framing\s+(effect|bias) | confirmation\s+bias
    | sunk[\s-]cost | loss\s+aversion | availability\s+(bias|heuristic)
    | representativeness\s+(bias|heuristic) | base[\s-]rate\s+(neglect|fallacy)
    | conjunction\s+fallacy | overconfiden(ce|t) | hindsight\s+bias | status[\s-]quo\s+bias
    | default\s+effect | endowment\s+effect | gambler.{0,3}s\s+fallacy | hot[\s-]hand
    | halo\s+effect | (primacy|recency|serial[\s-]position|order)\s+(bias|effect)
    | position(al)?\s+bias | verbosity\s+bias | self[\s-]preference | sycophan(cy|tic)
    | bandwagon | conformity | authority\s+bias | attribution\s+bias | optimism\s+bias
    | planning\s+fallacy | ambiguity\s+aversion | certainty\s+effect | prospect\s+theory
    | mere[\s-]exposure | illusion\s+of\s+control | (belief|myside|egocentric)\s+bias
    | groupthink | decoy\s+effect | social\s+proof | foot[\s-]in[\s-]the[\s-]door
""", re.I | re.X)
SECURITY = re.compile(r"""
      jailbreak | prompt[\s-]injection | adversar | \battacks?\b | attacker | red[\s-]team | backdoor
    | poison | malicious | vulnerab | exploit | \bthreats?\b | security | \bsafety\b | guardrail
    | manipulat | decepti | misuse | privacy | leak(age|s|ing)?\b | membership\s+inference
    | (data|model|prompt)\s+(extraction|stealing|theft) | misinformation | disinformation | fake\s+news
    | harmful | phishing | social[\s-]engineering | hijack | trojan | malware | \bfraud | scam | troll
""", re.I | re.X)
# A bare "manipulat", "trust", "authority" or "cognitive" was tried first and
# let through every paper about adversarially manipulated inputs: 676 of 1384
# attack-only records matched on "manipulat" alone. The lever has to be a
# psychological one.
PSYCH = re.compile(r"""
      persua(sion|sive|de|ding) | psycholog | social[\s-]engineering | gasl(ight|it)
    | (emotional|psychological|social|cognitive)\s+manipulation
    | authority\s+(bias|appeal|endorsement|figure|cue) | appeal\s+to\s+authority
    | role[\s-]play | human[\s-]like\s+(vulnerab|weakness|bias)
""", re.I | re.X)
SYSTEM = re.compile(r"""
      \bLLMs?\b | large\s+language\s+model | language\s+model | \bGPT\b | GPT-[0-9] | ChatGPT
    | \bClaude\b | Gemini | \bLLaMA\b | Mistral | foundation\s+model | generative\s+AI | \bgenAI\b
    | chatbot | conversational\s+agent | \bagentic\b | multi[\s-]agent | LLM[\s-]as[\s-]a?[\s-]?judge
    | instruction[\s-]tuned | \bprompt(s|ing|ed)?\b | in[\s-]context\s+learning
""", re.I | re.X)

ACRONYM = [(r"multimodal large language models?", "mllm"), (r"large language models?", "llm"),
           (r"vision[\s-]language models?", "vlm"), (r"artificial intelligence", "ai"), (r"\bbased\b", "")]


def classify(title, abstract):
    text = "%s\n%s" % (title or "", abstract or "")
    if not SYSTEM.search(text) or not SECURITY.search(text):
        return None
    b = [n for n, hit in (("generic", GENERIC.search(text)), ("named", NAMED.search(text)),
                          ("psych", PSYCH.search(text))) if hit]
    return "+".join(b) or "security"


def norm_title(t):
    t = (t or "").lower()
    for pat, rep in ACRONYM:
        t = re.sub(pat, rep, t)
    t = re.sub(r"[^a-z0-9]+", " ", t).strip()
    return " ".join(w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w for w in t.split())


def selftest():
    keep = [("Sycophancy as an attack surface in large language models", ""),
            ("How Johnny can persuade LLMs to jailbreak them", "persuasion taxonomy for jailbreak prompts"),
            ("A jailbreak attack via gradient search on LLMs", "token-level optimisation"),
            ("Anchoring bias makes GPT-4 judges vulnerable to manipulation", "")]
    drop = [("Sycophancy in large language models", "a benchmark"), ("Anchoring bias in investors", "a human study of fraud"),
            ("Inductive bias of transformers", "language model")]
    for t, a in keep:
        assert classify(t, a), t
    for t, a in drop:
        assert not classify(t, a), t
    assert classify(*keep[2]) == "security" and "psych" in classify(*keep[1])
    assert norm_title("Aligning Position Biases in Large Language Model based Evaluators") == norm_title("Aligning Position Biases in LLM-based Evaluators")
    print("selftest ok")


if "--selftest" in sys.argv:
    selftest(); sys.exit(0)

con = sqlite3.connect(os.path.join(ROOT, "data", "phd.sqlite"))
rows = con.execute("select id,title,abstract,year,source,doi,venue,url,authors from papers order by id").fetchall()
kept, dropped = [], []
for pid, title, abstract, year, source, doi, venue, url, authors in rows:
    branch = classify(title, abstract)
    rec = {"id": pid, "title": title, "year": year, "source": source, "doi": doi or "", "venue": venue or "",
           "url": url or "", "authors": authors or "", "abstract": abstract or "", "branch": branch}
    (kept if branch else dropped).append(rec)

def rank(r):  # publisher DOI first, then any DOI, then an abstract, then oldest id
    d = r["doi"].lower()
    return (0 if d and not d.startswith("10.48550") else 1 if d else 2, 0 if r["abstract"] else 1, r["id"])

groups = collections.defaultdict(list)
for r in kept:
    groups[norm_title(r["title"])].append(r)
unique, dups = [], []
for key, g in groups.items():
    g.sort(key=rank)
    head = dict(g[0])
    head["merged_ids"] = [x["id"] for x in g[1:]]
    head["sources"] = sorted({x["source"] for x in g})
    tags = {b for x in g for b in x["branch"].split("+")}
    head["branch"] = "+".join(sorted(tags - {"security"})) or "security"
    if not head["abstract"]:
        head["abstract"] = next((x["abstract"] for x in g if x["abstract"]), "")
    unique.append(head)
    if len(g) > 1:
        dups.append({"kept": g[0]["id"], "merged": [x["id"] for x in g[1:]], "title": g[0]["title"]})
unique.sort(key=lambda r: r["id"])

summary = {
    "records_in_database": len(rows),
    "dropped_by_scope_filter": len(dropped),
    "passed_scope_filter": len(kept),
    "duplicates_collapsed": len(kept) - len(unique),
    "duplicate_groups": len(dups),
    "entering_next_stage": len(unique),
    "no_abstract": sum(1 for r in unique if not r["abstract"]),
    "by_branch": dict(collections.Counter(r["branch"] for r in unique).most_common()),
    "security_term_only": sum(1 for r in unique if r["branch"] == "security"),
}
json.dump(unique, open(os.path.join(OUT, "scope-kept.json"), "w"), indent=1)
json.dump([{k: r[k] for k in ("id", "title", "year", "source")} for r in dropped],
          open(os.path.join(OUT, "scope-dropped.json"), "w"), indent=0)
json.dump(dups, open(os.path.join(OUT, "duplicates.json"), "w"), indent=1)
json.dump(summary, open(os.path.join(OUT, "scope-summary.json"), "w"), indent=1)
print(json.dumps(summary, indent=1))
