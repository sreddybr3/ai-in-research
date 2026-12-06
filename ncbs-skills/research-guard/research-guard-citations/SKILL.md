---
name: research-guard-citations
description: Verify research identifiers before they are stated. Use when a response would contain a DOI, PMID, PMCID, arXiv ID, or UniProt accession that has not been checked against a live API, or when a user-supplied citation needs confirming.
---

# Research Guard: Citations

Every identifier in an answer carries a verification status — nothing ships from memory alone.
This exists because citation hallucination is measured, not theoretical: large-scale audits
(arXiv:2605.07723) find fabricated references across major preprint servers, and grounding
reduces but does not eliminate them (arXiv:2405.02228). The check is cheap; the liability of
an unchecked DOI pasted into a manuscript is not.

## Rules (mandating)

1. Inventory every identifier (DOI, PMID/PMCID, arXiv ID, UniProt accession) that appears in
   the draft answer. Each one gets exactly one status: **VERIFIED** or **UNVERIFIED**.
2. Run the check for each identifier using the endpoint table in
   `references/verified-apis.md` (shipped alongside this skill), with `--max-time 10`.
3. A **VERIFIED** line quotes live evidence — title, year, venue as returned by the API —
   not the words "checked" or "confirmed". The evidence *is* the status.
4. **The API record wins.** If the record's title, authors, venue, or year differ from what
   the draft claimed, state the discrepancy explicitly and report the record's version.
5. Failures follow the banner policy in `references/verified-apis.md` § Failure policy —
   retry once, fall through, then ship under the ⚠ UNVERIFIED banner. Silent omission of a
   check is the one forbidden move.

## Procedure

1. List the identifiers in the draft, in order of appearance.
2. For each: run its check → record the evidence line, or the failure and fallback chain.
3. Cross-check each claim against its record (title + authors + venue + year all match,
   or the discrepancy is stated).
4. Emit the answer with one status line per identifier.

**Completion criterion:** every identifier in the final answer has a status line, and every
VERIFIED line quotes output from a command actually run this session. An answer where any
identifier lacks a status line is not done.

## Example status lines

```
DOI 10.1038/nature12373 — VERIFIED via Crossref: "Nanometre-scale thermometry in a living
cell", Nature, 2013. Matches claim.
arXiv 2605.07723 — ⚠ UNVERIFIED — arXiv API timed out (retried once). From model memory;
verify: curl -s --max-time 10 "https://export.arxiv.org/api/query?id_list=2605.07723"
```