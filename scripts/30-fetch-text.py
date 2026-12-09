#!/usr/bin/env python3
"""Downloads and parses the full text of the papers drawn for full-text coding.

Scripts are free, agents are not. Every page an agent fetches for itself is a
tool call, and a tool call re-sends the agent's whole accumulated context; a
validation agent in an earlier study made 39 calls to fetch one PDF and read it
a range at a time. Here the fetch is a subprocess loop and the agent is handed a
file.

Reads coding/fulltext/fulltext-sample.json (written by 28-fulltext-sample.py).
A record whose location 404s, is paywalled or parses to nothing is tried again
through an arXiv record under the same title. What still fails is counted and
reported in the flow as reports sought but not retrieved.

Resumable: a paper with parsed pages already in the database is skipped.
"""
import json, os, pathlib, re, subprocess, sys, time, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
HERE = ROOT / "coding" / "fulltext"
HERE.mkdir(parents=True, exist_ok=True)
os.environ["PHD_ENV"] = str(ROOT / "phd.env")
os.environ["EPT_DATA"] = str(ROOT / "data")
    if _line.startswith("export "):
        _k, _, _v = _line[len("export "):].partition("=")
        os.environ[_k] = os.path.expandvars(_v.strip().strip('"'))
IDS = dict(l.strip().split("=") for l in (HERE / "ids.env").read_text().splitlines() if "=" in l)


def has_pages(pid):
    r = subprocess.run(["phd", "paper", "page", "-id", str(pid), "-page", "1"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return False
    try:
        # The response is {"pages": [{"page": n, "text": ...}]}, not {"text": ...}.
        # An earlier version read the top level, found nothing, and reported 100
        # of 100 papers as unretrievable while 57 PDFs sat parsed on disk.
        pages = json.loads(r.stdout).get("pages") or []
        return bool(pages) and len((pages[0].get("text") or "").strip()) > 200
    except (json.JSONDecodeError, AttributeError, IndexError):
        return False


def arxiv_pdf_for(title):
    """Find an arXiv record under the same title, and return its PDF url.

    Criterion I5 admits full text retrieved "directly or via an open record
    under the same title". Roughly half this sample sits behind ACM, Elsevier,
    Springer and Taylor & Francis, and a large share of those have an author
    preprint on arXiv. Not looking for it would report a paywall as an absence
    of evidence, and in an earlier study in this programme 36 of 93 records with
    no retrievable text were on arXiv under the same title, recoverable, and
    never recovered until a reviewer forced the issue.

    Title equality is checked on a normalised form, so a preprint whose title
    differs by punctuation or case still matches and one that differs in
    substance does not."""
    def norm(t):
        return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()

    # curl, not urllib. export.arxiv.org redirects to https and this
    # interpreter has no usable CA bundle, so urlopen raised
    # CERTIFICATE_VERIFY_FAILED on every call - which a bare `except Exception:
    # return None` turned into "no preprint exists". The fallback reported zero
    # recoveries across 66 paywalled records and looked like a finding about
    # arXiv coverage; it was a swallowed TLS error.
    q = urllib.parse.urlencode({"search_query": f'ti:"{title[:180]}"',
                                "max_results": "5"})
    r = subprocess.run(["curl", "-sS", "-L", "--max-time", "45",
                        "http://export.arxiv.org/api/query?" + q],
                       capture_output=True, text=True)
    if r.returncode != 0 or not r.stdout:
        return None
    feed = r.stdout
    want = norm(title)
    for entry in feed.split("<entry>")[1:]:
        m = re.search(r"<title>(.*?)</title>", entry, re.S)
        i = re.search(r"<id>(http[^<]+)</id>", entry)
        if not (m and i):
            continue
        if norm(re.sub(r"\s+", " ", m.group(1))) == want:
            return i.group(1).replace("/abs/", "/pdf/")
    return None


def download(pid, url=None):
    cmd = ["phd", "paper", "download", "-id", str(pid)]
    if url:
        cmd += ["-url", url]
    return subprocess.run(cmd, capture_output=True, text=True, timeout=300)


def main():
    ids = json.loads((HERE / "fulltext-sample.json").read_text())
    print(f"{len(ids)} papers in the full-text sample to retrieve\n")

    meta = {r["id"]: r for r in json.loads((ROOT / "coding" / "scope-kept.json").read_text())}
    ok, skipped, failed, retrieved_via = [], [], [], {}
    for i, pid in enumerate(ids, 1):
        if has_pages(pid):
            skipped.append(pid)
            retrieved_via[str(pid)] = "cached"
            print(f"[{i:>3}/{len(ids)}] {pid}  cached")
            continue
        # Throttled. An unthrottled first pass over this sample took 403s from
        # arxiv.org on records that download fine one at a time: the failure was
        # rate limiting, and recording it as "not retrievable" would have put a
        # hundred false negatives into the PRISMA flow.
        time.sleep(2.0)
        r = download(pid)
        if r.returncode != 0:
            time.sleep(8.0)
            r = download(pid)

        via = "direct"
        if r.returncode != 0 or not has_pages(pid):
            alt = arxiv_pdf_for(meta.get(pid, {}).get("title") or "")
            if alt:
                time.sleep(2.0)
                r = download(pid, alt)
                via = "arxiv-title"

        if r.returncode == 0 and has_pages(pid):
            ok.append(pid)
            retrieved_via[str(pid)] = via
            print(f"[{i:>3}/{len(ids)}] {pid}  ok ({via})")
        else:
            err = (r.stderr or r.stdout or "").strip().splitlines()
            failed.append({"paper_id": pid,
                           "title": (meta.get(pid, {}).get("title") or "")[:120],
                           "error": err[-1][:200] if err else "no pages parsed"})
            print(f"[{i:>3}/{len(ids)}] {pid}  FAILED  {failed[-1]['error'][:60]}")

    retrieved = sorted(ok + skipped)
    (HERE / "fulltext-retrieved.json").write_text(json.dumps(retrieved, indent=1))
    (HERE / "fulltext-failed.json").write_text(json.dumps(failed, indent=1))
    (HERE / "fulltext-summary.json").write_text(json.dumps({
        "sought": len(ids),
        "retrieved": len(retrieved),
        "not_retrieved": len(failed),
        "retrieved_via": retrieved_via,
    }, indent=1))
    print(f"\nsought {len(ids)}   retrieved {len(retrieved)}   not retrieved {len(failed)}")


if __name__ == "__main__":
    sys.exit(main())
