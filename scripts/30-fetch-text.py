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


def openalex_pdf_for(doi):
    """An open-access PDF location for a DOI, from OpenAlex.

    Records kept under their publisher DOI often carry no pdf_url, and the
    publisher page is a paywall or a landing page; OpenAlex lists the
    open-access copies (repository, author manuscript) for the same work."""
    if not doi:
        return []
    args = ["curl", "-sS", "-L", "--max-time", "45", "-G",
            "https://api.openalex.org/works/https://doi.org/" + doi, "--data-urlencode", "select=best_oa_location,locations"]
    key = os.environ.get("OPENALEX_API_KEY") or subprocess.run(
        ["security", "find-generic-password", "-s", "openalex", "-a", "api-key", "-w"], capture_output=True, text=True).stdout.strip()
    if key:
        args += ["--data-urlencode", "api_key=" + key]
    r = subprocess.run(args, capture_output=True, text=True)
    try:
        d = json.loads(r.stdout)
    except Exception:
        return []
    urls = []
    for l in [d.get("best_oa_location") or {}] + (d.get("locations") or []):
        u = l.get("pdf_url")
        if u and u not in urls:
            urls.append(u)
    return urls[:3]


def merged_record_pdfs(rec):
    """PDF locations of the records merged into this one at de-duplication.

    The representative of a duplicate group is the record with a publisher DOI,
    which often has no PDF link, while the arXiv record of the same paper,
    merged into it, does."""
    ids = rec.get("merged_ids") or []
    if not ids:
        return []
    import sqlite3
    con = sqlite3.connect(str(ROOT / "data" / "phd.sqlite"))
    urls = []
    for url, pdf in con.execute("select url, pdf_url from papers where id in (%s)" % ",".join("?" * len(ids)), ids):
        if pdf:
            urls.append(pdf)
        elif url and "arxiv.org/abs/" in url:
            urls.append(url.replace("/abs/", "/pdf/"))
    return urls


def semantic_pdfs_for(doi):
    """Open-access PDF and arXiv copy of a DOI, as Semantic Scholar knows them.

    Semantic Scholar links a published paper to its arXiv version even when the
    two titles differ, which the title search above cannot do."""
    if not doi:
        return []
    for attempt in range(5):
        r = subprocess.run(["curl", "-sS", "-L", "--max-time", "45",
                            "https://api.semanticscholar.org/graph/v1/paper/DOI:%s?fields=openAccessPdf,externalIds" % doi],
                           capture_output=True, text=True)
        try:
            d = json.loads(r.stdout)
        except Exception:
            d = {}
        if d.get("code") == "429" or "Too Many Requests" in str(d.get("message", "")):
            time.sleep(15 * (attempt + 1)); continue
        urls = []
        ax = (d.get("externalIds") or {}).get("ArXiv")
        if ax:
            urls.append("https://arxiv.org/pdf/" + ax)
        u = (d.get("openAccessPdf") or {}).get("url")
        if u:
            urls.append(u)
        return urls
    return []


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

        if r.returncode != 0 or not has_pages(pid):
            for alt in merged_record_pdfs(meta.get(pid, {})):
                time.sleep(2.0)
                r = download(pid, alt)
                via = "merged-record"
                if r.returncode == 0 and has_pages(pid):
                    break

        if r.returncode != 0 or not has_pages(pid):
            for alt in openalex_pdf_for(meta.get(pid, {}).get("doi") or ""):
                time.sleep(1.0)
                r = download(pid, alt)
                via = "openalex-oa"
                if r.returncode == 0 and has_pages(pid):
                    break

        if r.returncode != 0 or not has_pages(pid):
            for alt in semantic_pdfs_for(meta.get(pid, {}).get("doi") or ""):
                time.sleep(2.0)
                r = download(pid, alt)
                via = "semantic-scholar"
                if r.returncode == 0 and has_pages(pid):
                    break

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
