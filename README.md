# Cognitive Biases as an Attack Surface in LLMs — replication package

Working repository for a systematization of knowledge on which security threats
the peer-reviewed literature links to which cognitive biases of large language
models. Everything the paper states is to be produced from what is in this
repository, by the scripts in this repository.

Status: **protocol frozen, no search run.**

## Layout

```
protocol/   the protocol, its amendments, the screening and coding guides
scripts/    numbered, resumable pipeline scripts (00 protocol, 10 database search, 12 venue search)
coding/     decisions, agreement files, maps, logs
data/       phd.sqlite (local database; full texts are not redistributed)
legacy/     data imported from the earlier, unpublished bias map, with provenance
paper/      manuscript sources (not versioned until submission)
AI-USE.md   what AI did at each stage, and the declaration printed in the paper
```

## Running

```bash
source env.sh     # points the phd CLI at ./data, never at a shared remote
```

## Protocol registration

The protocol is frozen by a commit made before the first search. Hash: `2a53fcf` (2026-12-09).
