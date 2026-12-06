# research-guard — verification skills for bench scientists

Three agent skills that make an AI assistant verify instead of assume:

| Skill | Mandate | Fires when |
|---|---|---|
| `research-guard-citations` | Every DOI / PMID / arXiv ID / accession ships with a live-API verification status | An answer would contain an unchecked identifier |
| `research-guard-sequences` | Sequence ops (counts, reverse complement, translation) run as executed stdlib Python; values come from the output | DNA/RNA/protein string manipulation |
| `research-guard-grounding` | Literature claims trace to retrieved records, or the answer abstains in writing | Questions about papers, authors, findings |

**Why these three:** built from empirically verified research (NCBS/inStem/C-CAMP AI-limitations
session, Dec 2026). Tokenizer traps fail on *every* model — sequence work must be code. Citation
hallucination is measured at scale — identifiers must be checked. Grounding reduces but never
eliminates fabrication — abstention must be procedural. Every API command embedded in these
skills was run and confirmed working; none are assumed.

## Layout

```
research-guard/
  references/verified-apis.md          ← shared: endpoints, evidence, quirks, failure policy
  research-guard-citations/SKILL.md
  research-guard-sequences/SKILL.md
  research-guard-grounding/SKILL.md
```

The three skills reference `references/verified-apis.md` by relative path, so the install
below copies it into each skill directory. Single source of truth stays in this repo.

## Install

Copies the family into `~/.agents/skills/` (the convention on macOS with OpenCode/Claude
Code-style harnesses; adjust the destination for your harness):

```bash
cd ncbs-skills
for s in research-guard-citations research-guard-sequences research-guard-grounding; do
  mkdir -p ~/.agents/skills/$s
  cp research-guard/$s/SKILL.md ~/.agents/skills/$s/
  cp -R research-guard/references ~/.agents/skills/$s/
done
```

All three are model-invoked: the agent reaches for them on their own when the trigger fires.
You can also invoke one by name (`research-guard-sequences`, etc.).

## Requirements

- Internet access at point of use — every check is a free public HTTP endpoint (Crossref,
  Europe PMC, OpenAlex, arXiv, UniProt, NCBI E-utilities). **No API keys.**
- `python3` on PATH for the sequences skill (stdlib only — no Biopython needed).
- `curl` for the verification skills.

## Maintenance

Each command in `references/verified-apis.md` carries its last-smoke-tested date
(currently 2026-12-07). If a check starts failing consistently, re-run the command, update
the quirks list, and bump the date — the file's whole claim to trust is that someone ran it.

## Provenance

- Verified demo outcomes and reproduction commands: `demo-verification/VERIFIED-DEMO-GUIDE.md`
- Full evidence base with citations: `deep-research.md`
- Live-demo runbook for the session: `demo-verification/demo-walkthrough.md`