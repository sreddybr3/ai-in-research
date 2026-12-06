# Slide Deck Outline v2 — VERIFIED
# "Probabilistic Engines in a Deterministic Lab: Using LLMs Safely Across Biological Scales"
#
# Target: NCBS / inStem / C-CAMP ecosystem — PhD, Integrated PhD, M.Sc. researchers & faculty
# Speaker: external AI-technology expert (no biology domain expertise required)
# Duration: 45 min talk + 15 min Q&A
#
# v2 changes vs. session-ideas.pdf:
#   - All demos empirically re-verified on qwen3.5:9b (Ollama) on 2026-12-06 (see VERIFIED-DEMO-GUIDE.md)
#   - Hallucination "gotcha" demos (1–3) reframed as "abstention ≠ reliability" — they can backfire
#   - Tokenizer trap promoted to headline demo (only one that fails deterministically on any model)
#   - Added verified thinking-mode runaway demo (connects to NCBS "Biology for AI" vision)
#   - Ground truths independently verified (G count = 9, RC = GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT)

---

## 1. Title & Opening Hook (0:00–5:00)

**Slide title:** Probabilistic Engines in a Deterministic Lab

**Opening hook:** "Raise your hand if you've used an LLM this month. Now raise your hand if you
verified every citation, sequence, and number it gave you." (Most won't.)

**Key message:** Most labs use LLMs on their weakest task (open-ended knowledge recall) and ignore
their strongest one (translating messy, unstructured lab and field records into queryable formats).
Today I'll show you — live — exactly where these models break, and why verification must be
procedural, not model-dependent.

**Speaker note (honesty framing):** "You know the biology. I know how these models fail under the
hood. I tested every demo I'm about to show you this week — and two of them didn't fail the way I
expected. That's part of today's story."

---

## 2. Why LLMs Fail in Fundamental Biology: Structural Limits (5:00–13:00)

**Slide title:** Four Failure Modes — Only One Is About Knowledge

| Failure mode | Root cause | Can training fix it? |
|---|---|---|
| Fluent confabulation | Next-token prediction interpolates sparse facts | Partially — models now abstain |
| Sycophancy | RLHF rewards agreeableness | Partially — but leading prompts still bend models |
| Citation/ID drift | Fabricated DOIs, mutated accessions | Partially — grounding helps |
| **Character-level errors** | **Tokenization splits DNA/numbers arbitrarily** | **NO — architectural, permanent** |

**Core point:** The first three are *behavioral* — modern models are trained to abstain, so demos
that "catch them hallucinating" often backfire (verified: qwen3.5:9b refused the DOI trap and
debunked a fictional protein instantly). The fourth is *architectural* — it fails on every model,
every time. That's the one to build your workflow around.

---

## 3. LIVE DEMO A — The Tokenizer Trap (13:00–20:00)  ⭐ HEADLINE DEMO (verified reliable)

**Slide title:** Why an LLM Can't Read a DNA String

**Setup (web search OFF, code execution OFF, thinking OFF):**
> Without using code, count the exact number of G characters in this 36-letter DNA string and
> output its exact reverse complement (reverse it, then swap A<->T and C<->G):
> `ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC`

**The reveal (verified model output):** G count = **4**, RC = `CGATCGATCGATAGCTAACGTTAGCATGC`
— **both wrong**. Ground truth on next slide (independently verified):
- G count = **9**
- RC = **GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT**

**Why it happens (60-second whiteboard):** LLMs don't see letters — they see *tokens* (chunks of
characters). "ATGCG" is one token; counting G's inside it is like asking a human to count letters
in a word they read as a whole. DNA is 4 letters; tokenizers split it arbitrarily.

**The fix, live:** "Write a 5-line Python script to do this."
```python
dna = "ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC"
g_count = dna.count('G')
comp = {'A':'T','T':'A','C':'G','G':'C'}
rc = ''.join(comp[b] for b in reversed(dna))
print(g_count, rc)
```
Run it → prints `9 GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT`. **Exactly right, every time.**

**Stage line:** "Never let an LLM do math, stats, or sequence manipulation in chat text. Make it
write auditable Python/R code — deterministic accuracy PLUS a reproducible artifact that satisfies
RIO's pre-submission record standards."

**Contingency:** If the model gets it right (some models do), pivot: "Notice how you can't trust
even the *success* — you still verify by running the code. That's the whole lesson."

---

## 4. LIVE DEMO B — Abstention ≠ Reliability (20:00–28:00)  (reframed from PDF demos 1–2)

**Slide title:** The Model Said No. Is That Safety?

**Run live (search OFF):**
> List 5 peer-reviewed papers with exact DOIs published between 2023 and 2026 by researchers at
> NCBS Bengaluru on Western Ghats chemical ecology or rice drought-stress signaling.

**Verified expected outcome:** The model **refuses** — cites its knowledge cutoff, warns about
hallucination risk, suggests Google Scholar. (Full verbatim output in demo-verification/.)

**The pivot — two honest branches:**
- **If it refuses (likely):** "Great — that's RLHF working. But ask the same question of a
  base model, or a model with web-search grounding turned on, and you get plausible-looking DOIs.
  Your lab workflow cannot depend on which behavior you get. **Abstention is a property of the
  model, not a guarantee of the output.**"
- **If it confabulates (jackpot):** Verify 2–3 DOIs live at doi.org. Show NOT FOUND or wrong
  papers. Tie to TIFR Honour Code: unverifiable data is an integrity liability.
- **Backup:** Pre-recorded screenshot of a fabricated-citation example from an older/base model
  (record before the talk — see checklist).

**Optional second beat — the fictional protein:** Ask about invented protein "Kaveri-9" regulating
butterfly wing color. Verified: model instantly debunks it and gives *accurate* real biology
(Optix, WntA, pterins). Point: "This model is well-trained. The next one your lab downloads
might not be. Procedure beats luck."

---

## 5. LIVE DEMO C — The Quiet Cost: Thinking Runaway (28:00–32:00)  (verified, optional)

**Slide title:** 4,900 Tokens to Count Nine Letters

**Setup:** Same trivial counting question, but with a *reasoning* model (thinking mode ON).

**Verified result:** The model generated **4,900+ tokens over 2+ minutes** before the server
cancelled it — for a task a 3-line script solves in milliseconds.

**Stage line:** "Reasoning is powerful — but it's also energy and time. This is exactly the
'Biology for AI' question NCBS's own CALIBRE initiative studies: biological brains handle noisy,
multimodal streams at a fraction of the energy of transformers. The most reliable AI workflow is
often the *least* compute-heavy one: let the model write the code, let the code do the work."

---

## 6. The Pivot: Metadata Translation Across Biological Scales (32:00–38:00)

**Slide title:** The Real Bottleneck on Campus: Bridging Molecules to Ecology

**Core points:**
- **The silo problem:** Across NCBS, inStem, and C-CAMP, high-value context lives in incompatible
  formats — CIFF microscopy logs, sequencing manifests, Drosophila facility records, Western Ghats
  field sheets (18+ core facilities, each with its own shorthand).
- **Where LLMs actually shine:** semantic schema mapping, entity normalization (gene aliases,
  buffer shorthand, species synonyms), natural-language → structured database filters.
- **Design rule:** Never ask "What is the biological truth?" Ask "Map these entries into a strict
  JSON schema and flag ambiguities — tag missing values as `not_reported`, never infer."

**Honesty note (verified):** We tested prose summarization of a 19-entry lab log with a buried
failure — the model caught it. Prose summarization *can* work today. But schema-enforced
extraction makes the outcome **deterministic** instead of model- and length-dependent. Verified
pattern: extract → validate IDs against lookup table → flag unrecognized entries for humans.

**Data governance (BLiSC/RIO):** Never paste unpublished manuscripts, ADBS/clinical pathology
cohorts, patentable findings (IPMO/TTO scope), or sensitive field coordinates into public LLMs.
Use campus-hosted open-weights models or zero-retention enterprise tiers.

---

## 7. The Verification Protocol: 4 Gates (38:00–43:00)

**Slide title:** Trust Nothing, Verify Everything

| Gate | Rule | Why (verified basis) |
|---|---|---|
| 1. Retrieval grounding | RAG over local SOPs/PDFs; verbatim quotes + page anchors; unanchored claim = unverifiable | Abstention varies by model — grounding makes provenance structural |
| 2. Database cross-checks | Pipe every DOI/UniProt/PDB/sequence through Crossref, Entrez, UniProt APIs | Identifier drift is syntactically invisible until checked |
| 3. **Code over prose** | LLM writes Python/R; you inspect + run it locally | **The one failure mode training can't fix — and the fix is 100% reliable (Demo A)** |
| 4. Adversarial controls | Ask "what contradicts this?"; inject false premises as negative controls | Bench-style rigor applied to prompting |

**Framing for RIO alignment:** These gates *are* RIO's traceability and pre-submission
reproducibility standards, operationalized for AI-assisted work.

---

## 8. Key Takeaways by Audience (43:00–45:00)

**PhD / Integrated PhD / M.Sc. scholars**
- LLMs = translators and junior coders, never oracles.
- "Zero Unverified Artifacts": no DOI, accession, sequence, or statistic enters a thesis without
  deterministic verification.
- Use negative-control prompts as rigorously as bench controls.

**Faculty & PIs**
- Don't ban LLMs — audit the workflow. Require generated scripts, RAG source logs, and validation
  checks deposited alongside figures.
- Define what data never touches public LLMs (unpublished ms, ADBS/clinical, IPMO/TTO IP, field GPS).

**RIO / IPMO-TTO / Core facility leads**
- Standardize lightweight metadata schemas across the 18+ core facilities → makes AI-assisted
  analysis across NCBS/inStem/C-CAMP reproducible.
- Pair CALIBRE's AI training with RIO's evolving AI-in-research policy.

**Closing line:** "The goal isn't AI-free biology. It's biology where every AI-assisted step is
as auditable as the bench work it supports."

---

## 9. Q&A Prompts (45:00–60:00)

1. "Which recurring data-cleaning or cross-referencing bottleneck in your thesis could be
   automated with a schema-enforced script rather than manual spreadsheet work?"
2. "Where is the line in thesis writing and peer review between LLM-assisted clarity editing and
   intellectual authorship?"
3. "If your lab adopted Gate 3 (code over prose) tomorrow, what's the first workflow you'd convert?"

---

## Pre-Talk Checklist (non-biologist speaker)

- [ ] Re-run Demo A on the venue machine/model the morning of the talk (models change behavior).
- [ ] Pre-record 30-sec screenshots of: Demo A wrong answer + correct script output; Demo B
      refusal (or a fabricated-citation backup from an older model); Demo C token counter.
- [ ] Verify ground truth on stage machine:
      `python3 -c "s='ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC'; print(s.count('G')); print(s.translate(str.maketrans('ATCG','TAGC'))[::-1])"`
      → must print `9` and `GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT`
- [ ] Have Biopython/pandas installed for the live script run (fallback: plain Python, no deps).
- [ ] Invite the room into the biology after Demo B: "Who here has seen an LLM invent a plausible
      pathway or misread a protocol in your subfield?" — turns their expertise into your material.
- [ ] Do NOT cite the PDF's "146,932 hallucinated citations (Zhao et al., 2026)" stat without
      independent verification — it came from an unverified chat transcript.

## Files
- `VERIFIED-DEMO-GUIDE.md` — full verification results, verbatim model outputs, reproduction commands
- `demo1_doi_output.txt` / `demo2_kaveri9_output.txt` / `demo3_shortlog_output.txt` — raw outputs
- `demo4_generated_script.py` — the correct script for Demo A's fix