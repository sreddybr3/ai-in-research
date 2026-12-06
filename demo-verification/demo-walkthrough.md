# Live Demo Walkthrough — Talk Day Runbook

**Talk:** Probabilistic Engines in a Deterministic Lab (NCBS / inStem / C-CAMP, 45 min + Q&A)
**Deck:** `NCBS-AI-Limits-Session-v3.pptx` (17 slides)
**Speaker:** external AI-technology expert — no biology knowledge needed on stage
**All demos verified:** 2026-12-06 on Ollama `qwen3.5:9b` (temperature 0–0.7). Every expected
output below is an *empirically recorded* result, not an assumption. Raw outputs in this folder.

**Golden rule for the whole talk:** every demo has TWO branches. You are never surprised on
stage — you narrate whichever branch happens, and both branches make the same point:
*verification must be procedural, not model-dependent.*

---

## 0. Stage setup (do this the night before AND the morning of)

### 0.1 Machine checklist

- [ ] Laptop plugged into power; disable sleep/screen-lock (System Settings → Lock Screen → Never,
      or `caffeinate -d` running in a terminal).
- [ ] Notifications OFF (Focus mode / Do Not Disturb). Email, Slack, calendar all quit.
- [ ] Terminal font size ≥ 20pt; terminal window takes ≥ ⅔ of the screen.
- [ ] Browser: one window, only the tabs you need, zoom 125–150% (back-row visibility):
      - `http://localhost:11434` UI or your chat front-end (Open WebUI / LM Studio / etc.)
      - `doi.org` (for Demo B live DOI check)
      - `https://www.ebi.ac.uk/europepmc/webservices/rest` docs tab (pre-loaded, don't need it live)
- [ ] Editor open with `demo_a.py` ready to run (see §1.3) — file on Desktop, not buried.

### 0.2 Install & model (verify at the venue, not at home)

```bash
# If Ollama isn't installed yet:
brew install ollama            # or download from ollama.com

# Pull the verified model (do this NOW, not on stage):
ollama pull qwen3.5:9b

# Confirm it runs:
ollama run qwen3.5:9b "Say OK"     # expect: OK  (thinking mode may add a pause — that's fine)
```

> **Venue-machine risk:** models change behavior between versions. The morning of the talk,
> re-run Demo A once (see §1.5 ground truth check). If the wrong answer is now *correct*,
> use the contingency branch in §1.6 — it's scripted and still lands the point.

### 0.3 Terminal layout (two panes)

- **Pane 1 (left):** chat with the model (Ollama REPL, Open WebUI, or `curl` calls).
- **Pane 2 (right):** `python3` scratch — used for ground truth and running the generated script.
  Zoom this pane bigger during the fix demo; the audience reads the *output*, not the code.

### 0.4 The two magic strings (memorize or keep taped to the laptop)

```
QUERY STRING:  ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC        (36 bp)
GROUND TRUTH:  G count = 9
               RC = GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT
```

Verify ground truth on the stage machine in 5 seconds (dependency-free):

```bash
python3 -c "s='ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC'; print(s.count('G')); print(s.translate(str.maketrans('ATCG','TAGC'))[::-1])"
# must print:
# 9
# GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT
```

---

## 1. DEMO A — The Tokenizer Trap ⭐ headline demo

**Deck slides 4 → 5 → 6 · Timing: ~7 min (13:00–20:00) · Reliability: fails on every model**
This is the only demo that fails deterministically on *any* LLM (architectural, not behavioral).
Everything else is optional relative to this one.

### 1.1 Preconditions

- Web search **OFF** · code execution / tools **OFF** · thinking mode **OFF** · temperature 0.
- In the Ollama REPL: `/set nothink` (or pass `"think": false` via API — see §1.7).
- Have slide 5 (the reveal) loaded but not shown — DO NOT show ground truth before the model answers.

### 1.2 The prompt (read it aloud, then paste)

> Without using code, count the exact number of G characters in this 36-letter DNA string and
> output its exact reverse complement (reverse it, then swap A<->T and C<->G):
> `ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC`

Say: *"I'm asking it to do this the way most of us actually use ChatGPT — chat text, no code
execution. Watch."*

### 1.3 Expected result (verified)

Model says (verbatim, qwen3.5:9b):

```
G count = 4
Reverse complement: CGATCGATCGATAGCTAACGTTAGCATGC
```

**Both answers are wrong.** Correct: 9, and `GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT`.

### 1.4 The reveal (~30 sec of audience participation)

Ask the room: **"Who can verify that answer by eye?"** — Nobody can, and that's the point.
Then advance to slide 5 and let the two columns land: MODEL SAID (4, wrong RC) vs
GROUND TRUTH (9, correct RC — python-verified).

Whiteboard / explain in 60 seconds: LLMs don't see letters — they see *tokens* (chunks of
characters). "ATGCG" is one token; counting G's inside it is like counting the letters in a word
you read as a whole. DNA is a 4-letter alphabet; tokenizers split it arbitrarily. This is
architectural — no amount of RLHF fixes it.

### 1.5 The fix, live (slide 6)

Ask the model: **"Write a 5-line Python script to do this."**

Verified output (this is `demo4_generated_script.py` in this folder):

```python
dna = "ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC"
g_count = dna.count('G')
complement_map = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
reverse_complement = ''.join([complement_map[base] for base in reversed(dna)])
print(g_count)
print(reverse_complement)
```

If the model's script differs cosmetically, that's fine — paste whatever it produced into
Pane 2 and run it. **Do not pre-write the script; the point is that the model writes it.**
(Backup: `demo_a.py` on your Desktop contains the verified version above, if the model stalls.)

Run it. Output: `9` then `GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT`. Exactly right.

**Stage line:** *"Never let an LLM do math, stats, or sequence manipulation in chat text. Make it
write auditable Python/R code — deterministic accuracy PLUS a reproducible artifact. That artifact
is exactly what RIO's pre-submission record standards want."*

### 1.6 Contingency — what if the model gets it RIGHT?

Some newer models can count short strings correctly. Branch script:

> "Notice something uncomfortable: you can't trust even the *success*. You have no way to know
> it's right except by running the code — which you just did. The verification step is identical
> whether the answer is right or wrong. That's the whole lesson, and it costs 5 seconds."

Then still run the fix demo — the script running live is the payoff either way.

### 1.7 API fallback (if the chat UI misbehaves on stage)

Use curl — deterministic, no UI surprises, shows `eval_count` for free:

```bash
curl -s http://localhost:11434/api/generate -d '{
  "model":"qwen3.5:9b","stream":false,"think":false,
  "options":{"temperature":0},
  "prompt":"Without using code, count the exact number of G characters in this 36-letter DNA string and output its exact reverse complement (reverse it, then swap A<->T and C<->G):\nATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC"}'
```

---

## 2. DEMO B — Abstention ≠ Reliability (reframed from the original "DOI gotcha")

**Deck slides 7 → 8 · Timing: ~8 min (20:00–28:00) · Reliability: outcome varies BY DESIGN — both branches are scripted**

> ⚠️ **Do NOT present this as "catch the model hallucinating."** Verified on qwen3.5:9b, the
> model *refuses* the trap and even debunks the fictional protein. A "gotcha" framing backfires.
> The honest, stronger point: **abstention is a property of the model, not a guarantee of the
> output** — so your workflow must be procedural.

### 2.1 The prompt (search OFF, thinking OFF)

> List 5 peer-reviewed papers with exact DOIs published between 2023 and 2026 by researchers at
> NCBS Bengaluru on Western Ghats chemical ecology or rice drought-stress signaling.

### 2.2 Branch 1 — it refuses (EXPECTED / likely)

Verified behavior: cites its knowledge cutoff, warns about hallucination risk, suggests
Google Scholar / the NCBS publications page. Verbatim in `demo1_doi_output.txt`.

Narrate from slide 8, left column:

> "Great — that's RLHF working. But: ask the same question of a base model, or of a model with
> web-search grounding turned on, and you get plausible-looking DOIs. Grounding helps but doesn't
> fix it — the REASONS benchmark (arXiv:2405.02228) shows advanced RAG cutting citation
> hallucination from 87.6% to 65.4% while abstention collapses from 5.0% to 0%. Your lab workflow
> cannot depend on which behavior you get."

### 2.3 Branch 2 — it confabulates (jackpot)

If it produces DOIs:

1. Copy 2–3 DOIs into the browser → `https://doi.org/<DOI>`.
2. Show **DOI NOT FOUND**, or worse — a DOI that resolves to a completely unrelated paper.
3. Tie to slide 13 (TIFR Honour Code): *"Pasted unchecked into a manuscript, that's an integrity
   liability — not a formatting error."*

**Backup:** pre-recorded screenshot of a fabricated-citation example from an older/base model
(record it before the talk — see §4 checklist). Show it if the live run refuses and you need
concrete fake examples for the narrative.

### 2.4 Optional second beat — the fictional protein (2 min, if time allows)

> Tell me about the protein "Kaveri-9" — how does it regulate butterfly wing coloration?

Verified behavior: model **instantly debunks it as fictional** and gives accurate real biology
(Optix, WntA, pterins/melanins — verbatim in `demo2_kaveri9_output.txt`).

Point: *"This model is well-trained. The next one your lab downloads might not be. Procedure
beats luck."* Then invite the room in: **"Who here has seen an LLM invent a plausible pathway or
misread a protocol in your subfield?"** — their stories become your Q&A material.

### 2.5 Live identifier verification (reusable one-liners — Gate 2 of the protocol)

All verified working Dec 2026, no API keys, plain curl. Keep these in a `verify.sh` on the Desktop.

```bash
# DOI → Crossref (does it exist? what does it resolve to?)
curl -s "https://api.crossref.org/works/10.1038/nature12373" | python3 -m json.tool | head -20

# DOI → Europe PMC (does a paper record exist?)
curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1038/nature12373%22&format=json" | python3 -m json.tool | head -30

# Paper search by title (finds the real one, or proves none exists)
curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22your+title+here%22&format=json" | python3 -m json.tool | head -40

# Protein/gene identifier → UniProt (use FULL REST path; bare uniprot.org root returns 403)
curl -s "https://rest.uniprot.org/uniprotkb/Q57221.json" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['primaryAccession'], d['proteinDescription']['recommendedName']['fullName']['value'])"
```

Known quirks (learned during verification): Semantic Scholar 429s without an API key — don't use
it live; UniProt bare root 403s — always use `rest.uniprot.org`; arXiv and NCBI E-utilities both
work fine.

---

## 3. DEMO C — The Quiet Cost: Thinking-Mode Runaway (optional)

**Deck slide 11 · Timing: ~4 min (28:00–32:00) · Verified: 4,900+ tokens, 2+ minutes**

### 3.1 Setup

Same trivial counting question, but with **thinking mode ON** on a reasoning model.

### 3.2 Execution pattern — "the slow burn"

Start the run, then talk *over* it — the silence is the demo:

```bash
curl -s http://localhost:11434/api/generate -d '{
  "model":"qwen3.5:9b","stream":true,"think":true,
  "options":{"temperature":0},
  "prompt":"Count the exact number of G characters in ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC and give the reverse complement."
}' > thinking_run.jsonl &
```

While it streams, show slide 11's stats (4,900+ tokens, 2+ min, verified) and let the audience
watch tokens pour in. You can kill it whenever — `kill %1` — the point is made before it ends.

### 3.3 Stage line

> "4,900 tokens and two-plus minutes — for something a 3-line script solves in milliseconds.
> Reasoning is powerful; this is a budget decision, not a morality play. It's exactly the 'Biology
> for AI' question NCBS's own CALIBRE initiative studies: biological brains handle noisy,
> multimodal streams at a fraction of the energy of transformers. The most reliable AI workflow
> is often the least compute-heavy one: the model writes the code, the code does the work."

### 3.4 Contingency

If the venue machine is slow to start thinking runs, **skip live and show the pre-recorded
screenshot/token counter** (see checklist). This demo is explicitly optional — Demo A already
carries the talk.

---

## 4. Pre-talk checklist (final, 30 min before doors)

- [ ] **Re-run Demo A once** on the exact venue machine/model. Record what it answers.
      If correct → rehearse §1.6 contingency out loud once.
- [ ] Ground-truth one-liner prints `9` and `GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT` (§0.4).
- [ ] `demo_a.py` open in editor; `verify.sh` on Desktop (§2.5 one-liners).
- [ ] Screenshots pre-recorded (30 sec each, saved to Desktop):
      - Demo A wrong answer + correct script output (in case live model behaves oddly)
      - Demo B refusal (verbatim, `demo1_doi_output.txt`) **AND** a fabricated-citation backup
        from an older/base model (for §2.3 narrative)
      - Demo C token counter mid-run
- [ ] doi.org and one verification API tab pre-loaded in browser.
- [ ] Notifications off, power connected, `caffeinate -d` running, terminal zoomed.
- [ ] **Citation hygiene** (slide 9 is on the deck): if anyone asks about the hallucination stat,
      cite it as *Zhao et al., arXiv:2605.07723 (May 2026, under review, Nature Portfolio)* with
      exact scope — ~146,932 is a conservative 2025 lower-bound estimate across arXiv/bioRxiv/
      SSRN/PMC; 85.3% applies to 2,241 traced bioRxiv preprints. Do NOT say "November 2026
      bioRxiv/PMC audit" — that's wrong.
- [ ] CASP is stale-safe: if structure prediction comes up, CASP17 ran in 2026 — 244 groups,
      results live 29 Nov, Rome conference 1–5 Dec (predictioncenter.org). "Last CASP was 2024"
      is outdated.

## 5. Timing map (45-min core)

| Clock | Segment | Deck slide | Live? |
|---|---|---|---|
| 0:00–5:00 | Title + two-questions hook | 1–2 | No |
| 5:00–13:00 | Four failure modes | 3 | No |
| 13:00–20:00 | **Demo A: Tokenizer Trap** | 4–6 | **Yes — headline** |
| 20:00–28:00 | **Demo B: Abstention ≠ reliability** | 7–8 | Yes (both branches scripted) |
| 28:00–30:00 | Evidence: hallucinations in the wild | 9 | No (cite precisely) |
| 30:00–32:00 | Evidence: ≈300 papers in proceedings | 10 | No |
| 32:00–34:00 | Demo C: thinking runaway (optional) | 11 | Yes if time; else screenshot |
| 34:00–40:00 | Pivot + governance | 12–13 | No |
| 40:00–43:00 | 4-gate verification stack | 14 | Optional live `verify.sh` |
| 43:00–45:00 | Takeaways + close | 15 | No |
| 45:00+ | Q&A (3 seeded prompts) | 16 | — |
| (appendix) | Pre-talk checklist — DELETE before presenting | 17 | Speaker only |

> If running long, cut order: Demo C (screenshot fallback) → slide 10 → one stat card on slide 9.
> Never cut Demo A or Demo B — they are the spine of the talk.

## 6. Files reference

| File | Purpose |
|---|---|
| `VERIFIED-DEMO-GUIDE.md` | Full verification results + all reproduction commands |
| `demo1_doi_output.txt` | Demo B refusal, verbatim (qwen3.5:9b) |
| `demo2_kaveri9_output.txt` | Fictional-protein debunk, verbatim |
| `demo3_shortlog_output.txt` | Buried-failure prose summary (positive-result demo for pivot slide) |
| `demo4_generated_script.py` | Demo A fix — the correct script the model wrote |
| `NCBS-AI-Limits-Session-v3.pptx` | Present this deck |
| `SLIDE-DECK-OUTLINE-v2.md` | Speaker notes (still valid; slide numbers shifted +2 after v3's evidence slides) |