#!/usr/bin/env python3
"""Identification: database search (strategy 1) and venue search (strategy 2).

Two Boolean queries, matched on title and abstract, on four libraries; one
venue query on 12 security venues through OpenAlex. Every record a query
matches is retrieved. A run that returns fewer records than the library says
match is not kept: its file is removed and the next invocation retries it, so
the run files on disk are all complete harvests.

Resumable. Usage: python3 scripts/10-search.py
"""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RUNS = os.path.join(ROOT, "coding", "search-runs")
START_YEAR = 2022

BIAS = ["cognitive bias", "cognitive biases", "heuristics and biases", "anchoring bias",
        "anchoring effect", "framing effect", "framing bias", "confirmation bias",
        "sycophancy", "sycophantic", "overconfidence", "position bias", "order bias",
        "verbosity bias", "self-preference", "authority bias", "bandwagon effect",
        "conformity", "sunk cost", "loss aversion", "status quo bias", "default effect",
        "conjunction fallacy", "base rate neglect", "availability heuristic",
        "representativeness heuristic", "decoy effect", "primacy effect", "recency bias",
        "irrationality", "behavioral economics"]
LLM = ["large language model", "large language models", "LLM", "LLMs", "ChatGPT",
       "language model", "language models"]
ATTACK = ["jailbreak", "jailbreaking", "jailbreaks", "prompt injection",
          "adversarial attack", "adversarial attacks", "red teaming", "red-teaming"]
PSY = ["persuasion", "persuasive", "psychological", "psychology", "social engineering",
       "manipulation", "cognitive", "authority", "deception"]

QUERIES = {"A": [BIAS, LLM], "B": [ATTACK, PSY, LLM]}

# OpenAlex source ids, resolved 2026-12-09 against the sources API. ESORICS is
# absent: its only source record holds 26 works. A stated gap.
VENUES = {"usenix-security": "S4306421123", "ieee-sp": "S4210233669", "euro-sp": "S4306418620",
          "ccs": "S4393917527", "asiaccs": "S4363609011", "ndss": "S4306420590",
          "acsac": "S4306417673", "satml": "S7407087861", "raid": "S7407088062",
          "computers-and-security": "S12529635", "tifs": "S61310614", "tdsc": "S133795288"}

# Each library's own ceiling in the CLI; a match set above it is reported as
# truncated and the run fails, it is never silently capped.
CEILING = {"arxiv": 30000, "openalex": 100000, "semantic": 100000, "pubmed": 10000}


def native(provider, groups):
    """One Boolean expression, AND of ORs, in the provider's syntax."""
    q = lambda t: '"%s"' % t
    if provider == "arxiv":
        return " AND ".join("(" + " OR ".join("ti:%s OR abs:%s" % (q(t), q(t)) for t in g) + ")" for g in groups)
    if provider == "openalex":
        return " AND ".join("(" + " OR ".join(q(t) for t in g) + ")" for g in groups)
    if provider == "semantic":
        return " + ".join("(" + " | ".join(q(t) for t in g) + ")" for g in groups)
    if provider == "pubmed":
        return " AND ".join("(" + " OR ".join(q(t) + "[tiab]" for t in g) + ")" for g in groups)
    raise ValueError(provider)


def run(name, provider, query, venue=None):
    out = os.path.join(RUNS, name + ".json")
    if os.path.exists(out) and os.path.getsize(out) > 0:
        print("skip  %s" % name); return True
    cmd = ["phd", "search", "-boolean", "-query", query, "-topic-id", TOPIC, "-providers", provider,
           "-max-results", str(CEILING[provider]), "-start-year", str(START_YEAR)]
    if venue:
        cmd += ["-venue", venue]
    print("run   %-28s ... " % name, end="", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        d = json.loads(r.stdout); p = d["providers"][0]
    except Exception:
        print("FAILED: %s" % (r.stderr.strip() or r.stdout.strip())[:200]); return False
    if p.get("error") or p.get("truncated") or (p["found"] == 0 and provider != "pubmed" and not venue):
        print("INCOMPLETE matched=%s found=%s %s - not kept, retried on the next run"
              % (p.get("matched"), p.get("found"), p.get("error", "")[:160])); return False
    d.pop("paper_ids", None)
    d["native_query"] = query
    json.dump(d, open(out, "w"), indent=1)
    print("matched=%d retrieved=%d" % (p["matched"], p["found"])); return True


env = dict(l.strip().split("=", 1) for l in open(os.path.join(HERE, "ids.env")) if "=" in l)
TOPIC = env["TOPIC_ID"]
os.environ["PHD_ENV"] = os.path.join(ROOT, "phd.env")
os.environ["EPT_DATA"] = os.path.join(ROOT, "data")
os.makedirs(RUNS, exist_ok=True)

ok = True
for label, groups in QUERIES.items():
    for provider in ("pubmed", "arxiv", "semantic", "openalex"):
        ok &= run("%s-%s" % (label, provider), provider, native(provider, groups))
        time.sleep(3)
for vname, vid in VENUES.items():
    ok &= run("V-%s" % vname, "openalex", native("openalex", [LLM]), venue=vid)
    time.sleep(2)

rows = []
for f in sorted(os.listdir(RUNS)):
    if f.endswith(".json"):
        p = json.load(open(os.path.join(RUNS, f)))["providers"][0]
        rows.append((f[:-5], p["matched"], p["found"]))
print("\n%-28s %8s %9s" % ("run", "matched", "retrieved"))
for r in rows:
    print("%-28s %8d %9d" % r)
print("%d of %d runs complete" % (len(rows), len(QUERIES) * 4 + len(VENUES)))
sys.exit(0 if ok else 1)
