#!/usr/bin/env python
"""Build NCBS-AI-Limits-Session-v3.pptx from v2-fixed.pptx.

v3 changes (all research-backed, see deep-research.md):
  1. NEW slide 9  — "Hallucinations in the wild": Zhao et al. arXiv:2605.07723,
     cited precisely (4 corpora, ~146,932 lower-bound estimate, 85.3% of 2,241
     traced bioRxiv preprints).
  2. NEW slide 10 — "Already in the proceedings": Sakai et al. arXiv:2601.18724
     (~300 ACL/NAACL/EMNLP papers), Chen et al. arXiv:2604.18880 (hallucination
     neurons), Russinovich et al. arXiv:2607.00738 (Phantom References).
  3. Slide 8  — REASONS nuance appended (arXiv:2405.02228: RAG cuts
     hallucination 87.6%->65.4% but abstention collapses 5.0%->0%).
  4. Slide 10 (Pivot) — BixBench contested-score honesty bullet added.
  5. Slide 11 — full TIFR Honour Code quote restored ("...and will invite
     appropriate consequences").
  6. Slide 12 — Gate 1 & Gate 2 rows updated with REASONS caveat and
     live-verified API note.
  7. Slide 15 — checklist: Zhao stat now VERIFIED with exact scope; CASP17
     correction added (Rome, 1-5 Dec 2026; "last CASP 2024" stale).
  8. Review must-fixes (see dsv41flash-review.md section 4):
     - Slide 6: reverse-complement output restored to the full 36 chars, and the
       single print() split into print(g_count) / print(rc) so the displayed
       output is exactly what the displayed script produces.
     - Slide 12: BixBench audit figures reattributed (Generality Labs / Phylo,
       non-peer-reviewed); original arXiv:2503.00096 and successor
       arXiv:2608.25286 labelled separately.
     - Slide 13: TIFR Honour Code quote restored to exact wording; speaker notes
       drop the unverified "Sept-2026" date.
     - Slide 14: Gate 2 names RCSB APIs, lists RCSB PDB as verified, and flags
       Europe PMC as intermittent with an OpenAlex fallback.

Usage (paths resolve relative to this file, so it runs from any directory):

    pip install python-pptx
    python build_v3.py

Writes NCBS-AI-Limits-Session-v3.pptx next to this script.
"""
import copy
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

HERE = Path(__file__).resolve().parent
SRC = str(HERE / "NCBS-AI-Limits-Session-v2-fixed.pptx")
DST = str(HERE / "NCBS-AI-Limits-Session-v3.pptx")

NAVY = RGBColor(0x12, 0x26, 0x3A)
TEAL = RGBColor(0x14, 0x7D, 0x77)
LT_TEAL = RGBColor(0x8F, 0xC9, 0xC5)
GRAY = RGBColor(0x5A, 0x64, 0x6E)
RED = RGBColor(0xC0, 0x39, 0x2B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BORDER = RGBColor(0xD5, 0xDD, 0xE2)
DARK = RGBColor(0x22, 0x2A, 0x32)

prs = Presentation(SRC)


def find_shape(slide, contains):
    for sh in slide.shapes:
        if sh.has_text_frame and contains in sh.text_frame.text:
            return sh
    raise KeyError(f"shape containing {contains!r} not found")


def rewrite(shape, paragraphs):
    """paragraphs: list of lists of (text, bold, color, size_pt) run tuples."""
    tf = shape.text_frame
    # keep first paragraph, drop the rest
    for p in list(tf.paragraphs[1:]):
        p._p.getparent().remove(p._p)
    p0 = tf.paragraphs[0]
    for r in list(p0.runs):
        r._r.getparent().remove(r._r)

    def fill_para(para, runs):
        for text, bold, color, size in runs:
            run = para.add_run()
            run.text = text
            run.font.name = "Calibri"
            run.font.bold = bold
            run.font.color.rgb = color
            run.font.size = Pt(size)

    fill_para(p0, paragraphs[0])
    for runs in paragraphs[1:]:
        fill_para(tf.add_paragraph(), runs)


# ---------------------------------------------------------------- slide edits
s = prs.slides

# --- Slide 8 (index 7): REASONS nuance in "IF IT REFUSES" box ---------------
sh = find_shape(s[7], "Great — that's RLHF working")
tf = sh.text_frame
p = tf.add_paragraph()
for text, bold, color, size in [
    ("Grounding helps, but is not a fix:  ", True, NAVY, 13.5),
    ("REASONS benchmark (arXiv:2405.02228) — advanced RAG cuts citation "
     "hallucination 87.6% → 65.4%, yet abstention collapses 5.0% → 0%. "
     "Retrieval helps; verification still has to happen.", False, GRAY, 13.5),
]:
    r = p.add_run(); r.text = text
    r.font.name = "Calibri"; r.font.bold = bold
    r.font.color.rgb = color; r.font.size = Pt(size)

# --- Slide 10 Pivot (index 9): BixBench honesty bullet ----------------------
sh = find_shape(s[9], "The silo problem")
p = sh.text_frame.add_paragraph()
r = p.add_run(); r.text = "▸ "
r.font.name = "Calibri"; r.font.bold = True; r.font.color.rgb = TEAL; r.font.size = Pt(16.5)
r = p.add_run()
r.text = ("Benchmark honesty, modeled:  BixBench's ~17% headline is contested — 2026 "
          "audits (Generality Labs; Phylo, non-peer-reviewed) found >⅓ tasks flawed and "
          "judge errors explaining ~70% of failures. Original: arXiv:2503.00096 · "
          "successor: arXiv:2608.25286. Cite scores with audit status.")
r.font.name = "Calibri"; r.font.bold = False; r.font.color.rgb = DARK; r.font.size = Pt(15.5)
sh.height = Inches(3.05)

# --- Slide 11 Governance (index 10): full TIFR Honour Code quote ------------
sh = find_shape(s[10], "TIFR Honour Code")
rewrite(sh, [[
    ("TIFR Honour Code:  ", True, NAVY, 15.0),
    ("“Research on the campus depends critically on colleagues being able to "
     "trust each other's data. Any form of cheating, plagiarism, or falsification "
     "of data is unacceptable and will invite appropriate consequences.”  ",
     False, NAVY, 15.0),
    ("An unverifiable AI-generated citation is an integrity liability — not a "
     "formatting error.", True, TEAL, 15.0),
]])

# --- Slide 12 four-gate table (index 11): REASONS + API verification --------
table = None
for shp in s[11].shapes:
    if shp.has_table:
        table = shp.table
        break
assert table is not None

def set_cell(row, col, text, size=13.0, bold=False, color=DARK):
    cell = table.cell(row, col)
    tf = cell.text_frame
    for para in list(tf.paragraphs[1:]):
        para._p.getparent().remove(para._p)
    p0 = tf.paragraphs[0]
    for r in list(p0.runs):
        r._r.getparent().remove(r._r)
    r = p0.add_run(); r.text = text
    r.font.name = "Calibri"; r.font.size = Pt(size)
    r.font.bold = bold; r.font.color.rgb = color

set_cell(1, 2, "Abstention varies by model — grounding makes provenance structural. "
               "But RAG cuts hallucination without restoring abstention (REASONS, arXiv:2405.02228)")
set_cell(2, 1, "Pipe every DOI / accession / PDB / sequence through Crossref, Entrez, "
               "UniProt & RCSB APIs")
set_cell(2, 2, "Identifier drift is invisible until checked — Crossref, OpenAlex, arXiv, "
               "UniProt, RCSB PDB & E-utilities verified Dec 2026; Europe PMC flaky → "
               "OpenAlex")

# --- Slide 15 checklist (index 14): verified Zhao stat + CASP17 -------------
sh = find_shape(s[14], "Plain Python only")
rewrite(sh, [
    [("▸ ", True, TEAL, 14.0),
     ("Plain Python only — no Biopython/pandas needed on stage (Demo A script is "
      "dependency-free).", False, DARK, 14.0)],
    [("▸ ", True, TEAL, 14.0),
     ("Invite the room into the biology after Demo B: “Who here has seen an LLM "
      "invent a plausible pathway or misread a protocol in your subfield?”",
      False, DARK, 14.0)],
    [("▸ ", True, TEAL, 14.0),
     ("Citation stat now VERIFIED (Dec 6, 2026): Zhao et al., arXiv:2605.07723 "
      "(May 2026; under review, Nature Portfolio). Cite with scope: ~146,932 = "
      "conservative 2025 estimate across arXiv/bioRxiv/SSRN/PMC (a lower bound); "
      "85.3% = 2,241 traced bioRxiv preprints whose hallucinations survived into "
      "publication. NOT a “November 2026 bioRxiv/PMC audit”.", False, DARK, 14.0)],
    [("▸ ", True, TEAL, 14.0),
     ("If you mention structure prediction: CASP17 ran in 2026 — 244 groups, "
      "results live 29 Nov, conference in Rome 1–5 Dec "
      "(predictioncenter.org). “Last CASP was 2024” is stale.", False, DARK, 14.0)],
])

# --- Slide 6 (index 5): Demo A fix — exact 36-char RC + code/output match ----
# caption: the script now has six statements (two print calls)
sh = find_shape(s[5], "5-line Python script")
for para in sh.text_frame.paragraphs:
    for r in para.runs:
        if "5-line" in r.text:
            r.text = r.text.replace("5-line", "6-line")

# code box: split the single print into two so the displayed output is reproducible
tb = find_shape(s[5], 'dna = "ATGCGTAACG')
code_tf = tb.text_frame
last = code_tf.paragraphs[-1]
assert "print(g_count, rc)" in last.text, last.text
last.runs[0].text = "print(g_count)"
new_p = code_tf.add_paragraph()
nr = new_p.add_run(); nr.text = "print(rc)"
nr.font.name = "Menlo"; nr.font.size = Pt(16); nr.font.bold = False
nr.font.color.rgb = DARK

# output box: RC must concatenate to the verified 36-char string
ob = find_shape(s[5], "GCTAGCATCGATCGATTAG")
rc_run = ob.text_frame.paragraphs[1].runs[0]
assert rc_run.text.count("\n") == 1 and len(rc_run.text.replace("\n", "")) == 32, rc_run.text
rc_run.text = "GCTAGCATCGATCGATTAG\nCTAGCTACGTTACGCAT"
assert len(rc_run.text.replace("\n", "")) == 36

# --- Slide 13 notes (index 10): drop the unverified Sept-2026 date -----------
s[10].notes_slide.notes_text_frame.text = (
    "Point to RIO's mandate (site last updated Dec 2026): framing/updating "
    "policies on AI use in research, traceability SOPs, UGC ethics training. "
    "This slide makes the talk institutionally actionable."
)

# ------------------------------------------------------------- new slides
blank = None
for lay in prs.slide_masters[0].slide_layouts:
    if lay.name == "Blank":
        blank = lay
        break
if blank is None:
    blank = prs.slide_masters[0].slide_layouts[6]


def add_header(slide, eyebrow, title):
    bar = slide.shapes.add_shape(1, 0, 0, Inches(13.33), Inches(1.12))  # rectangle
    bar.fill.solid(); bar.fill.fore_color.rgb = NAVY; bar.line.fill.background()
    bar.shadow.inherit = False
    strip = slide.shapes.add_shape(1, 0, Inches(1.12), Inches(13.33), Inches(0.06))
    strip.fill.solid(); strip.fill.fore_color.rgb = TEAL; strip.line.fill.background()
    strip.shadow.inherit = False
    eb = slide.shapes.add_textbox(Inches(0.55), Inches(0.12), Inches(12.20), Inches(0.35))
    p = eb.text_frame.paragraphs[0]
    r = p.add_run(); r.text = eyebrow
    r.font.name = "Calibri"; r.font.bold = True; r.font.size = Pt(13); r.font.color.rgb = LT_TEAL
    tt = slide.shapes.add_textbox(Inches(0.55), Inches(0.42), Inches(12.20), Inches(0.65))
    p = tt.text_frame.paragraphs[0]
    r = p.add_run(); r.text = title
    r.font.name = "Calibri"; r.font.bold = True; r.font.size = Pt(27); r.font.color.rgb = WHITE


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


# ---- New slide A: Zhao et al. evidence --------------------------------------
sa = prs.slides.add_slide(blank)
add_header(sa, "EVIDENCE  ·  PRIMARY SOURCES, VERIFIED DEC 6 2026",
           "Hallucinations in the wild — cited precisely")

add_card(sa, 0.90, 1.50, 11.55, 1.15)
add_text(sa, 1.15, 1.66, 11.10, 0.90, [
    [("Zhao, Wang, Stuart, De Vaan, ", True, NAVY, 15.0),
     ("Ginsparg (founder of arXiv)", False, NAVY, 15.0),
     (" & Yin — “LLM hallucinations in the wild: Large-scale evidence from "
      "non-existent citations.”  ", True, NAVY, 15.0),
     ("arXiv:2605.07723 · May 2026 · under review at Nature Portfolio",
      False, GRAY, 14.0)],
])

stats = [
    ("2.5M papers · 111M references",
     "Four corpora — arXiv, bioRxiv, SSRN, PubMed Central. "
     "SSRN had the highest excess hallucination rate (1.91%)."),
    ("~146,932 hallucinated citations (2025)",
     "A conservative year-end projection across the four corpora — "
     "the authors call it “very likely a lower bound,” not a tally of confirmed fakes."),
    ("85.3% persist into publication",
     "Of hallucinations found in 2,241 traced bioRxiv preprints, 85.3% "
     "survived into the published record (scope: that traced subset)."),
]
for i, (head, body) in enumerate(stats):
    x = 0.90 + i * 3.95
    add_card(sa, x, 2.95, 3.65, 2.55)
    add_text(sa, x + 0.22, 3.15, 3.21, 2.20, [
        [(head, True, TEAL, 16.0)],
        [(body, False, DARK, 13.5)],
    ])

add_card(sa, 0.90, 5.85, 11.55, 1.15, fill=RGBColor(0xEF, 0xF5, 0xF4))
add_text(sa, 1.15, 6.02, 11.10, 0.85, [
    [("Stage line:  ", True, TEAL, 15.0),
     ("“Notice how precisely we just cited this — exact scope, exact numbers, "
      "exact source. That's the verification behavior this whole talk asks of "
      "your AI-assisted work. The original chat-transcript version of this stat "
      "got the date, the corpora and the scope wrong.”", False, NAVY, 15.0)],
])

# ---- New slide B: proceedings + mechanism ------------------------------------
sb = prs.slides.add_slide(blank)
add_header(sb, "EVIDENCE  ·  IT IS NOT HYPOTHETICAL",
           "≈300 papers in our field's proceedings already contain them")

add_card(sb, 0.90, 1.55, 5.60, 3.55)
add_text(sb, 1.15, 1.75, 5.10, 3.20, [
    [("HalluCitation Matters", True, TEAL, 16.0)],
    [("Sakai, Kamigaito & Watanabe — arXiv:2601.18724", False, GRAY, 13.0)],
    [("▸ ", True, TEAL, 14.5),
     ("Analyzed every paper at ACL, NAACL & EMNLP 2024–25 (main, Findings, "
      "workshops).", False, DARK, 14.5)],
    [("▸ ", True, TEAL, 14.5),
     ("Nearly 300 published papers contain at least one hallucinated citation.",
      False, DARK, 14.5)],
    [("▸ ", True, TEAL, 14.5),
     ("Half were identified only at EMNLP 2025 — the authors call it "
      "“rapidly increasing.”", False, DARK, 14.5)],
])

add_card(sb, 6.85, 1.55, 5.60, 3.55)
add_text(sb, 7.10, 1.75, 5.10, 3.20, [
    [("Where they come from", True, TEAL, 16.0)],
    [("Chen et al. — arXiv:2604.18880  ·  Russinovich et al. — arXiv:2607.00738",
      False, GRAY, 13.0)],
    [("▸ ", True, TEAL, 14.5),
     ("9 models, 108,000 generated references: author names fail far more often "
      "than any other citation field.", False, DARK, 14.5)],
    [("▸ ", True, TEAL, 14.5),
     ("Field-level “hallucination neurons” found in Qwen2.5-32B — amplify them "
      "and fabrication rises.", False, DARK, 14.5)],
    [("▸ ", True, TEAL, 14.5),
     ("“Phantom References”: hallucinated citations that survive peer review at "
      "top-tier conferences.", False, DARK, 14.5)],
])

add_card(sb, 0.90, 5.45, 11.55, 1.30, fill=RGBColor(0xEF, 0xF5, 0xF4))
add_text(sb, 1.15, 5.63, 11.10, 1.00, [
    [("Stage line:  ", True, TEAL, 15.0),
     ("“This is not a toy problem. It is in the proceedings our own community "
      "publishes — which is why Gate 2, database cross-checks on every "
      "identifier, is non-negotiable.”", False, NAVY, 15.0)],
])

# ---- reorder: move the two new slides (currently last) to positions 8 & 9 ----
sldIdLst = prs.slides._sldIdLst
ids = list(sldIdLst)
new_a, new_b = ids[-2], ids[-1]
sldIdLst.remove(new_a); sldIdLst.remove(new_b)
sldIdLst.insert(8, new_a)
sldIdLst.insert(9, new_b)

prs.save(DST)
print(f"saved {DST} with {len(prs.slides.slides if hasattr(prs.slides,'slides') else list(prs.slides))} slides")