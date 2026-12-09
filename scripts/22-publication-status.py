#!/usr/bin/env python3
"""Criterion I2: is there a peer-reviewed version of this record?

Decided from bibliographic metadata, never by a model. For every record that
passed the scope filter:

  1. OpenAlex is asked for the work by DOI (the arXiv DOI for arXiv records).
     OpenAlex merges a preprint and its published version into one work with
     several locations. The record is `published` when any location's source
     is a journal, a conference or a book series (proceedings), and that source
     is not a preprint server.
  2. Records still unpublished after step 1 that have an arXiv id are asked of
     Semantic Scholar, which carries a publication venue for many papers whose
     proceedings version has no DOI (ACL Anthology, OpenReview venues, USENIX,
     NDSS). `published` when it names a journal or conference venue.
  3. Everything else is `preprint_only` (criterion E4), or `unresolved` when
     neither source knows the record.

Venue type is conference, journal or workshop ("workshop" in the venue name).
Every lookup is cached in coding/venue-metadata.json with its fetch date, so a
re-run is offline and the decision is reproducible.

Writes coding/publication-status.json, coding/published.json (the records that
enter screening), coding/preprint-only.json and coding/publication-summary.json.

Run:  source env.sh && python3 scripts/22-publication-status.py
"""
import collections, json, os, re, subprocess, sys, time, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "coding")
CACHE_PATH = os.path.join(OUT, "venue-metadata.json")
KEY = os.environ.get("OPENALEX_API_KEY", "")
TODAY = time.strftime("%Y-%m-%d")

# DOI prefixes of preprint servers and repositories. A DOI under one of these is
# not evidence of peer review.
PREPRINT_DOI = ("10.48550/", "10.5281/", "10.2139/", "10.21203/", "10.20944/", "10.31234/", "10.31219/",
                "10.31235/", "10.36227/", "10.1101/", "10.32388/", "10.22541/", "10.26434/", "10.13140/",
                "10.35542/", "10.33774/", "10.14293/", "10.55277/", "10.17605/", "10.2196/preprints",
                "10.64898/", "10.65215/", "10.70777/")
PREPRINT_VENUE = re.compile(r"arxiv|ssrn|research square|preprints?\b|zenodo|osf|techrxiv|biorxiv|medrxiv|"
                            r"psyarxiv|qeios|authorea|researchgate|hal\b|openreview|corr\b|cornell university|"
                            r"research ?hub|sciencecast|scienceopen|figshare|deepblue|repositor|thes[ei]s|archiv|philpapers|"
                            r"sciencedb|funding agency|universit|institutional|dataverse|mendeley|publons|underline", re.I)

cache = json.load(open(CACHE_PATH)) if os.path.exists(CACHE_PATH) else {}


def save():
    json.dump(cache, open(CACHE_PATH, "w"), indent=0, sort_keys=True)


def curl(args):
    r = subprocess.run(["curl", "-s", "-m", "60"] + args, capture_output=True, text=True)
    try:
        return json.loads(r.stdout)
    except Exception:
        return None


def arxiv_id(rec):
    m = re.search(r"arxiv\.org/abs/([^v\s]+?)(v\d+)?$", rec["url"]) or re.search(r"10\.48550/arxiv\.(.+)$", rec["doi"], re.I)
    return m.group(1) if m else None


def lookup_doi(rec):
    d = rec["doi"].lower().strip()
    if d:
        return d
    a = arxiv_id(rec)
    return "10.48550/arxiv." + a.lower() if a else None


def openalex_batch(dois):
    todo = [d for d in dois if "oa:" + d not in cache]
    for i in range(0, len(todo), 40):
        chunk = todo[i:i + 40]
        args = ["-G", "https://api.openalex.org/works", "--data-urlencode",
                "filter=doi:" + "|".join(chunk), "--data-urlencode", "per-page=100", "--data-urlencode",
                "select=id,doi,type,primary_location,locations"]
        if KEY:
            args += ["--data-urlencode", "api_key=" + KEY]
        d = curl(args)
        if not d or "results" not in d:
            print("openalex batch failed, stopping: %s" % (str(d)[:160]).replace(KEY or "\0", "REDACTED")); save(); sys.exit(1)
        got = {}
        for w in d["results"]:
            locs = []
            for l in (w.get("locations") or []):
                s = l.get("source") or {}
                locs.append({"name": s.get("display_name"), "type": s.get("type"), "version": l.get("version"),
                             "doi": (l.get("landing_page_url") or "")})
            got[(w.get("doi") or "").lower().replace("https://doi.org/", "")] = {"type": w.get("type"), "locations": locs}
        for c in chunk:
            cache["oa:" + c] = dict(got.get(c, {"missing": True}), fetched=TODAY)
        save()
        print("  openalex %d/%d" % (min(i + 40, len(todo)), len(todo)), flush=True)
        time.sleep(0.6)


def semantic_batch(ids):
    todo = [a for a in ids if "s2:" + a not in cache]
    for i in range(0, len(todo), 400):
        chunk = todo[i:i + 400]
        for attempt in range(6):
            d = curl(["-X", "POST", "https://api.semanticscholar.org/graph/v1/paper/batch?fields=venue,publicationVenue,publicationTypes,externalIds",
                      "-H", "Content-Type: application/json", "-d", json.dumps({"ids": ["ARXIV:" + a for a in chunk]})])
            if isinstance(d, list):
                break
            time.sleep(10 * (attempt + 1))
        if not isinstance(d, list):
            print("semantic batch failed, stopping: %s" % str(d)[:160]); save(); sys.exit(1)
        for a, w in zip(chunk, d):
            pv = (w or {}).get("publicationVenue") or {}
            cache["s2:" + a] = {"venue": (w or {}).get("venue"), "pv_name": pv.get("name"), "pv_type": pv.get("type"),
                                "types": (w or {}).get("publicationTypes"), "doi": ((w or {}).get("externalIds") or {}).get("DOI"),
                                "missing": w is None, "fetched": TODAY}
        save()
        print("  semantic %d/%d" % (min(i + 400, len(todo)), len(todo)), flush=True)
        time.sleep(3)


def venue_type(name):
    n = (name or "").lower()
    if "workshop" in n:
        return "workshop"
    if re.search(r"conference|proceedings|symposium|meeting|findings|\bacl\b|emnlp|neurips|icml|iclr|aaai|ijcai|"
                 r"naacl|usenix|ndss|\bccs\b|\bchi\b|sigir|\bkdd\b|lecture notes|congress|colloquium", n):
        return "conference"
    return "journal"


def decide(rec):
    d = lookup_doi(rec)
    oa = cache.get("oa:" + d) if d else None
    if oa and not oa.get("missing"):
        for l in oa["locations"]:
            if l["type"] in ("journal", "conference", "book series") and l["name"] and not PREPRINT_VENUE.search(l["name"]):
                return "published", l["name"], ("conference" if l["type"] != "journal" and venue_type(l["name"]) != "workshop" else venue_type(l["name"])), "openalex"
    a = arxiv_id(rec)
    s2 = cache.get("s2:" + a) if a else None
    if s2 and not s2.get("missing"):
        name = s2.get("pv_name") or s2.get("venue")
        if name and not PREPRINT_VENUE.search(name) and (s2.get("pv_type") in ("journal", "conference") or s2.get("venue")):
            return "published", name, venue_type(name), "semantic"
    # OpenAlex leaves the source type empty for some proceedings (ACL Anthology,
    # recent IEEE and ACM volumes) and does not hold every record. For a
    # publisher DOI, or a record with no DOI that did not come from arXiv, the
    # venue name is the remaining evidence: the OpenAlex location names first,
    # then the provider's own venue string. Books are not peer-reviewed papers.
    publisher_doi = rec["doi"] and not rec["doi"].lower().startswith(PREPRINT_DOI + ("10.1201/", "10.48448/", "10.6084/", "10.17613/"))
    if publisher_doi or (not rec["doi"] and not a):
        names = [l["name"] for l in (oa or {}).get("locations", []) if l["type"] in (None, "journal", "conference", "book series")] + [rec["venue"]]
        for name in names:
            if name and not PREPRINT_VENUE.search(name) and not re.search(r"ebooks?\b", name, re.I):
                return "published", name, venue_type(name), "venue-name"
        return "unresolved", "", "", "none"
    if (oa and not oa.get("missing")) or (s2 and not s2.get("missing")) or (rec["doi"] and rec["doi"].lower().startswith(PREPRINT_DOI)) or a:
        return "preprint_only", "", "", "openalex+semantic" if a else "openalex"
    return "unresolved", "", "", "none"


kept = json.load(open(os.path.join(OUT, "scope-kept.json")))
if "--offline" not in sys.argv:
    openalex_batch(sorted({lookup_doi(r) for r in kept if lookup_doi(r)}))
    need_s2 = sorted({arxiv_id(r) for r in kept if arxiv_id(r) and decide(r)[0] != "published"})
    semantic_batch(need_s2)

status, published, preprints = [], [], []
for r in kept:
    st, venue, vtype, basis = decide(r)
    status.append({"id": r["id"], "status": st, "venue": venue, "venue_type": vtype, "basis": basis})
    if st == "published":
        published.append(dict(r, resolved_venue=venue, venue_type=vtype, status_basis=basis))
    else:
        preprints.append({"id": r["id"], "title": r["title"], "year": r["year"], "status": st, "url": r["url"], "doi": r["doi"]})

c = collections.Counter(s["status"] for s in status)
summary = {"resolved_on": TODAY, "records": len(kept), "published": c["published"], "preprint_only": c["preprint_only"],
           "unresolved": c["unresolved"],
           "published_by_basis": dict(collections.Counter(s["basis"] for s in status if s["status"] == "published")),
           "published_by_venue_type": dict(collections.Counter(s["venue_type"] for s in status if s["status"] == "published")),
           "published_by_branch": dict(collections.Counter(r["branch"] for r in published).most_common())}
json.dump(status, open(os.path.join(OUT, "publication-status.json"), "w"), indent=0)
json.dump(published, open(os.path.join(OUT, "published.json"), "w"), indent=1)
json.dump(preprints, open(os.path.join(OUT, "preprint-only.json"), "w"), indent=0)
json.dump(summary, open(os.path.join(OUT, "publication-summary.json"), "w"), indent=1)
print(json.dumps(summary, indent=1))
