# Deck Review — `demo-verification/NCBS-AI-Limits-Session-v3.pptx`

**Review ID:** dsv41flash · independent second pass
**Date:** 7 December 2026
**Deck file:** SHA-256 `97b2c18c8eea4b8f7bc57fffeea10b48e43ae7fb2861dc3ef00490b3a2ec58e5` (17 slides)
**Inputs:** `research/part-a-ncbs-benchmarks.md`, `research/part-b-technical.md`, `research/ncbs-session-research.md` (merged note), `demo-verification/VERIFIED-DEMO-GUIDE.md`, `mimo-review.md` (prior review, treated as input to cross-check — not as an authority)
**Method:** fresh extraction of every slide (tables, grouped shapes, speaker notes); each numeric claim, citation, and quotation compared against `research/`; each prior-review finding re-derived from the deck file rather than accepted; live re-smoke-test of every API the deck asserts (7 Dec 2026).

---

## 1. Verdict

The deck remains in strong shape on the evidence that matters most: the escope-caveated Zhao et al. statistics (slides 9–10), the REASONS abstention-collapse numbers (slide 8), the Demo A ground truth (slide 5), the Demo C token figures, and the CASP17 correction (slide 17 notes) all match `research/` exactly.

But this pass found **one defect the prior review missed, and it sits on the same slide as the one it found**: slide 6's displayed code cannot produce slide 6's displayed output (one `print` of two values vs a two-line output). Combined with the truncated reverse-complement string, slide 6 — the "code is the fix" slide — currently contains two internal inconsistencies. For a talk whose thesis is "verify everything," that slide is the highest-risk artifact in the deck.

Prior review status: **all 5 must-fixes confirmed; 1 refined with new evidence; 1 new same-slide finding added.** Details in §4.

---

## 2. Independently confirmed correct

Verified by direct comparison, not inherited from the prior review:

| Slide | Claim | Research anchor | Status |
|---|---|---|---|
| 9 | Zhao et al. author list, arXiv:2605.07723, May 2026, "under review at Nature Portfolio" | Part A §B (arXiv abstract + Research Square companion) | ✓ exact |
| 9 | 2.5M papers · 111M references; four corpora; SSRN highest at 1.91% | Part A §B (1,465,145 + 261,928 + 421,698 + 374,807 = 2.52M; 111M refs) | ✓ |
| 9 | ~146,932 = "conservative year-end projection… very likely a lower bound" | Part A §B (arXiv:2605.07723, Results) | ✓ — caveat phrasing matches |
| 9 | 85.3% of 2,241 traced bioRxiv preprints; scope stated | Part A §B (SI S2.7) | ✓ — scope correctly limited |
| 8 | REASONS: 87.6% → 65.4% citation hallucination; abstention 5.0% → 0% (arXiv:2405.02228) | Part B §2.5 / §D5 | ✓ verbatim |
| 10 | Sakai et al.: ~300 ACL/NAACL/EMNLP 2024–25 papers, main+Findings+workshops, half at EMNLP 2025 | Part B §2.4 (arXiv:2601.18724) | ✓ (see minor §5.2 on "only") |
| 10 | Chen et al.: 9 models, 108,000 references, author names fail most; FH-neurons in Qwen2.5-32B | Part B §2.4 (arXiv:2604.18880) | ✓ exact |
| 10 | Russinovich et al. "Phantom References" survives peer review | Part B §2.4 (arXiv:2607.00738) | ✓ |
| 5 | Ground truth: G = 9; RC = `GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT` (36 chars) | Part B §2.3 local recomputation | ✓ — exact 36-char string |
| 11 | Demo C: 4,900+ tokens, 2+ minutes | VERIFIED-DEMO-GUIDE (tested 2026-12-06) | ✓ (server-side cancellation omitted — fine for slides) |
| 14 | Gate 1 rationale cites REASONS; Gate 3 cites Demo A | Part B §2.5 / guide | ✓ |
| 17 | CASP17: 244 groups, Rome 1–5 Dec 2026; Zhao scope note | Part A §C9 / §B | ✓ |
| 13 | ADBS as a named centre; CIFF, Drosophila, sequencing facilities (slides 12–13) | Part A §A2/§A6 | ✓ in substance |

---

## 3. Live API verification log (7 Dec 2026 — and why it matters)

The deck makes an API-status claim on slide 14 ("all live-verified working Dec 2026"). Re-tested today:

| Endpoint | HTTP | Time | Result |
|---|---|---|---|
| Crossref `api.crossref.org/works/10.1038/nature12373` | **200** | 1.21 s | JSON OK |
| OpenAlex `api.openalex.org/works/doi:…` | **200** | 0.59 s | JSON OK |
| arXiv `export.arxiv.org/api/query?id_list=2605.07723` | **200** | 0.38 s | Atom OK |
| UniProt `rest.uniprot.org/uniprotkb/P04637.json` | **200** | 2.05 s | JSON OK |
| NCBI E-utilities `esearch.fcgi` | **200** | 0.85 s | XML OK |
| **RCSB PDB** `data.rcsb.org/rest/v1/core/entry/1TIM` | **200** | 1.10 s | JSON parses (audit_authors returned) |
| **Europe PMC** REST search | **000** | 10 s timeout ×2 | **Failing today** |

Two facts follow, both actionable in §4:

1. **Europe PMC is down today** (two consecutive 10-second timeouts), the day after it was merely intermittent. Slide 14's "all live-verified working" now clearly needs qualification, and the `research-guard` reference file (`references/verified-apis.md`) should note "intermittent/down as of 2026-12-07 — OpenAlex fallback exercised" at next update.
2. **PDB verification is now real.** The prior review offered "drop PDB or test it." We tested it: RCSB returns valid JSON. Gate 2's "PDB" entry can stay — provided the endpoint + test date is added to the verified-API reference, which is currently missing it.

---

## 4. Must-fix — accuracy issues

### 4.1 Slide 6 — TWO internal inconsistencies (prior review found one; this pass found both)

**(a) The displayed RC output is truncated — 32 of 36 characters.**

Displayed OUTPUT (exact, extracted):
```
9
GCTAGCATCGATCGATTAG
CTACGTTACGCAT
```
Line 1 concatenation: 19 + 13 = **32 characters**. The verified RC is 36 characters. Missing: `CTAG` immediately after position 19 (`…ATTAG|CTAG|CTAC…`).

**Fix:** replace the two RC lines with a split that concatenates to 36, e.g.
```
9
GCTAGCATCGATCGATTAGCTAG
CTACGTTACGCAT
```
(19 + 2 + 17 = 38? — count this suggestion before pasting: safest is the single 36-char line `GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT`, or split as `GCTAGCATCGATCGATTAG` + `CTAGCTACGTTACGCAT` (19 + 17 = 36).) **Rule for the fix: the concatenated RC must equal the 36-char string character-for-character**, and the same string must appear on slide 5.

**(b) NEW — the displayed code cannot produce the displayed output.**

Code line 5: `print(g_count, rc)` — this emits **one line**: `9 GCTAGCATC…`.
Displayed output: **two lines** (`9` then the sequence).

An audience member who knows Python (a fair share of a bioinformatics-adjacent room) will notice. Fix: either change the code to
```python
print(g_count)
print(rc)
```
or change the output box to a single line `9 GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT`. Two print calls is better on stage — it matches "5-line script" and keeps the RC on its own line for legibility.

**Why this is priority zero:** slide 5 says "code is how you verify"; slide 6 is the fixed version. If slide 6's own code/output pair does not cohere, the demo's lesson collapses under inspection — the exact failure mode the talk attributes to models. Re-run the printed script on stage and confirm the slide matches stdout, character count included.

### 4.2 Slide 12 — BixBench audit figures attributed to the original paper's arXiv ID (CONFIRMED)

Current: "…2026 audits found >⅓ of its tasks flawed and judge errors explaining ~70% of failures (arXiv:2503.00096)."

Part A §C7: arXiv:2503.00096 is the **original** BixBench paper (Mitchener et al., FutureHouse, 205 questions; ~17% Claude 3.5 / ~9% GPT-4o). The audit numbers come from **Phylo "Verified-50"** (phylo.bio) and **Generality Labs** (generality.org, Sept 2026) — blog posts, not the arXiv paper. BixBench3 is arXiv:2608.25286; SOTA ~82.4% per arXiv:2609.03871.

Suggested replacement:
> BixBench's headline ~17% agent score is contested — 2026 audits (Generality Labs; Phylo, non-peer-reviewed) found >⅓ of tasks flawed and judge errors explaining ~70% of failures. Original: arXiv:2503.00096; successor BixBench3: arXiv:2608.25286. Cite benchmark numbers only with their audit status.

### 4.3 Slide 13 — TIFR Honour Code quote altered (CONFIRMED)

Current: "…is unacceptable **— and** will invite appropriate consequences."
Verified original (rio-ncbs.github.io, Part A §A3): "…is unacceptable and will invite appropriate consequences."

Fix: remove the em dash. Keep the restored consequence clause (the deck correctly added what the planning document dropped).

### 4.4 Slide 14, Gate 2 — API status claims (CONFIRMED, REFINED)

Current "Why" cell: "Crossref, Europe PMC, OpenAlex, arXiv, UniProt & E-utilities APIs all live-verified working Dec 2026".

- **Europe PMC: confirmed problematic.** 6 Dec: 200/503/timeout. 7 Dec (today): two consecutive 10 s timeouts. It does not belong in an unqualified "all working" list.
- **PDB: now verified.** RCSB `data.rcsb.org/rest/v1/core/entry/1TIM` → 200 + parseable JSON today. Keep PDB in the Gate 2 rule, but the rule must name the endpoint, and `references/verified-apis.md` must gain the RCSB row + test date. Until that lands, the skill reference is less complete than the deck claim.

Suggested cell after fix:
> Crossref, OpenAlex, arXiv, UniProt, RCSB PDB & E-utilities live-verified (Dec 2026). Europe PMC intermittent — fall back to OpenAlex.

### 4.5 Slide 13 speaker notes — "RIO's Sept-2026 mandate" (CONFIRMED)

Part A §A4: the September 2026 date is **UNVERIFIED** (RIO site footer: "Site last updated · December 2026"; no September stamp). Fix notes to: "RIO's mandate (site last updated Dec 2026)". Slide body is unaffected.

---

## 5. New findings not in the prior review

### 5.1 Slide 7 — "Modern instruction-tuned models are RLHF-trained to abstain" is an unsourced mechanistic claim

This sentence asserts a causal RLHF→abstention link. `research/` contains no support for it: the RLHF primary source (Sharma et al., arXiv:2310.13548) documents the **opposite-direction** effect — human feedback makes models **agreeable/sycophantic**, preferring responses matching user beliefs. Abstention is measured by REASONS as an *outcome rate* (5.0% naive RAG; 0% advanced RAG), not attributed to RLHF in our corpus.

Risk: someone in the audience who works on RLHF will challenge the mechanism, and the challenge is fair. The rhetorical point doesn't need the mechanism.

Suggested rewording:
> Refusal is common in instruction-tuned models — but refusal is a **behavior**, not a guarantee. (It varies by model, prompt, and grounding setup.)

If the mechanism is kept, it must be sourced; as written it is a claim the deck cannot defend from its own evidence base.

### 5.2 Slide 10 — "Half were identified **only** at EMNLP 2025"

Research says "most published in 2025; **half identified at EMNLP 2025**" (Part B §2.4). The deck's "only" asserts exclusivity that the source doesn't state. Low-risk but cheap to fix: drop "only".

### 5.3 Slide 11 — CALIBRE characterization is more specific than the verified record

Deck: "CALIBRE's 'Biology for AI' track studies how biological brains handle **noisy, multimodal streams at a fraction of the energy of transformers**."

Part A §A1 verifies CALIBRE's aims as "AI for Biology and Biology for AI" plus "employ neuromorphic computing, i.e., apply a brain-inspired approach, to advance AI technology" — it does **not** verify the specific "noisy, multimodal streams / fraction of transformer energy" characterization. That is an inference dressed as a description of NCBS research, on a slide aimed at NCBS researchers who would know their own centre's framing.

Suggested rewording (safe, still on-message):
> CALIBRE's "Biology for AI" direction borrows from how brains compute (neuromorphic engineering). The reliable AI workflow is often the least compute-heavy one: model writes the code, code does the work.

### 5.4 Slide 6 — complement map will crash on ambiguity codes

`comp = {'A':'T','T':'A','C':'G','G':'C'}` raises `KeyError` on `N` (and any IUPAC code). For the demo string it's fine, but if an audience member pastes a real sequence snippet with an `N`, the live demo crashes. One-character fix: add `'N':'N'` — which also matches the `research-guard-sequences` skill's alphabet rule. Optional hardening, not a correctness issue for the current string.

### 5.5 Slide 17 — checklist is missing the morning-of API smoke test

The checklist covers re-running Demo A, screenshots, ground truth, and the CASP/Zhao notes — but not the thing the deck's Gate 2 depends on. Given today's Europe PMC failure, add:

> ▸  Morning of: smoke-test the verification endpoints (`curl -s -o /dev/null -w '%{http_code}' --max-time 10 …`) — Crossref, OpenAlex, arXiv, UniProt, E-utilities; expect 200. Europe PMC may 503/timeout — use OpenAlex. If any API is down, run the pre-recorded identifier check from the backup captures.

### 5.6 Slide 13 — IPMO/TTO named as verified scope

The merged research note (§1 lower-stakes caveats) records IPMO/TTO and RDO as **administrative offices whose specific pages were not located** — the classification nit was flagged. The deck's mention ("Patentable inventions under IPMO / TTO scope") is low-risk because it's generic governance language, but if challenged, the verified facts are the *research facilities* and *RIO* — not the offices' remit wording. Optional: leave as-is, or soften to "IPMO/TTO-scoped inventions" (no change in meaning). Not worth a slide edit unless Q&A digs.

---

## 6. Evidence upgrades — verified material still unused

All items below are already verified in `research/`; applying them requires no new verification round.

### 6.1 Peer-reviewed anchor for slides 9–10 (highest value)

Both evidence slides are preprint-only. The audience is biomedical. Verified via two independent routes (Europe PMC REST **and** NCBI efetch, Part B §2.4/§3.2):

> *PNAS* 2026 — "Evaluation of possibly fabricated references in 500,000 science, engineering, and computing papers," **DOI 10.1073/pnas.2623869123**, PMID 42932666, PNAS 123(44):e2623869123 (Epub 26 Oct 2026).

Suggested slide-10 line: "Peer-reviewed corroboration: PNAS audited 500,000 papers — fabricated references confirmed in the published record, not just on preprint servers."

Secondary, flag as such: Lancet audit (Topaz et al., 2026) via arXiv:2607.22693's comparison table (Part A §B).

### 6.2 Slide 8 — support the base-model claim with Naser

Current sentence ("ask a base model … and you get plausible-looking DOIs") is plausible but unverified in our corpus. Naser, arXiv:2603.03299 (Part B §2.4): 10 models × 4 domains × **69,557 citation instances**; rates **11.4%–56.8%**; and the nuance worth saying out loud — *"no model spontaneously generates citations when unprompted"*, i.e. hallucination is prompt-induced. This turns a claim into evidence and adds the "careful prompting narrows the window; verification closes it" beat.

### 6.3 Slide 10 — clinical evidence

Part B §2.4 (found via Europe PMC, 6 Dec): *Rhinology* 2026, DOI 10.4193/rhin26.460; *Crit Care Explor* 2026, DOI 10.1097/cce.0000000000001474. One bullet: "peer-reviewed clinical literature, not just NLP conferences." Stronger for this audience than a third CS-proceedings stat.

### 6.4 Slide 3 — footnote the failure-mode table

Rows are currently uncited. Verified anchors (Part B §1–2):
- Sycophancy → Sharma et al., arXiv:2310.13548 ("human feedback may also encourage model responses that match user beliefs over truthful ones").
- Character-level → Zhang, Cao & You, arXiv:2410.19730.
- Confabulation / citation drift → the slide 9–10 corpus (Zhao arXiv:2605.07723; Sakai arXiv:2601.18724).

### 6.5 Slide 5 — the DNA-model objection preempted

Ma, arXiv:2509.18529 (Part B §2.3): dedicated DNA language models — Nucleotide Transformer, HyenaDNA, DNABERT-2 — frequently fail reverse-complement consistency ("producing inconsistent predictions for a sequence and its RC counterpart"). One line: *"Not just chat models — purpose-built DNA language models fail this too (Ma, arXiv:2509.18529)."* This is the strongest available answer to "you tested a general model."

### 6.6 Slide 14, Gate 1 — Lost in the Middle

Liu et al., TACL 2024, arXiv:2307.03172, **DOI 10.1162/tacl_a_00638** (Part B §D1 — 00637 is a *different paper*; use 00638). Verified finding: performance degrades when relevant information sits mid-context, "even for explicitly long-context models." This is the mechanistic justification for Gate 1's verbatim-quote/page-anchor rule.

### 6.7 Slide 13 — publisher-enforced rules (verified quotes)

Part B §4.1–4.2, live-fetched 6 Dec:
- ICMJE: "Chatbots (such as ChatGPT)… should not be listed as authors because they cannot be responsible for the accuracy, integrity, and originality of the work." Disclosure in cover letter and manuscript.
- COPE (position DOI 10.24318/cCVRZBms): "…AI tools cannot be listed as an author of a paper."

Adds the enforceable tier above internal norms, and answers the predictable Q&A. Optional honesty line (Part B §4.4): no public TIFR/NCBS AI policy was findable; publisher rules are what bind. Caveat: Nature/Science/PNAS policy pages were access-blocked in-session — don't quote journal-specific wording without a manual check.

### 6.8 Benchmark library as Q&A backup

Part A §C verified the full library (LAB-Bench/LitQA2, GPQA Diamond = 198 questions, experts ~65%, PubMedQA, BioASQ — cite bioasq.**org**, ProteinGym, CASP17). No slide uses them, which is a defensible 45-minute choice. Cheapest recovery: a one-line Q&A backup answer to "are models actually *good* at biology?" — plus CASP17 already sits in slide 17's notes.

---

## 7. Polish

| # | Slide | Change | Rationale |
|---|---|---|---|
| P1 | 16 | Footer → `github.com/sreddybr3/ai-in-research` ("slides, verbatim outputs & the research-guard skills") | Repo is public; it is the audience takeaway |
| P2 | 1 | "week of Dec 2, 2026" → "Dec 6, 2026" | Exact date exists in VERIFIED-DEMO-GUIDE; precision ethos |
| P3 | 5 | Add the length tell: model RC = 29 letters vs 36-letter input | Eye can catch length; code catches everything — strengthens rather than undercuts the reveal |
| P4 | 12, 15 | "18+ core facilities" → "19 research facilities" | NCBS Annual Report 2018–19: "nineteen Research Facilities"; RIO/IPMO are offices (Part A §A2) |
| P5 | 11 | Optionally restore "(server cancelled the run at 2+ min)" | More precise, and the cancellation is itself part of the efficiency point |
| P6 | 9 | Optionally note 78.8% of non-existent citations passed arXiv moderation (Part A §B, secondary-flagged) | One of the strongest concrete numbers in the corpus |

---

## 8. Speaker-notes review

- **Slide 13 notes:** "Point to RIO's Sept-2026 mandate" — fix per §4.5.
- **Slide 5 notes:** ground-truth command is correct (`9` / 36-char RC) — keep.
- **Slide 7 notes:** branch plan (refusal → procedure lesson; confabulation → live DOI check; pre-recorded backup) is sound.
- **Slide 17 notes:** Zhao and CASP17 corrections are correct.
- All other notes consistent with `research/` and the verified demo guide.

---

## 9. Prior-review cross-check (`mimo-review.md`)

| Prior finding | This pass | Note |
|---|---|---|
| Slide 6 RC truncated (32/36) | **Confirmed** | Exact strings re-extracted; missing `CTAG` after position 19 |
| Slide 12 BixBench misattribution | **Confirmed** | Part A §C7 |
| Slide 13 quote em dash | **Confirmed** | Part A §A3 |
| Slide 14 Europe PMC claim | **Confirmed + refined** | Today: 2× 10 s timeouts; also RCSB PDB tested → 200, so keep PDB and document endpoint |
| Slide 13 notes Sept-2026 | **Confirmed** | Part A §A4 |
| Evidence upgrades 6–12 | **Confirmed** | All sources re-checked against `research/` |
| Polish 13–17 | **Confirmed** | Repo link valid; 19-facility count per AR 2018–19 |
| — | **New: slide 6 code/output mismatch** | Not in prior review (§4.1b) |
| — | **New: slide 7 RLHF-abstention claim unsourced** | Not in prior review (§5.1) |
| — | **New: slide 11 CALIBRE over-specification** | Not in prior review (§5.3) |
| — | **New: slide 10 "only" nuance** | Not in prior review (§5.2) |
| — | **New: slide 6 N-handling, slide 17 API smoke test** | Not in prior review (§5.4–5.5) |

No prior finding was found to be wrong; one was improved by new evidence (PDB), one expanded (slide 6 has two defects, not one).

---

## 10. Application order

1. **§4.1 (slide 6, both defects)** — priority zero; talk-day critical. Re-run the script, confirm stdout, paste output, verify 36 characters and code/output correspondence.
2. **§4.2–4.5** — small text edits (BixBench source labels; quote; Gate 2 API cell; notes date).
3. **§5.1** — reword slide 7's RLHF-abstention sentence (defensibility, not correctness).
4. **§6.1 + §6.5** — highest-value evidence additions (PNAS peer-reviewed anchor; DNA-LM RC consistency).
5. **§6.2–6.7, §5.2–5.5** — remaining upgrades.
6. **§7 polish** — any order.
7. **Maintenance:** update `ncbs-skills/research-guard/references/verified-apis.md` — add RCSB PDB row (tested 2026-12-07) and refresh Europe PMC status (down 2026-12-07; OpenAlex fallback exercised).

---

*Compiled 7 December 2026 against deck SHA-256 `97b2c18c…0ec58e5`. Every finding above was re-derived from the slide file and `research/` in this pass; the live API log was executed on 2026-12-07 from this machine.*
