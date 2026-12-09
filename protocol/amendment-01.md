# Amendment 01 — the search is Boolean and exhaustive

Date: 2026-12-09, before any record was screened.

## What changes

The Search section of `protocol.md` listed 30 word-list queries (18 in strand A,
12 in strand B) and a venue search with five word-list strands. They are
replaced by:

- **Query A:** any bias term AND any LLM term, in title or abstract.
- **Query B:** any attack term AND any psychology term AND any LLM term, in
  title or abstract.
- **Venue query:** any LLM term in title or abstract, restricted to each of 12
  security venues (OpenAlex).

A and B run on arXiv, OpenAlex, Semantic Scholar and PubMed. The term lists are
in `scripts/10-search.py`, which also translates them into each library's
syntax. Window unchanged: 2022 onward.

Every record a query matches is retrieved. `scripts/10-search.py` keeps a run
only if the number retrieved equals the number the library reports as matching.

Snowballing, criteria, axes, reliability plan and stopping rule are unchanged.

## Why

The first two runs under the frozen protocol matched 754,171 records on arXiv
and 500,329 on OpenAlex and returned 200 each. A word list is matched as an OR
across every field and ranked, so whatever depth is fetched is a slice of a
ranking, and the corpus depends on the ranker. A Boolean query on title and
abstract has a finite match set, which can be retrieved whole.

## What was discarded

Those two runs stored 396 records. The database was rebuilt from
`scripts/00-protocol.sh`, so none of them is in the study and none was screened.

## Tooling

The `phd` CLI gained a `-boolean` mode for this (title-and-abstract Boolean
queries, paged to exhaustion on all four libraries). Semantic Scholar is queried
through its bulk endpoint, PubMed in batches, OpenAlex by page number.
