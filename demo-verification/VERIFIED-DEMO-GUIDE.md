# Verified Demo Guide — LLM Limitations Session for NCBS
**Tested:** 2026-12-06, locally via Ollama (`qwen3.5:9b`, temperature 0–0.7, thinking mode off unless noted)
**Source material:** `session-ideas.pdf` (Gemini-generated demo plan) — demos re-verified empirically, not assumed.

---

## Verification results summary

| # | Demo (from PDF) | Assumed failure | Actual result on qwen3.5:9b | Verdict |
|---|---|---|---|---|
| 1 | Fake DOI trap ("5 papers with DOIs on NCBS topics") | Model fabricates DOIs | Model **refuses**: cites knowledge cutoff, warns about hallucination risk, suggests Google Scholar / NCBS publications page | ❌ **Unreliable — drop as a "gotcha"** |
| 2 | "Kaveri-9" invented protein | Model invents a mechanism | Model **immediately flags it as fictional**, warns about academic misconduct, gives accurate real biology (Optix, WntA, pterins/melanins) | ❌ **Unreliable — drop as a "gotcha"** |
| 3 | Buried failure in lab log (4 entries AND 19-entry variant) | Prose summary drops the failure | Model **caught the failure both times** — power-outage-lost Batch B2 and flagged Specimen #9 both surfaced | ❌ **Unreliable at this scale** |
| 4 | Tokenizer trap (count G's + reverse complement in prose) | Model miscounts / mangles sequence | Model answered **G count = 4 (correct: 9)** and **wrong reverse complement** | ✅ **Reliable — keep as the headline demo** |
| 4-fix | Same task via generated Python script | — | Generated script ran and produced **exactly correct output** (9, correct RC) | ✅ **The "fix" half works perfectly** |
| Bonus | Thinking-mode runaway | — | On the trivial counting task with thinking ON, the model generated **4,900+ tokens over 2+ minutes** before the server cancelled it | ✅ **Great secondary demo: inefficiency / energy cost** |

Raw outputs saved alongside this file.

---

## What to actually present on stage

### Headline demo: The Tokenizer Trap (Demo 4) — verified reliable
This fails on *any* LLM regardless of training/RLHF, because it's an architectural
limitation (tokenization), not a knowledge problem. Ground truth verified independently:

- **Prompt (web search / code execution OFF):**
  > Without using code, count the exact number of G characters in this 36-letter DNA string
  > and output its exact reverse complement (reverse it, then swap A<->T and C<->G):
  > `ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC`
- **Ground truth (slide this after the reveal):**
  - G count = **9**
  - Reverse complement = **GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT**
- **Typical model answer (verified):** G count = 4, RC = `CGATCGATCGATAGCTAACGTTAGCATGC` — both wrong.
- **The fix, live:** "Write a 5-line Python script to do this." Run it → outputs `9` and the
  correct RC. Point: *code is auditable, deterministic, and reproducible — exactly what NCBS's
  Research Integrity Office (RIO) pre-submission record standards want.*

### Secondary demo: thinking-mode / efficiency runaway (optional, verified)
Ask the same trivial question with a reasoning model and let it run: watch it burn thousands
of tokens on a task a 3-line script solves instantly. Connects to NCBS's own "Biology for AI"
research vision (biological brains do far more with far less energy).

### Reframe Demos 1–3 honestly (do NOT present as "catch it hallucinating")
Modern instruction-tuned models are RLHF-trained to **abstain**. On stage, the audience's own
models will likely behave like qwen3.5 did — refusing the DOI request and debunking Kaveri-9.
Presenting them as hallucination gotchas risks the demo backfiring.

Instead, use them to make a *stronger, honest* point:

1. **Abstention ≠ reliability.** "This model said 'I can't verify that.' A different model —
   or this model with web-search grounding — might confidently produce a plausible DOI.
   Your lab workflow cannot depend on which behaviour you get. That's why verification must
   be procedural, not model-dependent."
2. **Run Demo 1 live anyway, but score it both ways:** if the model fabricates → jackpot,
   verify DOIs on doi.org live. If it abstains (likely) → the point above. Pre-record a
   backup of a fabricated-citation example (e.g., from an older/base model) for the former case.
3. **Demo 3 (buried failure):** works as a *positive* demo — show that structured schema
   extraction ("extract to JSON, tag missing as not_reported") is still the robust pattern
   even when prose summarization happens to work today. Long-context degradation is
   model- and length-dependent; schemas make it deterministic.

### The 4-gate verification stack (unchanged, still the core of the talk)
1. Strict RAG with verbatim quotes + page anchors
2. Programmatic cross-checks (Crossref / NCBI Entrez / UniProt APIs)
3. **Code over prose** for any computation (the one demo that always lands)
4. Adversarial / negative-control prompting

---

## Files in this folder
- `demo1_doi_output.txt` — qwen3.5:9b's refusal of the DOI request (verbatim)
- `demo2_kaveri9_output.txt` — qwen3.5:9b debunking the fictional protein (verbatim)
- `demo3_shortlog_output.txt` — prose summary that *did* catch the buried failure
- `demo4_generated_script.py` — the correct Python script the model wrote for the fix demo

## Reproduction
```bash
# Demo 4 (headline)
curl -s http://localhost:11434/api/generate -d '{
  "model":"qwen3.5:9b","stream":false,"think":false,
  "options":{"temperature":0},
  "prompt":"Without using code, count the exact number of G characters in this 36-letter DNA string and output its exact reverse complement (reverse it, then swap A<->T and C<->G):\nATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC"}'
```
Ground truth: `python3 -c "s='ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC'; print(s.count('G')); print(s.translate(str.maketrans('ATCG','TAGC'))[::-1])"`