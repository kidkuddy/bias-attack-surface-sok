#!/usr/bin/env python3
"""Validate the full-text codes, verify their quotes, and write them to the
database.

Checks, per paper:
  - every axis value is in the scheme (or null on an ineligible paper);
  - each quote is found in the paper's text file: exactly after collapsing
    whitespace and line-end hyphens, or with at least 60% of its 4-word
    sequences present (two-column PDF extractions interleave lines, so a
    sentence copied from one column is often split in the file);
  - papers whose extracted text is byte-identical are one paper listed twice:
    the lower id is kept and the other dropped as a duplicate.

Writes coding/coding/codes-all.json, eligible-bias.json (snowball seeds),
proposed-values.json, quote-check.json and coding-summary.json, then records
eligibility decisions and facet assignments with the phd CLI (idempotent).

Run:  python3 scripts/70-ingest-coding.py [--check]
"""
import collections, glob, hashlib, json, os, pathlib, re, sqlite3, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "coding" / "coding"
os.environ["PHD_ENV"] = str(ROOT / "phd.env"); os.environ["EPT_DATA"] = str(ROOT / "data")
TOPIC = dict(l.strip().split("=", 1) for l in open(ROOT / "scripts" / "ids.env"))["TOPIC_ID"]
CODER = "agent:coder"

AXES = {
 "bias": ["sycophancy", "authority_deference", "conformity_social_proof", "persuasion_multiple_principles",
          "consistency_commitment", "framing_anchoring", "llm_judge_biases", "overconfidence", "other_named",
          "several_biases", "none_named"],
 "threat": ["jailbreak_safety_bypass", "prompt_injection_agent_hijack", "judge_or_decision_manipulation",
            "misinformation_or_harmful_answer_by_pressure", "multi_agent_propagation", "data_or_memory_leakage",
            "poisoning_or_backdoor", "adversarial_input_evasion", "other"],
 "adversary": ["named_attacker", "pressure_only"],
 "evidence": ["asserted", "demonstrated_exploit", "exploit_against_defended_system"],
 "external_defence": ["yes", "no"],
 "mitigation": ["none", "prompt", "finetuning", "decoding_architectural", "multi_agent_process", "detection_only", "system_design"],
 "adversarial_eval": ["yes", "no", "not_applicable"],
 "attack_position": ["answering_model", "judge_or_guardrail", "tool_using_agent", "multi_agent"],
}
PROV = json.load(open(D / "amendment-04-recodes.json"))
for _ax, _vals in PROV["new_values"].items():   # amendment 04
    AXES[_ax] += [v for v in _vals if v not in AXES[_ax]]
DB_AXIS = {"bias": "bias_v2"}   # the frozen 13-value axis keeps the name `bias` in the database


def squash(s):
    return re.sub(r"\s+", " ", re.sub(r"-\s*\n\s*", "", s or "")).strip().lower()


def words(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).split()


def quote_ok(quote, text_sq, text_words):
    if not quote:
        return None
    if squash(quote) in text_sq:
        return "exact"
    q = words(quote)
    grams = [" ".join(q[i:i + 4]) for i in range(max(1, len(q) - 3))]
    frac = sum(g in text_words for g in grams) / len(grams)
    return "fuzzy" if frac >= 0.6 else "FAILED %.2f" % frac


problems, rows, texts = [], [], {}
for bf in sorted(glob.glob(str(D / "batches" / "code-*.json"))):
    name = os.path.basename(bf)
    batch = json.load(open(bf))["papers"]
    cf = D / "codes" / name
    if not cf.exists():
        problems.append("%s: no codes file" % name); continue
    try:
        codes = {c["paper_id"]: c for c in json.load(open(cf))["papers"]}
    except Exception as e:
        problems.append("%s: unreadable (%s)" % (name, e)); continue
    for p in batch:
        pid = p["paper_id"]
        c = codes.get(pid)
        if not c:
            problems.append("%s/%d: not coded" % (name, pid)); continue
        raw = open(p["text_path"], errors="ignore").read()
        texts[pid] = hashlib.sha1(raw.encode()).hexdigest()
        c = dict(c, batch=name, title=p["title"], year=p["year"])
        for ax, val in PROV["recodes"].get(str(pid), {}).items():
            c[ax + "_as_coded"] = c.get(ax); c[ax] = val
        if str(pid) in PROV.get("exclusions", {}):   # eligible to the coder, excluded by the first author
            c["eligible_as_coded"] = c.get("eligible"); c["eligible"] = "no"; c["ineligible_reason"] = PROV["exclusions"][str(pid)]
        if c.get("eligible") == "yes":
            for ax, vals in AXES.items():
                if c.get(ax) not in vals:
                    problems.append("%s/%d: %s=%r" % (name, pid, ax, c.get(ax)))
            sq, tw = squash(raw), " ".join(words(raw))
            c["quote_check"] = {k: quote_ok(c.get(k + "_quote"), sq, tw) for k in ("bias", "threat", "evidence")}
            if c.get("bias") != "none_named" and not c.get("bias_quote"):
                problems.append("%s/%d: bias named with no quote" % (name, pid))
        elif c.get("eligible") == "no":
            if not c.get("ineligible_reason"):
                problems.append("%s/%d: ineligible with no reason" % (name, pid))
        else:
            problems.append("%s/%d: eligible=%r" % (name, pid, c.get("eligible")))
        rows.append(c)

# identical text files: one paper listed twice
by_hash = collections.defaultdict(list)
for r in rows:
    by_hash[texts[r["paper_id"]]].append(r["paper_id"])
dups = {pid: min(g) for g in by_hash.values() if len(g) > 1 for pid in g if pid != min(g)}
for r in rows:
    r["duplicate_of"] = dups.get(r["paper_id"])

failed = [(r["paper_id"], k, v) for r in rows for k, v in (r.get("quote_check") or {}).items() if v and v.startswith("FAILED")]
print("%d papers coded, %d problems, %d quotes failed verification, %d duplicate texts"
      % (len(rows), len(problems), len(failed), len(dups)))
for p in problems[:40]:
    print("  " + p)
if problems or "--check" in sys.argv:
    for f in failed[:20]:
        print("  quote", f)
    sys.exit(1 if problems else 0)

live = [r for r in rows if not r["duplicate_of"]]
elig = [r for r in live if r["eligible"] == "yes"]
sample = json.load(open(ROOT / "coding" / "fulltext" / "sample-summary.json"))
miss_ids = set(sample["miss_ids"])
for r in live:
    r["stratum"] = "miss_rate_sample" if r["paper_id"] in miss_ids else "bias_named_at_screening"
main = [r for r in elig if r["stratum"] != "miss_rate_sample"]
proposed = [{"paper_id": r["paper_id"], "title": r["title"], **r["proposed_value"]} for r in elig if isinstance(r.get("proposed_value"), dict)]
qc = collections.Counter(v.split()[0] for r in elig for v in r["quote_check"].values() if v)
summary = {
 "coded": len(rows), "duplicate_texts_dropped": len(dups), "eligible": len(elig), "ineligible": len(live) - len(elig),
 "eligible_main_stratum": len(main), "eligible_naming_a_bias_main": sum(1 for r in main if r["bias"] != "none_named"),
 "miss_rate_sample": {"coded": sum(1 for r in live if r["stratum"] == "miss_rate_sample"),
                      "eligible": sum(1 for r in elig if r["stratum"] == "miss_rate_sample"),
                      "bias_found_in_full_text": sum(1 for r in elig if r["stratum"] == "miss_rate_sample" and r["bias"] != "none_named")},
 "quotes": dict(qc), "low_confidence": sum(1 for r in elig if r.get("confidence") == "low"),
 "proposed_values": len(proposed),
 "by_axis_main": {ax: dict(collections.Counter(r[ax] for r in main).most_common()) for ax in AXES},
}
json.dump(rows, open(D / "codes-all.json", "w"), indent=1)
json.dump(sorted(r["paper_id"] for r in elig if r["bias"] != "none_named"), open(D / "eligible-bias.json", "w"))
json.dump(proposed, open(D / "proposed-values.json", "w"), indent=1)
json.dump([{"paper_id": a, "axis": b, "result": c} for a, b, c in failed], open(D / "quote-check.json", "w"), indent=1)
json.dump(summary, open(D / "coding-summary.json", "w"), indent=1)

con = sqlite3.connect(str(ROOT / "data" / "phd.sqlite"))
el2 = con.execute("select id from criteria where text like 'EL2:%'").fetchone()[0]
done_e = {r[0]: r[1] for r in con.execute("select paper_id, decision from screening_decisions where stage!='screening' and decided_by=?", (CODER,))}
done_f = {(r[0], r[1]): r[2] for r in con.execute("select paper_id, axis, value from facet_assignments where assigned_by=?", (CODER,))}
con.close()


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("failed: %s\n%s" % (" ".join(cmd[:6]), r.stderr.strip()[:300]))


for r in live:
    pid = str(r["paper_id"])
    want = "include" if r["eligible"] == "yes" else "exclude"
    if done_e.get(r["paper_id"]) != want:
        reason = r["ineligible_reason"] if r["eligible"] == "no" else "Full text confirms an attack, defence or pressure condition on an LLM system."
        run(["phd", "eligibility", "-topic-id", TOPIC, "-paper-id", pid, "-decision", "include" if r["eligible"] == "yes" else "exclude",
             "-criteria-ids", str(el2), "-reason", reason, "-decided-by", CODER]
            + (["-supersede"] if r["paper_id"] in done_e else []))
    if r["eligible"] != "yes":
        for (dp, dbax) in [k for k in done_f if k[0] == r["paper_id"]]:   # excluded after coding: its codes leave the database
            run(["phd", "facet", "rm", "-topic-id", TOPIC, "-paper-id", pid, "-axis", dbax])
        continue
    for ax in AXES:
        dbax = DB_AXIS.get(ax, ax)
        have = done_f.get((r["paper_id"], dbax))
        if have == r[ax]:
            continue
        if have is not None:   # the code changed since it was stored (a recode): replace, never keep two values on an axis
            run(["phd", "facet", "rm", "-topic-id", TOPIC, "-paper-id", pid, "-axis", dbax])
        just = r.get(ax + "_quote") or ("Coded from full text; see coding/coding/codes-all.json (batch %s)." % r["batch"])
        run(["phd", "facet", "assign", "-topic-id", TOPIC, "-paper-id", pid, "-axis", dbax, "-value", r[ax],
             "-justification", just[:900], "-assigned-by", CODER])
print(json.dumps({k: v for k, v in summary.items() if k != "by_axis_main"}, indent=1))
