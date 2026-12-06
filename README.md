# AI in Research — Limits, Evidence, and Guardrails

Session package for a 45-minute talk to the **NCBS / inStem / C-CAMP** ecosystem (TIFR, Bangalore
Life Science Cluster) on where large language models fail in bioscience work — and what
procedures make them verifiable instead of merely fluent.

The speaker is an external AI technology expert, not a domain expert. Everything here is built
to be **verified, reproducible, and simple enough to run live on stage**: every claim carries
its primary source, every demo outcome was empirically tested, and every embedded API command
was run and confirmed working.

## What's in here

| Path | What it is |
|---|---|
| [`demo-verification/NCBS-AI-Limits-Session-v4.pptx`](demo-verification/NCBS-AI-Limits-Session-v4.pptx) | **The keynote deck** (19 slides) — current version: v3 + verified evidence in place, a "verification in the wild" meta slide, and a sources appendix |
| [`demo-verification/NCBS-AI-Limits-Session-v3.pptx`](demo-verification/NCBS-AI-Limits-Session-v3.pptx) | Prior deck version, kept for reference |
| [`demo-verification/NCBS-AI-Limits-Session-v2.pptx`](demo-verification/NCBS-AI-Limits-Session-v2.pptx) | Earlier deck version, kept for reference |
| [`demo-verification/demo-walkthrough.md`](demo-verification/demo-walkthrough.md) | Talk-day runbook: stage setup, Demo A/B/C scripts, contingency branches, pre-talk checklist, timing map |
| [`demo-verification/VERIFIED-DEMO-GUIDE.md`](demo-verification/VERIFIED-DEMO-GUIDE.md) | Empirically verified demo outcomes (tested 2026-12-06, qwen3.5:9b) with reproduction commands |
| [`demo-verification/demo*_output.txt`](demo-verification/) | Verbatim model outputs captured during demo runs |
| [`demo-verification/build_v3.py`](demo-verification/build_v3.py) | Regenerates the v3 deck from `v2-fixed.pptx` (`python build_v3.py`; needs `python-pptx`) |
| [`demo-verification/build_v4.py`](demo-verification/build_v4.py) | Regenerates the v4 deck from v3 (`python build_v4.py`; needs `python-pptx`) |
| [`deep-research.md`](deep-research.md) | Consolidated research — every slide claim traced to a primary source, secondary sources flagged |
| [`research/`](research/) | Research working notes: Part A (institutional + benchmark evidence), Part B (failure modes, verified APIs, policy quotes) |
| [`ncbs-skills/`](ncbs-skills/) | **`research-guard`** — three installable agent skills that make an AI assistant verify instead of assume |
| [`session-ideas.pdf`](session-ideas.pdf) | Source document the session was planned from |

## The `research-guard` skill family

Three model-invoked skills for bench scientists (PhD, Integrated PhD, M.Sc., faculty):

| Skill | Mandate |
|---|---|
| `research-guard-citations` | Every DOI / PMID / arXiv ID / accession ships with a live-API verification status — never from memory alone |
| `research-guard-sequences` | Sequence ops (counts, reverse complement, translation) run as executed stdlib Python; reported values come from the output |
| `research-guard-grounding` | Literature claims trace to retrieved records (Europe PMC / OpenAlex / arXiv), or the answer abstains in writing |

All three use only free, public, **no-key** HTTP APIs, and were smoke-tested end to end.
Install instructions and the shared API reference: [`ncbs-skills/README.md`](ncbs-skills/README.md).

## Why these skills exist

- **Tokenizer traps fail on every model.** Counting G's in a DNA string in prose fails the same
  way at every model size — verified empirically (a 36-bp string answered "G count = 4" when the
  truth is 9). Sequence work must be code.
- **Citation hallucination is measured at scale.** Large-scale audits find fabricated references
  across major preprint servers. Identifiers must be checked against live APIs.
- **Grounding reduces but never eliminates fabrication.** Retrieval cuts hallucination while
  collapsing honest abstention — so abstention must be procedural, with a fixed template.

## Reproducing the demos

```bash
# Example: the ground-truth sequence check used in Demo A (stdlib only, no installs)
python3 -c "s='ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC'; print(s.count('G')); print(s.translate(str.maketrans('ATCG','TAGC'))[::-1])"
# → 9
# → GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT

# Example: live citation verification (no API key needed)
curl -s --max-time 10 "https://api.crossref.org/works/10.1038/nature12373"
```

Full scripts and expected outputs: [`demo-verification/VERIFIED-DEMO-GUIDE.md`](demo-verification/VERIFIED-DEMO-GUIDE.md).

## Rebuilding the deck

`demo-verification/build_v3.py` regenerates the v3 deck from `v2-fixed.pptx` — all slide
edits, including the two research-evidence slides and the review must-fixes, are code:

```bash
pip install python-pptx
python demo-verification/build_v3.py   # writes NCBS-AI-Limits-Session-v3.pptx in place
```

`demo-verification/build_v4.py` then applies the v4 pass on top of v3 — the verified
evidence additions (Section A), the two new slides (Section B: the meta slide and the
sources appendix), and the precision/polish fixes (Section C):

```bash
python demo-verification/build_v4.py   # writes NCBS-AI-Limits-Session-v4.pptx in place
```

Both scripts run from any directory (paths resolve relative to the script) and are
idempotent: rebuilding from the same source reproduces the same slide text.

## License & provenance

Research citations live in [`deep-research.md`](deep-research.md); API endpoints and their
last-smoke-tested dates live in [`ncbs-skills/research-guard/references/verified-apis.md`](ncbs-skills/research-guard/references/verified-apis.md).