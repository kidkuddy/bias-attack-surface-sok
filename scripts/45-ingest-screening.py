#!/usr/bin/env python3
"""Validate the screeners' decision files and write them to the database.

Nothing is written unless every batch that has a decision file passes:
  - the decision ids equal the batch ids, one decision each;
  - decision is include or exclude; criteria are known labels;
  - an exclude cites exactly one criterion; the reason is a real sentence.

Writes coding/screening/screening-includes.json (with security_kind and bias_named) and
coding/screening/screening-summary.json. Idempotent: a paper already decided by
this reviewer is skipped.

Run:  python3 scripts/45-ingest-screening.py [--check]
"""
import collections, glob, json, os, sqlite3, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "coding", "screening")
os.environ["PHD_ENV"] = os.path.join(ROOT, "phd.env")
os.environ["EPT_DATA"] = os.path.join(ROOT, "data")
TOPIC = dict(l.strip().split("=", 1) for l in open(os.path.join(ROOT, "scripts", "ids.env")))["TOPIC_ID"]
REVIEWER = "agent:screener-v3"   # round 1 (guide v1-v2) is in the database as agent:screener

crit = json.loads(subprocess.run(["phd", "criterion", "list", "-topic-id", TOPIC], capture_output=True, text=True).stdout)["criteria"]
LABEL = {c["text"].split(":")[0]: c["id"] for c in crit if c.get("stage") == "screening"}

problems, decisions, missing = [], [], []
for bf in sorted(glob.glob(os.path.join(S, "batches", "screen-*.json"))):
    name = os.path.basename(bf)
    df = os.path.join(S, "decisions", name)
    batch = json.load(open(bf))["records"]
    if not os.path.exists(df):
        missing.append(name); continue
    try:
        ds = json.load(open(df))["decisions"]
    except Exception as e:
        problems.append("%s: unreadable (%s)" % (name, e)); continue
    want, got = {r["paper_id"] for r in batch}, [d.get("paper_id") for d in ds]
    if set(got) != want or len(got) != len(set(got)):
        problems.append("%s: ids differ (missing %d, extra %d, repeated %d)"
                        % (name, len(want - set(got)), len(set(got) - want), len(got) - len(set(got))))
    for d in ds:
        pid = d.get("paper_id")
        if d.get("decision") not in ("include", "exclude"):
            problems.append("%s/%s: decision %r" % (name, pid, d.get("decision")))
        cs = d.get("criteria") or []
        if not cs or any(c not in LABEL for c in cs):
            problems.append("%s/%s: criteria %r" % (name, pid, cs))
        if d.get("decision") == "exclude" and len(cs) != 1:
            problems.append("%s/%s: an exclude cites one criterion, got %r" % (name, pid, cs))
        if len((d.get("reason") or "").split()) < 5:
            problems.append("%s/%s: reason too short" % (name, pid))
        if not isinstance(d.get("bias_named"), bool):
            problems.append("%s/%s: bias_named not boolean" % (name, pid))
        kinds = ("attack_on_llm", "llm_misuse", "llm_for_security")
        if (d.get("decision") == "include") != (d.get("security_kind") in kinds):
            problems.append("%s/%s: security_kind %r on a %s" % (name, pid, d.get("security_kind"), d.get("decision")))
        decisions.append(dict(d, batch=name))

print("%d decision files, %d batches without one, %d decisions, %d problems"
      % (len(glob.glob(os.path.join(S, "decisions", "*.json"))), len(missing), len(decisions), len(problems)))
for p in problems[:40]:
    print("  " + p)
if problems or "--check" in sys.argv:
    sys.exit(1 if problems else 0)

con = sqlite3.connect(os.path.join(ROOT, "data", "phd.sqlite"))
done = {r[0] for r in con.execute(
    "select paper_id from screening_decisions where topic_id=? and stage='screening' and decided_by=?", (TOPIC, REVIEWER))}
con.close()
written = 0
for d in decisions:
    if d["paper_id"] in done:
        continue
    r = subprocess.run(["phd", "screen", "-topic-id", TOPIC, "-paper-id", str(d["paper_id"]), "-decision", d["decision"],
                        "-criteria-ids", ",".join(str(LABEL[c]) for c in d["criteria"]),
                        "-reason", d["reason"], "-decided-by", REVIEWER], capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("phd screen failed on %s: %s" % (d["paper_id"], r.stderr.strip()[:200]))
    written += 1

inc = [d for d in decisions if d["decision"] == "include"]
exc = collections.Counter(d["criteria"][0] for d in decisions if d["decision"] == "exclude")
summary = {"screened": len(decisions), "included": len(inc), "excluded": len(decisions) - len(inc),
           "excluded_by_criterion": dict(exc.most_common()),
           "bias_named": sum(1 for d in inc if d["bias_named"]),
           "by_security_kind": dict(collections.Counter(d["security_kind"] for d in inc).most_common()),
           "bias_named_by_kind": dict(collections.Counter(d["security_kind"] for d in inc if d["bias_named"]).most_common()),
           "low_confidence": sum(1 for d in decisions if d.get("confidence") == "low"),
           "batches_missing": missing, "written_to_db_this_run": written}
json.dump(inc, open(os.path.join(S, "screening-includes.json"), "w"), indent=1)
json.dump(summary, open(os.path.join(S, "screening-summary.json"), "w"), indent=1)
print(json.dumps(summary, indent=1))
