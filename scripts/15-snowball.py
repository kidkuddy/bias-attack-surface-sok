#!/usr/bin/env python3
"""Identification, strategy 3 of 3: backward and forward snowballing.

Seeds: every paper that full-text coding found eligible and that names a bias
of the model (coding/coding/eligible-bias.json). One iteration, both
directions, through OpenAlex: the works a seed references, and the works that
cite it. A candidate is new when no record in the database has the same
normalised title. New candidates from 2022 on are inserted into the database
with source 'openalex-snowball' and then pass through exactly the same scope
filter, publication-status rule and screening guide as the database search.

Every OpenAlex response is cached in coding/snowball/cache.json.

Run:  source env.sh && python3 scripts/15-snowball.py
"""
import collections, json, os, pathlib, re, sqlite3, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "coding" / "snowball"; OUT.mkdir(parents=True, exist_ok=True)
KEY = os.environ.get("OPENALEX_API_KEY", "")
if not KEY:
    sys.exit("OPENALEX_API_KEY not set: source env.sh first (cursor paging needs it)")
YEAR_FLOOR = 2022
FIELDS = "id,doi,title,publication_year,type,authorships,primary_location,abstract_inverted_index,referenced_works"
CACHE_PATH = OUT / "cache.json"
cache = json.load(open(CACHE_PATH)) if CACHE_PATH.exists() else {}
requests = 0


def get(params, path="works"):
    global requests
    args = ["curl", "-s", "-m", "60", "-G", "https://api.openalex.org/" + path, "--data-urlencode", "api_key=" + KEY]
    for k, v in params.items():
        args += ["--data-urlencode", "%s=%s" % (k, v)]
    for attempt in range(5):
        r = subprocess.run(args, capture_output=True, text=True)
        requests += 1
        try:
            d = json.loads(r.stdout)
            if "error" not in d:
                return d
            err = str(d.get("error"))[:120]
        except Exception:
            err = "unparseable response"
        time.sleep(3 * (attempt + 1))
    sys.exit("OpenAlex failed after retries: " + err.replace(KEY, "REDACTED"))


def slim(w):
    inv = w.get("abstract_inverted_index") or {}
    words = sorted((p, t) for t, ps in inv.items() for p in ps)
    src = ((w.get("primary_location") or {}).get("source") or {})
    return {"oa": w["id"].rsplit("/", 1)[-1], "doi": (w.get("doi") or "").replace("https://doi.org/", "").lower(),
            "title": w.get("title") or "", "year": w.get("publication_year"), "type": w.get("type"),
            "authors": "; ".join(a["author"]["display_name"] for a in (w.get("authorships") or [])[:12] if a.get("author")),
            "venue": src.get("display_name") or "", "abstract": " ".join(t for _, t in words),
            "refs": [x.rsplit("/", 1)[-1] for x in (w.get("referenced_works") or [])]}


def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()


con = sqlite3.connect(str(ROOT / "data" / "phd.sqlite"))
topic = dict(l.strip().split("=", 1) for l in open(ROOT / "scripts" / "ids.env"))["TOPIC_ID"]
seeds = json.load(open(ROOT / "coding" / "coding" / "eligible-bias.json"))
rows = {r[0]: r for r in con.execute("select id, doi, title, url from papers")}

# 1. resolve each seed to an OpenAlex work
seed_works, unresolved = {}, []
for pid in seeds:
    _, doi, title, url = rows[pid]
    k = "seed:%d" % pid
    if k not in cache:
        w = None
        m = re.search(r"arxiv\.org/abs/([^v\s]+)", url or "")
        for cand in filter(None, [doi, "10.48550/arxiv." + m.group(1) if m else None]):
            d = get({"filter": "doi:" + cand.lower(), "select": FIELDS})
            if d["results"]:
                w = slim(d["results"][0]); break
        if not w:
            d = get({"filter": "title.search:" + re.sub(r"[^\w\s]", " ", title)[:200], "select": FIELDS, "per-page": 5})
            for x in d["results"]:
                if norm(x.get("title")) == norm(title):
                    w = slim(x); break
        cache[k] = w
        json.dump(cache, open(CACHE_PATH, "w"))
    if cache[k]:
        seed_works[pid] = cache[k]
    else:
        unresolved.append(pid)
print("seeds %d, resolved in OpenAlex %d, unresolved %d" % (len(seeds), len(seed_works), len(unresolved)), flush=True)

# 2. backward: referenced works, fetched in batches
cands, via = {}, collections.defaultdict(set)
ref_ids = sorted({r for w in seed_works.values() for r in w["refs"]})
todo = [r for r in ref_ids if "w:" + r not in cache]
for i in range(0, len(todo), 50):
    chunk = todo[i:i + 50]
    d = get({"filter": "openalex_id:" + "|".join(chunk), "select": FIELDS, "per-page": 100})
    got = {x["id"].rsplit("/", 1)[-1]: slim(x) for x in d["results"]}
    for c in chunk:
        cache["w:" + c] = got.get(c)
    json.dump(cache, open(CACHE_PATH, "w"))
for pid, w in seed_works.items():
    for r in w["refs"]:
        x = cache.get("w:" + r)
        if x:
            cands[x["oa"]] = x; via[x["oa"]].add("backward")
print("backward: %d referenced works" % len(ref_ids), flush=True)

# 3. forward: works citing each seed
for pid, w in seed_works.items():
    k = "cites:" + w["oa"]
    if k not in cache:
        acc, cursor = [], "*"
        while cursor:
            d = get({"filter": "cites:%s,from_publication_date:%d-01-01" % (w["oa"], YEAR_FLOOR), "select": FIELDS,
                     "per-page": 200, "cursor": cursor})
            acc += [slim(x) for x in d["results"]]
            cursor = d["meta"].get("next_cursor") if d["results"] else None
            time.sleep(0.3)
        cache[k] = acc
        json.dump(cache, open(CACHE_PATH, "w"))
    for x in cache[k]:
        cands[x["oa"]] = x; via[x["oa"]].add("forward")
print("forward done; %d distinct candidates; %d OpenAlex requests this run" % (len(cands), requests), flush=True)

# 4. drop the known and the old, insert the rest
known = {norm(r[2]) for r in rows.values()}
new, c = [], collections.Counter()
seen_titles = set()
for oa, x in cands.items():
    t = norm(x["title"])
    if not t:
        c["no_title"] += 1
    elif (x["year"] or 0) < YEAR_FLOOR:
        c["before_%d" % YEAR_FLOOR] += 1
    elif t in known:
        c["already_in_database"] += 1
    elif t in seen_titles:
        c["duplicate_candidate"] += 1
    else:
        seen_titles.add(t); new.append(x)
inserted = []
for x in new:
    cur = con.execute("insert or ignore into papers (external_id, doi, title, authors, abstract, year, venue, source, url, fingerprint) values (?,?,?,?,?,?,?,?,?,?)",
                      ("openalex:" + x["oa"], x["doi"], x["title"], x["authors"], x["abstract"], x["year"], x["venue"], "openalex-snowball",
                       "https://openalex.org/" + x["oa"], "snowball:" + x["oa"]))
    pid = cur.lastrowid if cur.rowcount else con.execute("select id from papers where fingerprint=?", ("snowball:" + x["oa"],)).fetchone()[0]
    con.execute("insert or ignore into paper_topics (paper_id, topic_id) values (?,?)", (pid, topic))
    inserted.append({"paper_id": pid, "oa": x["oa"], "direction": sorted(via[x["oa"]])})
con.commit()
summary = {"seeds": len(seeds), "seeds_resolved": len(seed_works), "seeds_unresolved": unresolved,
           "references_identified": len(ref_ids), "candidates_distinct": len(cands), "removed": dict(c),
           "new_candidates_inserted": len(inserted),
           "by_direction": dict(collections.Counter("+".join(i["direction"]) for i in inserted))}
json.dump(inserted, open(OUT / "snowball-candidates.json", "w"))
json.dump(summary, open(OUT / "snowball-summary.json", "w"), indent=1)
print(json.dumps(summary, indent=1))
