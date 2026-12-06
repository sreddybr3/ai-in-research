# Deck Review — `demo-verification/NCBS-AI-Limits-Session-v3.pptx`

**Reviewed:** 6 December 2026
**Reviewed against:** `research/part-a-ncbs-benchmarks.md` (institutional facts, Zhao et al. citation forensics, benchmarks), `research/part-b-technical.md` (failure modes, verification tooling, policy), `demo-verification/VERIFIED-DEMO-GUIDE.md` (empirically tested demo outcomes, 2026-12-06)
**Method:** full text extraction of all 17 slides including tables, grouped shapes, and speaker notes; every numeric claim, citation, and quote compared line-by-line against the research files.

---

## Overall verdict

The deck is in strong shape. Specifically verified as correct:

- **Slides 9–10 (evidence):** Zhao et al. scope caveats are exact — "~146,932 = conservative 2025 lower-bound estimate, not a tally of confirmed fakes"; "85.3% = 2,241 traced bioRxiv preprints" — matches Part A §B verbatim. HalluCitation (arXiv:2601.18724), Chen et al. (108,000 refs, 9 models), Phantom References (arXiv:2607.00738) all match Part B §2.4.
- **Slide 8:** REASONS stats (87.6% → 65.4%, 5.0% → 0%, arXiv:2405.02228) verbatim-correct per Part B §2.5.
- **Slide 5 ground truth:** `G count = 9`, RC = `GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT` (36 chars) — matches Part B §2.3 local recomputation.
- **Slide 11:** Demo C figures (4,900+ tokens, 2+ minutes) match `VERIFIED-DEMO-GUIDE.md`.
- **Slide 14 gate table:** rationale citations correct (REASONS on Gate 1; Demo A on Gate 3).
- **Slide 17 checklist:** CASP17 correction (244 groups, Rome 1–5 Dec 2026) and Zhao et al. scope note both correct per Part A §C9/§B.

---

## 🔴 Must-fix — accuracy issues

The talk's thesis is "verify everything"; these are the places where the deck itself would fail its own audit.

### 1. Slide 6 — the "correct" RC output is truncated (32 of 36 characters) — HIGHEST PRIORITY

**Current text (OUTPUT box):**
```
9
GCTAGCATCGATCGATTAG
CTACGTTACGCAT
```
Concatenating the RC lines gives **32 characters** — missing `CTAG` after position 19. The correct reverse complement (slide 5, Part B §2.3) is 36 characters:
```
GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT
```
**Why it matters:** slide 5 shows the 36-char ground truth; slide 6 shows the "code-generated truth" at 32 chars. An audience member comparing the two slides finds a mismatch — on the slide whose entire point is "code gives deterministic, verifiable answers."

**Fix:** replace the second output line with `GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT`, or break it as:
```
9
GCTAGCATCGATCGATTAGCTAG
CTACGTTACGCAT
```
(lines must concatenate to exactly 36 characters). Then re-run the script on stage and confirm the slide matches stdout.

### 2. Slide 12 — BixBench audit numbers attributed to the wrong source

**Current text:** "BixBench's headline ~17% agent score is contested — 2026 audits found >⅓ of its tasks flawed and judge errors explaining ~70% of failures **(arXiv:2503.00096)**."

**Problem:** arXiv:2503.00096 is the *original* BixBench paper (Mitchener et al., FutureHouse — Part A §C7). The audit figures come from **non-peer-reviewed blog posts**: Generality Labs (Sept 2026, generality.org) and Phylo "Verified-50" (phylo.bio). Attaching them to the arXiv ID is a misattribution — exactly the kind of citation drift the talk warns about.

**Suggested replacement:**
> BixBench's headline ~17% agent score is contested — 2026 audits (Generality Labs; Phylo, non-peer-reviewed) found >⅓ of its tasks flawed and judge errors explaining ~70% of failures. Original benchmark: arXiv:2503.00096; successor BixBench3: arXiv:2608.25286. Cite benchmark numbers only with their audit status.

### 3. Slide 13 — TIFR Honour Code quote altered

**Current:** "…is unacceptable **— and** will invite appropriate consequences."
**Verified original** (rio-ncbs.github.io, Part A §A3): "…is unacceptable and will invite appropriate consequences."

**Fix:** drop the em dash. It's a direct quote in quotation marks; altering it undercuts the slide's own integrity message. (Note: the deck correctly *restored* the consequence clause that the original planning doc dropped — keep that.)

### 4. Slide 14, Gate 2 — "Europe PMC … all live-verified working Dec 2026"

**Problem:** Europe PMC was **intermittent in the 6 Dec 2026 smoke test** (one HTTP 200, one 503, one timeout). Claiming it is "live-verified working" without qualification risks a failed live check during the talk.

**Fix options:**
- Append "(Europe PMC intermittent — fall back to OpenAlex)" to the Gate 2 rationale cell, or
- Drop Europe PMC from the "verified working" list (Crossref, OpenAlex, arXiv, UniProt, E-utilities are all confirmed 200).

**Related:** Gate 2's *rule* column says "Pipe every DOI / UniProt / **PDB** / sequence through … APIs" — but no RCSB/PDB endpoint was ever smoke-tested in the research. Either test `data.rcsb.org` before the talk and add it, or drop PDB from the rule. (The talk's own ethos: don't claim verification you haven't performed.)

### 5. Slide 13 speaker notes — "RIO's Sept-2026 mandate"

**Problem:** Part A §A4 marks the "September 2026" date **UNVERIFIED** — the RIO site footer says "Site last updated · December 2026"; no September revision stamp exists.

**Fix:** in the notes, change "RIO's Sept-2026 mandate" → "RIO's mandate (site last updated Dec 2026)". The *slide text* is fine (it doesn't carry the date).

---

## 🟡 Evidence upgrades — verified research the deck doesn't use yet

Each item below is already verified in `research/`; these are additions, not new claims to check.

### 6. Add a peer-reviewed anchor to slides 9–10

Both evidence slides cite only preprints (arXiv). The audience is biomedical and will notice. Part B §2.4/§3.3 verified **twice** (Europe PMC REST + NCBI efetch):

> *PNAS* 2026 — "Evaluation of possibly fabricated references in 500,000 science, engineering, and computing papers," **DOI 10.1073/pnas.2623869123** (PMID 42932666, PNAS 123(44):e2623869123).

Suggested one-liner on slide 10: *"Peer-reviewed corroboration: PNAS audited 500,000 papers — fabricated references are confirmed in the published record, not just preprint servers."*

Optional secondary (flag as secondary): Lancet audit (Topaz et al., 2026) — 4,046 fabricated citations in 2,810 biomedical papers; prevalence rose from ~1 in 2,828 papers (2023) to 1 in 277 (early 2026), per arXiv:2607.22693's comparison table (Part A §B).

### 7. Slide 8 — back the "base model confabulates" claim with Naser

**Current (unverified in our docs):** "ask the same question of a base model, or a model with web-search grounding on, and you get plausible-looking DOIs."

**Verified support** (Part B §2.4): Naser, arXiv:2603.03299 — 10 deployed LLMs × 4 domains × **69,557 citation instances** verified against Crossref/OpenAlex/Semantic Scholar; hallucination rates **11.4%–56.8%** by model/domain/prompt framing; and the key nuance: *"no model spontaneously generates citations when unprompted"* — hallucination is **prompt-induced**.

This both supports the claim and adds a hopeful beat: careful prompting narrows the risk; verification closes it.

### 8. Slide 10 — "this is happening in medicine too"

Part B §2.4 verified two clinical-domain primary studies (found via Europe PMC, 6 Dec 2026):
- *Rhinology* 2026 — LLM statements/references for rhinologic disorders, **DOI 10.4193/rhin26.460**
- *Crit Care Explor* 2026 — hallucination rate of peer-reviewed citations in neurocritical care, **DOI 10.1097/cce.0000000000001474**

One bullet — "peer-reviewed clinical literature, not just NLP conferences" — lands harder with this audience than a third CS-proceedings stat.

### 9. Slide 3 — footnote the failure-mode table's primary sources

The table asserts four failure modes with no citations. Cheap credibility additions (all verified in Part B §1):
- Sycophancy row → **Sharma et al., arXiv:2310.13548** (19 authors; abstract: "human feedback may also encourage model responses that match user beliefs over truthful ones")
- Character-level row → **Zhang, Cao & You, arXiv:2410.19730** (counting ability vs tokenization; TC⁰ depth argument)
- Fluent confabulation / citation drift rows → the slide 9–10 corpus (Zhao arXiv:2605.07723; Sakai arXiv:2601.18724)

### 10. Slide 5 — the strongest "why" is unused

**Ma, arXiv:2509.18529** (Part B §2.3): *dedicated DNA language models* — Nucleotide Transformer, HyenaDNA, DNABERT-2 — frequently fail **reverse-complement consistency**, producing inconsistent predictions for a sequence and its RC.

Suggested line: *"It's not just chat models — even purpose-built DNA language models fail reverse-complement consistency (Ma, arXiv:2509.18529)."* This preempts the obvious objection "you tested a general model; DNA models are trained for this."

### 11. Slide 14, Gate 1 — cite *Lost in the Middle*

**Liu et al., TACL 2024** — arXiv:2307.03172, **DOI 10.1162/tacl_a_00638** (⚠ Part B §D1: an earlier draft used 10.1162/tacl_a_**00637**, which is a *different paper* — use 00638).

Verified finding: performance "often highest when relevant information occurs at the beginning or end… significantly degrades when models must access relevant information in the middle of long contexts, **even for explicitly long-context models**."

This is the mechanistic basis for Gate 1's rule (verbatim quotes + page anchors): anchoring evidence where models actually attend. One citation strengthens the gate table's "Why" column.

### 12. Slides 13/15 — what publishers actually require (verified policy quotes)

Part B §4.1–4.2 verified quotable policy (live-fetched 6 Dec 2026):
- **ICMJE:** "Chatbots (such as ChatGPT)… should not be listed as authors because they cannot be responsible for the accuracy, integrity, and originality of the work." Disclosure required in the cover letter and manuscript.
- **COPE** (position, DOI 10.24318/cCVRZBms): "COPE joins organisations, such as WAME and the JAMA Network among others, to state that AI tools cannot be listed as an author of a paper."

This answers the inevitable Q&A: "what am I actually *required* to do?" (as opposed to internal norms).

**Related honesty note** (Part B §4.4): no public TIFR/NCBS AI-usage policy was findable on the institutes' websites as of 6 Dec 2026; the enforceable rules come from publishers (ICMJE/COPE). Optional slide line — also a light joke that lands with this audience: NCBS's own site blocks automated access (Anubis anti-bot), the irony of verifying institute policy with code.

**Caveat carried from research:** Nature/Science/PNAS policy pages were *not* verifiable in-session (redirect loops / 403s) — do not quote journal-specific wording without a manual browser check first (Part B §4.3).

---

## 🟢 Optional polish

| # | Slide | Change | Rationale |
|---|---|---|---|
| 13 | 16 (footer) | Replace "Backup demo screenshots & verbatim model outputs: demo-verification/ folder" with the public repo: `github.com/sreddybr3/ai-in-research` — "slides, verbatim outputs & the research-guard skills" | Repo is now public; the footer is the audience's takeaway pointer |
| 14 | 1 | "tested … the week of Dec 2, 2026" → "tested Dec 6, 2026" | Precision ethos; exact date is in VERIFIED-DEMO-GUIDE |
| 15 | 5 | Add the length tell: the model's RC is **29 letters** vs the 36-letter input — catchable without counting tokens | Reframe: "your eye catches the length; code catches everything" — upgrades the "nobody can verify by eye" beat instead of contradicting it |
| 16 | — | Benchmarks are unused research: Part A verified the full library (LAB-Bench/LitQA2, GPQA Diamond = 198 Qs, experts ~65%, PubMedQA, BioASQ, ProteinGym, BixBench, CASP17) but no deck slide uses them — apparently deliberate for 45 min | Cheapest recovery: a Q&A backup answer to "are models actually *good* at biology?" — CASP17 is already in slide 17's notes |
| 17 | 12 | "18+ core facilities" → "19 research facilities" | NCBS Annual Report 2018–19 says "nineteen Research Facilities"; RIO/IPMO are offices, not facilities (Part A §A2) |

---

## Speaker-notes fixes (summary)

- **Slide 13 notes:** "RIO's Sept-2026 mandate" → date unverified (see must-fix #5).
- All other notes reviewed and consistent with the research (slide 5 notes carry the correct ground-truth command; slide 17 checklist correctly scoped).

---

## Suggested application order

1. **Must-fixes 1–5** — small text edits, no structural change; rebuild + re-inspect + push. (#1 is talk-day critical.)
2. **Evidence upgrades 6–12** — change slide copy more substantively; each addition is already verified in `research/`, so no new verification round is needed. Highest audience impact: #6 (peer-reviewed PNAS anchor) and #10 (DNA-LM RC consistency).
3. **Polish 13–17** — independent, any order.

---

*Review compiled from `research/part-a-ncbs-benchmarks.md`, `research/part-b-technical.md`, and `demo-verification/VERIFIED-DEMO-GUIDE.md` against the v3 deck as of commit `baacd6a`.*
