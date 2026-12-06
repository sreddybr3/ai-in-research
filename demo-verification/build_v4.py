#!/usr/bin/env python
"""Build NCBS-AI-Limits-Session-v4.pptx from v3.pptx.

v4 = the "more context" pass (see dsv41flash-review.md and the Dec 2026 review
conversation). All additions are already verified in research/ — no new claims.

Section A — verified evidence added in place:
  A1. Slide 5: length tell ("29 letters vs 36") + DNA-LM reverse-complement
      consistency failure (Ma, arXiv:2509.18529).
  A2. Slide 8: Naser arXiv:2603.03299 — 10 models / 69,557 citation checks /
      11.4-56.8% / none spontaneous when unprompted.
  A3. Slide 9: 78.8% of non-existent citations passed arXiv moderation
      (secondary-flagged; noted in speaker notes).
  A4. Slide 10: PNAS 500k-paper audit (DOI 10.1073/pnas.2623869123) +
      two clinical studies (Rhinology 10.4193/rhin26.460, Crit Care Explor
      10.1097/cce.0000000000001474); drop the overstated "only".
  A5. Slide 13: ICMJE + COPE enforced-authorship quotes + honesty line
      (no public TIFR/NCBS AI policy found as of Dec 2026).
  A6. Slide 14: Gate 1 gains "Lost in the Middle" (TACL 2024,
      DOI 10.1162/tacl_a_00638); each gate mapped to its research-guard skill.
  A7. Slide 16 (Q&A): benchmark backup answer (GPQA Diamond, LAB-Bench,
      CASP17) as footer + speaker note.
  A8. Slide 17 (checklist): morning-of API smoke-test bullet.

Section B — new slides:
  B1. "Verification in the wild" meta slide (after Protocol, before
      Takeaways): the planning doc's Zhao citation needed date/corpus/scope
      corrections and was still real -> verification is quality control.
  B2. "Sources" appendix (after Q&A, before the speaker-only checklist).

Section C — precision/polish:
  C1. Slide 1: "week of Dec 2" -> "on Dec 6, 2026".
  C2. Slide 11: CALIBRE reworded to what Part A A1 verifies (neuromorphic
      aim) instead of the over-specific energy characterization.
  C3. Slides 12 & 15: "18+ core facilities" -> "19 research facilities"
      (NCBS Annual Report 2018-19).
  C4. Slide 6: on-slide stdlib/no-install one-liner.

Speaker notes: new notes for slides 9-10 (new), appended citation IDs for
13/14/16, new notes for both new slides.

Layout rule: every grown box is asserted against its card/slide bounds in the
verification step at the bottom of this file's companion checks.

Usage (paths resolve relative to this file):

    pip install python-pptx
    python build_v4.py

Writes NCBS-AI-Limits-Session-v4.pptx next to this script.
"""
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

HERE = Path(__file__).resolve().parent
SRC = str(HERE / "NCBS-AI-Limits-Session-v3.pptx")
DST = str(HERE / "NCBS-AI-Limits-Session-v4.pptx")

NAVY = RGBColor(0x12, 0x26, 0x3A)
TEAL = RGBColor(0x14, 0x7D, 0x77)
LT_TEAL = RGBColor(0x8F, 0xC9, 0xC5)
GRAY = RGBColor(0x5A, 0x64, 0x6E)
RED = RGBColor(0xC0, 0x39, 0x2B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BORDER = RGBColor(0xD5, 0xDD, 0xE2)
DARK = RGBColor(0x22, 0x2A, 0x32)
LIGHT = RGBColor(0xEF, 0xF5, 0xF4)

prs = Presentation(SRC)
s = prs.slides


def find_shape(slide, contains):
    for sh in slide.shapes:
        if sh.has_text_frame and contains in sh.text_frame.text:
            return sh
    raise KeyError(f"shape containing {contains!r} not found")


def add_para(tf, runs, space_before=4):
    """runs: list of (text, bold, color, size_pt). Appended paragraph."""
    p = tf.add_paragraph()
    if space_before:
        p.space_before = Pt(space_before)
    for text, bold, color, size in runs:
        r = p.add_run()
        r.text = text
        r.font.name = "Calibri"
        r.font.bold = bold
        r.font.color.rgb = color
        r.font.size = Pt(size)
    return p


def insert_para(tf, idx, runs, space_before=4):
    """Like add_para but inserted at paragraph index idx."""
    p = add_para(tf, runs, space_before)
    body = p._p.getparent()
    body.remove(p._p)
    tf.paragraphs[idx]._p.addprevious(p._p)
    return p


def replace_run_text(tf, old, new):
    """Replace old -> new inside the single run that contains it."""
    for para in tf.paragraphs:
        for r in para.runs:
            if old in r.text:
                r.text = r.text.replace(old, new)
                return
    raise KeyError(f"text {old!r} not found in any run")


def set_box(shape, top=None, height=None):
    if top is not None:
        shape.top = Inches(top)
    if height is not None:
        shape.height = Inches(height)


# ============================================================ Section A / C1-C4
# --- C1. Slide 1: exact test date ------------------------------------------
replace_run_text(
    find_shape(s[0], "empirically tested").text_frame,
    "the week of Dec 2, 2026",
    "on Dec 6, 2026",
)

# --- C4. Slide 6: stdlib one-liner in the stage band -----------------------
sh = find_shape(s[5], "Never let an LLM do math")
add_para(sh.text_frame, [
    ("Dependency-free:  ", True, TEAL, 14.0),
    ("plain Python 3 — no Biopython, no pip install, runs on any machine.",
     False, DARK, 14.0),
])

# --- A1. Slide 5: length tell + DNA-LM line --------------------------------
model_box = find_shape(s[4], "CGATCGATCGATAGCTAACGTTAGCATGC")
add_para(model_box.text_frame, [
    ("Wrong length too — 29 letters vs the 36-letter input.", True, RED, 14.0),
], space_before=8)

why_box = find_shape(s[4], "LLMs don't see letters")
set_box(why_box, height=1.35)  # card bottom is 6.8; text est. ends 6.73
add_para(why_box.text_frame, [
    ("Not just chat models:  ", True, TEAL, 13.5),
    ("purpose-built DNA language models — Nucleotide Transformer, HyenaDNA, "
     "DNABERT-2 — frequently fail reverse-complement consistency "
     "(Ma, arXiv:2509.18529).", False, DARK, 13.5),
])

# --- A2. Slide 8: Naser evidence, inserted above the second-beat line ------
band = find_shape(s[7], "Optional second beat")
set_box(band, height=1.55)             # box bottom 7.10
for sh in s[7].shapes:                 # grow the band card too (bottom 7.15)
    if sh.shape_type == 1 and abs(sh.top - Inches(5.35)) < 10000:
        sh.height = Inches(1.8)
insert_para(band.text_frame, 0, [
    ("Measured, not assumed:  ", True, TEAL, 13.5),
    ("across 10 deployed LLMs and 69,557 citation checks, fabrication ran "
     "11.4–56.8% — and no model generated citations when unprompted "
     "(Naser, arXiv:2603.03299). Prompt framing sets the risk; verification "
     "closes it.", False, DARK, 13.5),
])

# --- A3. Slide 9: 78.8% moderation fact under the citation -----------------
cite_card = next(sh for sh in s[8].shapes
                 if sh.shape_type == 1 and abs(sh.top - Inches(1.5)) < 10000)
cite_box = find_shape(s[8], "Zhao, Wang, Stuart")
set_box(cite_card, height=1.4)         # card bottom 2.90
set_box(cite_box, height=1.15)         # box bottom 2.81
add_para(cite_box.text_frame, [
    ("Also:  ", True, TEAL, 13.0),
    ("78.8% of non-existent citations passed arXiv's moderation — "
     "screening doesn't catch them either.", False, DARK, 13.0),
])
# shift the three stat cards + their text down to keep a 0.30" gap
for sh in s[8].shapes:
    if sh.shape_type != 1:
        continue
    if abs(sh.top - Inches(2.95)) < 10000:      # stat cards
        sh.top = Inches(3.2)
        sh.height = Inches(2.3)
    elif abs(sh.top - Inches(5.85)) < 10000:    # stage band card
        pass
for name_top in (3.15,):
    for sh in s[8].shapes:
        if sh.has_text_frame and abs(sh.top - Inches(name_top)) < 10000:
            sh.top = Inches(3.4)
            sh.height = Inches(1.95)

# --- A4. Slide 10: drop "only"; PNAS bullet; clinical line in stage band ---
left_card = find_shape(s[9], "HalluCitation Matters")
replace_run_text(left_card.text_frame,
                 "Half were identified only at EMNLP 2025",
                 "Half were identified at EMNLP 2025")
add_para(left_card.text_frame, [
    ("▸ ", True, TEAL, 14.5),
    ("Peer-reviewed corroboration: PNAS audited 500,000 papers — "
     "fabricated references sit in the published record, not just preprints "
     "(DOI 10.1073/pnas.2623869123).", False, DARK, 14.5),
])
stage10 = find_shape(s[9], "This is not a toy problem")
set_box(stage10, height=1.2)
for sh in s[9].shapes:
    if sh.shape_type == 1 and abs(sh.top - Inches(5.45)) < 10000:
        sh.height = Inches(1.45)
add_para(stage10.text_frame, [
    ("Not just CS proceedings:  ", True, TEAL, 14.0),
    ("two peer-reviewed clinical studies found the same problem — "
     "Rhinology 2026 (10.4193/rhin26.460) and Critical Care Explor 2026 "
     "(10.1097/cce.0000000000001474).", False, DARK, 14.0),
])

# --- C2. Slide 11: CALIBRE reworded to the verified aim --------------------
replace_run_text(
    find_shape(s[10], "CALIBRE").text_frame,
    "CALIBRE's “Biology for AI” track studies how biological brains "
    "handle noisy, multimodal streams at a fraction of the energy of "
    "transformers.",
    "CALIBRE's “Biology for AI” direction applies a brain-inspired "
    "(neuromorphic) approach to advance AI — per its own project "
    "description.",
)

# --- C3. Slides 12 & 15: 19 research facilities ----------------------------
replace_run_text(find_shape(s[11], "The silo problem").text_frame,
                 "18+ core facilities", "19 research facilities")
replace_run_text(find_shape(s[14], "Standardize lightweight").text_frame,
                 "the 18+ core facilities", "the 19 research facilities")

# --- A5. Slide 13: ICMJE / COPE + honesty line -----------------------------
gov = find_shape(s[12], "TIFR Honour Code")
set_box(gov, top=5.45, height=1.95)    # cards end 5.20; text est. ends 7.20
add_para(gov.text_frame, [
    ("Publishers enforce it:  ", True, TEAL, 13.0),
    ("ICMJE — “Chatbots… should not be listed as authors because they "
     "cannot be responsible for the accuracy, integrity, and originality of "
     "the work.”  ·  COPE — “AI tools cannot be listed as an author of a "
     "paper” (DOI 10.24318/cCVRZBms).", False, DARK, 13.0),
])
add_para(gov.text_frame, [
    ("And honestly:  ", True, TEAL, 12.5),
    ("no public TIFR/NCBS AI-use policy was findable as of Dec 2026 — for "
     "publications, the enforceable rules are the publishers'.",
     False, DARK, 12.5),
])

# --- A6. Slide 14: Gate 1 why-cell + skill-mapping line --------------------
tbl = next(sh.table for sh in s[13].shapes if sh.has_table)
cell = tbl.cell(1, 2)
para0 = cell.text_frame.paragraphs[0]
assert len(para0.runs) == 1, f"unexpected runs: {len(para0.runs)}"
para0.runs[0].text = (
    "Abstention varies by model — grounding makes provenance structural. "
    "But RAG cuts hallucination without restoring abstention (REASONS, "
    "arXiv:2405.02228); and relevant info mid-context degrades answers "
    "(Lost in the Middle, TACL 2024)"
)
gate_note = find_shape(s[13], "These gates ARE RIO's")
set_box(gate_note, height=1.15)        # text est. bottom 7.05
add_para(gate_note.text_frame, [
    ("Each gate ships as a skill:  ", True, TEAL, 13.0),
    ("Gate 1 → research-guard-grounding · Gate 2 → research-guard-citations "
     "· Gate 3 → research-guard-sequences · Gate 4 → negative-control prompt "
     "checklist (ncbs-skills/).", False, DARK, 13.0),
])

# --- A7. Slide 16 (Q&A): benchmark backup footer ---------------------------
qa_foot = find_shape(s[15], "Backup demo screenshots")
set_box(qa_foot, top=6.6, height=0.85)  # Q3 box ends 6.50; text est. 7.28
add_para(qa_foot.text_frame, [
    ("Backup answer — are models actually good at biology?  ", True, NAVY, 12.5),
    ("GPQA Diamond: 198 grad-level questions, experts ~65% · "
     "LAB-Bench (LitQA2) · CASP17 — 244 groups, Rome, Dec 2026.",
     False, DARK, 12.5),
])

# --- A8. Slide 17 (checklist): morning-of API smoke test -------------------
chk = find_shape(s[16], "Plain Python only")
arrow = chk.text_frame.paragraphs[0].runs[0]
add_para(chk.text_frame, [
    ("▸ ", True, arrow.font.color.rgb if arrow.font.color and
     arrow.font.color.type else TEAL, 14.0),
    ("Morning of: smoke-test the verification endpoints — Crossref, OpenAlex, "
     "arXiv, UniProt, E-utilities (expect HTTP 200). Europe PMC is flaky → "
     "fall back to OpenAlex; any API down → use the pre-recorded captures.",
     False, DARK, 14.0),
])

# ============================================================ Speaker notes
def notes(idx, text, append=False):
    tf = s[idx].notes_slide.notes_text_frame
    if append and tf.text.strip():
        tf.text = tf.text.rstrip() + "\n\n" + text
    else:
        tf.text = text


notes(8, (
    "Zhao et al., 'LLM hallucinations in the wild,' arXiv:2605.07723 "
    "(8 May 2026; under review at Nature Portfolio). 2.5M papers / 111M refs "
    "across four corpora; ~146,932 = conservative 2025 projection (the authors "
    "call it 'very likely a lower bound'); 85.3% = the 2,241 traced bioRxiv "
    "preprints (SI S2.7). The 78.8% moderation figure is verified via the "
    "paper plus multiple citing sources — say 'verified through citing "
    "sources' if challenged. Full trail: research/part-a-ncbs-benchmarks.md "
    "section B."
))
notes(9, (
    "Sakai et al. arXiv:2601.18724; Chen et al. arXiv:2604.18880; Russinovich "
    "et al. arXiv:2607.00738. PNAS: 'Evaluation of possibly fabricated "
    "references in 500,000 science, engineering, and computing papers,' DOI "
    "10.1073/pnas.2623869123 (PMID 42932666) — verified via Europe PMC REST "
    "and NCBI efetch, 6 Dec 2026. Clinical: Rhinology 2026, DOI "
    "10.4193/rhin26.460; Crit Care Explor 2026, DOI "
    "10.1097/cce.0000000000001474."
))
notes(12, (
    "Publisher rules: ICMJE recommendations, AI-use-by-authors page; COPE "
    "position 'Authorship and AI tools,' DOI 10.24318/cCVRZBms (both fetched "
    "6 Dec 2026). Honest Q&A line: no public TIFR/NCBS AI-use policy was "
    "findable as of Dec 2026 (part-b section 4.4) — suggest asking the "
    "library/academics office. Nature/Science/PNAS policy pages were "
    "access-blocked: do NOT quote journal-specific wording without a manual "
    "browser check first."
), append=True)
notes(13, (
    "Gate 1 basis: Liu et al., 'Lost in the Middle,' TACL 2024, "
    "arXiv:2307.03172, DOI 10.1162/tacl_a_00638 (NOT 00637 — that is a "
    "different paper). The three skills live in ncbs-skills/ "
    "(research-guard-grounding / -citations / -sequences); Gate 4 is the "
    "negative-control prompt checklist in the same family."
), append=True)
notes(15, (
    "Benchmark backup: GPQA Diamond = 198 questions, domain experts ~65% "
    "(arXiv:2311.12022); LAB-Bench / LitQA2 (arXiv:2407.10362); CASP17 — "
    "244 groups, Rome 1-5 Dec 2026 (predictioncenter.org). If asked about "
    "retrieval-grounded QA: PubMedQA (arXiv:1909.06146) and BioASQ "
    "(bioasq.org, 14th challenge in 2026)."
), append=True)

# ============================================================ Section B: new slides
blank = None
for lay in prs.slide_masters[0].slide_layouts:
    if lay.name == "Blank":
        blank = lay
        break
if blank is None:
    blank = prs.slide_masters[0].slide_layouts[6]


def add_header(slide, eyebrow, title):
    bar = slide.shapes.add_shape(1, 0, 0, Inches(13.33), Inches(1.12))
    bar.fill.solid(); bar.fill.fore_color.rgb = NAVY; bar.line.fill.background()
    bar.shadow.inherit = False
    strip = slide.shapes.add_shape(1, 0, Inches(1.12), Inches(13.33), Inches(0.06))
    strip.fill.solid(); strip.fill.fore_color.rgb = TEAL
    strip.line.fill.background(); strip.shadow.inherit = False
    eb = slide.shapes.add_textbox(Inches(0.55), Inches(0.12), Inches(12.20), Inches(0.35))
    r = eb.text_frame.paragraphs[0].add_run(); r.text = eyebrow
    r.font.name = "Calibri"; r.font.bold = True
    r.font.size = Pt(13); r.font.color.rgb = LT_TEAL
    tt = slide.shapes.add_textbox(Inches(0.55), Inches(0.42), Inches(12.20), Inches(0.65))
    r = tt.text_frame.paragraphs[0].add_run(); r.text = title
    r.font.name = "Calibri"; r.font.bold = True
    r.font.size = Pt(27); r.font.color.rgb = WHITE


def add_card(slide, x, y, w, h, fill=WHITE, border=BORDER):
    card = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
    card.fill.solid(); card.fill.fore_color.rgb = fill
    card.line.color.rgb = border; card.line.width = Pt(1)
    card.shadow.inherit = False
    return card


def add_text(slide, x, y, w, h, paragraphs):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    first = True
    for runs in paragraphs:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        for text, bold, color, size in runs:
            r = p.add_run(); r.text = text
            r.font.name = "Calibri"; r.font.bold = bold
            r.font.color.rgb = color; r.font.size = Pt(size)
    return tb


# ---- B1. Meta slide: verification in the wild -----------------------------
sm = prs.slides.add_slide(blank)
add_header(sm, "META · VERIFY EVERYTHING, INCLUDING THIS TALK",
           "Verification in the wild: this talk's own sources")

add_card(sm, 0.90, 1.55, 5.60, 3.00)
add_text(sm, 1.15, 1.75, 5.10, 2.60, [
    [("AS CITED IN THE PLANNING DOC", True, RED, 15.0)],
    [("“Zhao et al., November 2026 bioRxiv/PubMed Central audit — "
      "146,932 hallucinated citations.”", False, DARK, 14.0)],
    [("An AI-drafted planning document — exhibiting exactly the failure "
      "modes this talk describes.", False, GRAY, 13.0)],
])

add_card(sm, 6.85, 1.55, 5.60, 3.00)
add_text(sm, 7.10, 1.75, 5.10, 2.60, [
    [("AS VERIFIED AGAINST THE PRIMARY SOURCE", True, TEAL, 15.0)],
    [("▸ ", True, TEAL, 13.5),
     ("Date: submitted 8 May 2026 on arXiv — not November, not "
      "bioRxiv/PMC.", False, DARK, 13.5)],
    [("▸ ", True, TEAL, 13.5),
     ("Corpora: four — arXiv, bioRxiv, SSRN, PubMed Central.",
      False, DARK, 13.5)],
    [("▸ ", True, TEAL, 13.5),
     ("Scope: ~146,932 = conservative 2025 projection (“very likely a "
      "lower bound”); 85.3% = 2,241 traced bioRxiv preprints.",
      False, DARK, 13.5)],
])

add_card(sm, 0.90, 4.85, 11.55, 1.30, fill=LIGHT)
add_text(sm, 1.15, 5.03, 11.10, 1.00, [
    [("Stage line:  ", True, TEAL, 15.0),
     ("The paper was real — the citation was wrong in three ways. "
      "Verification isn't censorship; it's quality control.", False, NAVY, 15.0)],
])
add_text(sm, 0.90, 6.45, 11.55, 0.5, [
    [("Every number in this deck has been through this same pass: "
      "source → date → corpus → scope.", False, GRAY, 13.0)],
])
sm.notes_slide.notes_text_frame.text = (
    "This is the talk's own receipt. If anyone challenges a citation on a "
    "slide, this is the answer: we checked our own against the primary source "
    "(arXiv:2605.07723, fetched directly). Full forensic trail: "
    "research/ncbs-session-research.md section 2. The planning document was "
    "AI-drafted — the corrections are date, corpus and scope; the paper "
    "itself was real."
)

# ---- B2. Sources appendix --------------------------------------------------
ss = prs.slides.add_slide(blank)
add_header(ss, "APPENDIX · SOURCES",
           "Every citation in this deck — one place")

add_card(ss, 0.90, 1.45, 5.60, 5.00)
add_text(ss, 1.15, 1.65, 5.10, 4.60, [
    [("Evidence — hallucinated citations", True, TEAL, 14.0)],
    [("· Zhao et al. — arXiv:2605.07723 (May 2026)", False, DARK, 11.5)],
    [("· Sakai et al. — arXiv:2601.18724", False, DARK, 11.5)],
    [("· Chen et al. — arXiv:2604.18880", False, DARK, 11.5)],
    [("· Russinovich et al. — arXiv:2607.00738", False, DARK, 11.5)],
    [("· REASONS benchmark — arXiv:2405.02228", False, DARK, 11.5)],
    [("· Naser — arXiv:2603.03299", False, DARK, 11.5)],
    [("· PNAS 2026 — DOI 10.1073/pnas.2623869123", False, DARK, 11.5)],
    [("· Rhinology 2026 — 10.4193/rhin26.460", False, DARK, 11.5)],
    [("· Crit Care Explor 2026 — 10.1097/cce.0000000000001474",
      False, DARK, 11.5)],
    [("Failure modes", True, TEAL, 14.0)],
    [("· Sharma et al. (sycophancy) — arXiv:2310.13548",
      False, DARK, 11.5)],
    [("· Zhang et al. (tokenization) — arXiv:2410.19730",
      False, DARK, 11.5)],
    [("· Ma (DNA-LM reverse-complement) — arXiv:2509.18529",
      False, DARK, 11.5)],
    [("· Liu et al. (Lost in the Middle) — arXiv:2307.03172, "
      "DOI 10.1162/tacl_a_00638", False, DARK, 11.5)],
])

add_card(ss, 6.85, 1.45, 5.60, 5.00)
add_text(ss, 7.10, 1.65, 5.10, 4.60, [
    [("Policy & institutions", True, TEAL, 14.0)],
    [("· ICMJE Recommendations — icmje.org (AI use by authors)",
      False, DARK, 11.5)],
    [("· COPE position — DOI 10.24318/cCVRZBms", False, DARK, 11.5)],
    [("· TIFR Honour Code — rio-ncbs.github.io", False, DARK, 11.5)],
    [("· CALIBRE, core facilities, RIO — ncbs.res.in / BLiSC pages",
      False, DARK, 11.5)],
    [("· NCBS Annual Report 2018–19 — 19 research facilities",
      False, DARK, 11.5)],
    [("· CASP17 — predictioncenter.org (Rome, 1–5 Dec 2026)",
      False, DARK, 11.5)],
    [("Demos & tools", True, TEAL, 14.0)],
    [("· Verbatim outputs — demo-verification/*.txt", False, DARK, 11.5)],
    [("· Verified demo guide — demo-verification/VERIFIED-DEMO-GUIDE.md",
      False, DARK, 11.5)],
    [("· research-guard skills — ncbs-skills/", False, DARK, 11.5)],
    [("· Full research trail — research/, deep-research.md",
      False, DARK, 11.5)],
    [("· Deck builders — demo-verification/build_v3.py, build_v4.py",
      False, DARK, 11.5)],
])

add_text(ss, 0.90, 6.65, 11.55, 0.5, [
    [("Every entry above was checked against its primary source (Dec 2026). "
      "Repo: github.com/sreddybr3/ai-in-research", False, GRAY, 12.5)],
])
ss.notes_slide.notes_text_frame.text = (
    "Leave this slide up during Q&A. Every identifier here was verified "
    "against a primary source in December 2026; endpoints and their last "
    "smoke-test dates live in ncbs-skills/research-guard/references/"
    "verified-apis.md."
)

# ---- reorder: meta -> after Protocol (index 14); sources -> before checklist
sldIdLst = prs.slides._sldIdLst
ids = list(sldIdLst)
meta_id, sources_id = ids[-2], ids[-1]
sldIdLst.remove(meta_id)
sldIdLst.remove(sources_id)
sldIdLst.insert(14, meta_id)     # after Protocol (13), before Takeaways (14)
sldIdLst.insert(17, sources_id)  # after Q&A, before speaker-only checklist

prs.save(DST)
print(f"saved {DST} with {len(list(prs.slides))} slides")
