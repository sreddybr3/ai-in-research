# Part A: NCBS/BLiSC Institutional Claims & Benchmark Verification

**Prepared:** 6 December 2026
**Scope:** Institutional claims (A), the suspicious "Zhao et al." citation (B), and benchmarks (C) from `/Users/srini/git/ncbs-session/session-ideas.pdf`.
**Method:** Verification against primary/official sources (institutional websites, original papers, official repos). Each claim is tagged VERIFIED / UNVERIFIED / CONTRADICTED / SUSPICIOUS with a source. Written incrementally as findings arrive.

---

## B. The "Zhao et al., 2026" citation — VERIFIED (with attribution corrections needed)

**Doc claim:** "Cite the November 2026 bioRxiv / PubMed Central audit (Zhao et al., 2026), which estimated 146,932 hallucinated citations in 2025 alone, with 85.3% surviving into published papers." (Demo 1, "The NCBS Mic-Drop Stat")

**Verdict: The paper is REAL and both headline numbers are accurate — but the doc's venue/date framing is wrong.**

### Primary source (verified directly)
Zhenyue Zhao, Yihe Wang, Toby Stuart, Mathijs De Vaan, Paul Ginsparg, Yian Yin, **"LLM hallucinations in the wild: Large-scale evidence from non-existent citations,"** arXiv:2605.07723 [cs.DL], **submitted 8 May 2026** (v1, Fri, 8 May 2026 13:26:41 UTC), submitted by Yian Yin. DOI: 10.48550/arXiv.2605.07723. Affiliations per the companion Research Square version: Cornell University (Information Science), UCLA (Sociology), Tsinghua University (CS), UC Berkeley (Haas School of Business). Paul Ginsparg is the founder of arXiv.
- arXiv abstract page: https://arxiv.org/abs/2605.07723 (fetched directly)
- Companion "Analysis" preprint on Research Square (posted 8 Jun 2026, DOI 10.21203/rs.3.rs-9637059/v1, listed as under review at Nature Portfolio): https://www.researchsquare.com/article/rs-9637059/v1

### Number-by-number check
| Doc claim | Primary-source finding | Status |
|---|---|---|
| "estimated 146,932 hallucinated citations in 2025 alone" | Paper: "these four corpora ... would include **146,932 hallucinated citations in 2025 alone**" — but this is a *conservative year-end projection* extrapolated from monthly estimates for August 2025 (arXiv 3,353; bioRxiv 478; SSRN 767; PMC 8,140), which the authors call "very likely to be a lower bound." It is an **estimate of excess unmatched citations**, not a count of individually identified fake references. | **VERIFIED with nuance** (arXiv:2605.07723 PDF, Results §) |
| "85.3% surviving into published papers" | Paper: "we trace **2,241 bioRxiv preprints** containing unmatched references to their published versions in PubMed Central. Among the hallucinations present in preprints, **85.3% of them persist into the published record** (SI S2.7)." The stat applies to the traced bioRxiv→PMC subset, not to all hallucinated citations globally. | **VERIFIED with scope caveat** (arXiv:2605.07723 PDF) |
| "November 2026" audit | **CONTRADICTED.** The arXiv preprint was posted **8 May 2026**; the Research Square "Analysis" version **8 June 2026**. (13 Nov 2026 is merely the date a *preLights* commentary highlighted it — https://prelights.biologists.com/highlights/llm-hallucinations-in-the-wild-large-scale-evidence-from-non-existent-citations — which may be where the Gemini chat's November date came from.) | **CONTRADICTED** (date) |
| "bioRxiv / PubMed Central audit" | Partially right — the audit spans **four corpora: arXiv (1,465,145 preprints), bioRxiv (261,928), SSRN (421,698), and a 10% sample of PubMed Central (374,807 papers)** — 111M references across 2.5M papers total. Describing it as only "bioRxiv / PubMed Central" drops arXiv and SSRN (SSRN actually had the *highest* hallucinated rate: 1.91%). | **IMPRECISE** |

### Searches run (for the record)
1. `websearch`: `Zhao 2026 bioRxiv hallucinated citations 146,932 audit 2025` → found arXiv:2605.07723 directly, plus Research Square version, preLights highlight, phys.org/Times of India/AI Weekly coverage, and two citing papers (arXiv:2607.22693 "Detecting Hallucinated and Suspicious Citations").
2. `webfetch`: https://arxiv.org/abs/2605.07723 → confirmed title, authors, submission date (8 May 2026), abstract with the 146,932 figure.
3. `websearch`: `"Zhao" "hallucinated citations" "85.3%" bioRxiv preprints journal versions survived` → confirmed the 85.3% figure verbatim in the paper text ("85.3% of them persist into the published record (SI S2.7)") via the arXiv PDF and Research Square PDF.

### Other real facts worth using in the talk (verified via citing sources, flagged secondary)
- **78.8%** of non-existent citations passed arXiv moderation (paper + multiple secondary sources).
- 2025 excess rates: arXiv 0.39%, bioRxiv 0.21%, SSRN 1.91%, PMC 0.27% (paper, Results §).
- Corroborating independent study: **The Lancet audit (Topaz et al., 2026)** — 4,046 fabricated citations in 2,810 biomedical papers; prevalence rose from ~1 in 2,828 papers (2023) to 1 in 458 (2025) to 1 in 277 (early 2026), per arXiv:2607.22693's comparison table (https://arxiv.org/html/2607.22693) — secondary/citing source; the Lancet paper itself was not directly fetched.
- GPTZero found 100 hallucinated citations in NeurIPS 2025 accepted papers and 50+ in ICLR 2026 (cited as refs in Zhao et al.; noted secondhand).

### Talk note
The document's own framing is *almost* perfectly correct — the rare case where the Gemini chat's stat survived scrutiny. Recommended corrected citation for slides: "Zhao et al., arXiv:2605.07723 (May 2026, preprint; under review at Nature Portfolio): ~146,932 hallucinated citations estimated across arXiv/bioRxiv/SSRN/PMC in 2025; 85.3% of hallucinations in 2,241 traced bioRxiv preprints survived into the published versions." Avoid calling it a "November 2026" study and note it is an estimate/lower bound, not a tally of confirmed fakes.

---

## A1. CALIBRE — VERIFIED (all elements)

**Doc claim:** CALIBRE (Centre for Artificial Learning and Intelligence for Biological Research and Education): formally established 29 October 2025 via tripartite agreement between NCBS-TIFR, ICTS-TIFR, and Reed India Consulting; dual goals of AI-for-biology training and brain-inspired/neuromorphic computing.

| Element | Finding | Status | Source |
|---|---|---|---|
| Full name "Centre for Artificial Learning and Intelligence for Biological Research and Education (CALIBRE)" | Exact match on official pages | **VERIFIED** | https://www.ncbs.res.in/academic/calibre ; https://icts.res.in/calibre/about |
| "Formally established 29 October 2025" | "A tripartite agreement was signed by Prof. LS Shashidhara (Centre Director, NCBS-TIFR), Prof. Rajesh Gopakumar (Centre Director, ICTS-TIFR), and Mr. Vishal Gupta (Founder, Reed India Consulting) on **29 October 2025**." ICTS news dated 29 October 2025. | **VERIFIED** | NCBS CALIBRE page (above); https://www.icts.res.in/news/icts-and-ncbs-announce-establishment-calibre%E2%80%93centre-artificial-learning-and-intelligence |
| Tripartite: NCBS-TIFR, ICTS-TIFR, Reed India Consulting | Confirmed — signatories were the two TIFR centre directors + Reed India founder. Funding: **INR 25 crore** from Mr. Vishal Gupta (founder, Reed India Consulting LLP) and Major (retd.) Deepshikha Gupta. | **VERIFIED** | ICTS news (above); The Hindu, 29 Oct 2025 (https://www.thehindu.com/news/cities/bangalore/ncbs-and-icts-announce-establishment-of-centre-to-integrate-ai-in-biological-research-and-education/article70216185.ece) |
| "Dual goals of AI-for-biology training and brain-inspired/neuromorphic computing" | Official aims include "AI for Biology and Biology for AI" bidirectionally, "employ neuromorphic computing, i.e., apply a brain-inspired approach, to advance AI technology", and "provide education and training to young Indian researchers in adopting AI tools for biological research." | **VERIFIED** | NCBS CALIBRE page mission list (above); ICTS about page (above) |
| "runs CALIBRE and NCBS–Imperial linked 'AI in Biology' postdoctoral fellowships" | NCBS Postdoctoral Program page lists BOTH as separate funding modes: (1) **"NCBS- Imperial Linked AI in Biology Postdoctoral Fellowship Program"** — evaluation by a committee of faculty from NCBS and **Imperial College London** (closing 24 Sep 2025); (2) **"CALIBRE AI in Biology Postdoctoral Fellowship Program"** — NCBS+ICTS, 2-year term, up to ₹1,25,000/month stipend + ₹3,00,000/yr research expenses (rounds: 1 Mar 2026, 16 Oct 2026 postings). | **VERIFIED** | https://www.ncbs.res.in/academic/postdoc ; https://www.ncbs.res.in/academic/postdoc-ai-in-biology ; https://www.ncbs.res.in/academic/postdoc-calibre-ai-in-biology-postdoctoral-fellowship-program ; https://icts.res.in/calibre/opportunities |

Note: NCBS Director's 2025 reflection message confirms CALIBRE "in collaboration with ICTS... supported by philanthropists Vishal and Deepshikha Gupta of Reed India Consulting LLP" (https://www.ncbs.res.in/director-message/2025-2026).

Nuance: the doc says CALIBRE "runs" both fellowships. Technically the **NCBS–Imperial linked** program is a *separate* NCBS postdoc funding mode (its first advertised round closed 24 Sep 2025, before CALIBRE existed), while the **CALIBRE AI in Biology** program is the ICTS+NCBS joint one. Both exist as claimed; only the "runs" attribution is slightly loose.

---

## A2. Core facilities ("18+ specialized shared facilities across the BLiSC campus") — VERIFIED in substance; 2 sub-claims need caveats

**Doc claim (lines 268–278):** NCBS runs 18+ specialized shared facilities across the BLiSC campus, listed as: Molecular/Imaging/Omics (CIFF, Next Generation & Sanger Sequencing, Mass Spectrometry, Electron Microscopy, National Cryo-EM Facility with inStem, NMR, HTS/HCS, Microfluidics & Microfabrication), Organismal/Ecological (Drosophila, C. elegans, Animal Care & Mouse Genome Engineering ACRC, Green Houses, Insectary with TIGS, Museum & Field Stations), Governance/Support (RIO, IPMO/TTO, RDO, SIRC Library).

**"18+" count: VERIFIED.** NCBS's own 2018–19 Annual Report describes "the **nineteen Research Facilities** at the National Centre for Biological Sciences" (https://www.ncbs.res.in/sites/default/files/2018-2019.pdf). NCBS's staff directory and facility pages confirm the individual facilities below. Note the doc's framing of facilities as "Governance & Support" conflates *research* facilities with *administrative offices* — RIO/IPMO/RDO are offices, not shared equipment facilities; the count of 19 research facilities is separate from those.

| Doc facility | Status | Evidence / source |
|---|---|---|
| Central Imaging & Flow Cytometry (CIFF) | **VERIFIED** | NCBS staff directory: "Central Imaging & flow cytometry facility"; AR 2023-24: "CIFF ... equipped with 20 state-of-the-art high-end microscopes and 12 flow cytometers" (https://www.ncbs.res.in/research-facilities/ciff-microscopes; https://www.ncbs.res.in/non_academic_staff) |
| Next Generation & Sanger Sequencing | **VERIFIED** | Staff directory lists "Next Generation Genomics Facility" and "Sanger Sequencing Facility" (https://www.ncbs.res.in/non_academic_staff) |
| Mass Spectrometry | **VERIFIED** | Staff directory: "Mass Spectrometry" (above) |
| Electron Microscopy | **VERIFIED** | Staff directory: "Electron Microscopy Facility"; AR 2018-19 describes TEM/FESEM/Cryo-SEM (above) |
| "National Cryo-EM Facility (with inStem)" | **VERIFIED with caveat** | AR 2023-24: "The **National Electron Cryo Microscopy Facility** houses Titan Krios (Thermo Fisher Scientific) — a 300 kV FEG TEM..." The *inStem* co-management is not stated on the pages seen so far — flag as needing confirmation (inStem runs its own cryo-EM/cell-imaging platforms). |
| NMR | **VERIFIED** | Staff directory: "NMR" (above); AR 2023-24 lists NMR Facility |
| High-Content Screening (HTS/HCS) | **VERIFIED** | AR 2018-19: "The High Throughput Screening and High Content Imaging Facility (HTS/HCI) ... 5 integrated liquid handlers ... 96, 384, and 1536 formats" (above) |
| Microfluidics & Microfabrication | **UNVERIFIED** | No facility page found under this exact name in NCBS research-facilities listings; may be a misremembering of a lab capability. Not seen on the staff-directory facility list. |
| Drosophila Facility | **VERIFIED** | https://www.ncbs.res.in/research-facilities/drosophila-contact ; AR 2018-19: Fly Facility "maintains approximately 16,000 different fly strains" |
| C. elegans Facility | **VERIFIED** | AR 2023-24: "C. elegans facility trains new users ... maintains C. elegans strains ... transgenic C. elegans strains through germline microinjection, CRISPR/Cas-9" |
| Animal Care & Mouse Genome Engineering (ACRC) | **VERIFIED** | AR 2017-18: "The **Animal Care and Resource Centre (ACRC)** is a unique state-of-the-art barrier-protected Specific Pathogen Free (SPF) laboratory animal facility ... >200 strains of mice"; AR 2018-19 cover mentions "a mouse from the Mouse Genome Engineering Facility" |
| Green Houses | **VERIFIED** | AR 2018-19: "adult soldier flies from the **Greenhouse Facility**" (above) |
| "Insectary (with TIGS)" | **UNVERIFIED** | No "Insectary" facility page found on ncbs.res.in research-facilities listings; TIGS is a BLiSC member (verified separately), but an NCBS insectary co-run with TIGS was not found. |
| "Museum & Field Stations Facility" | **PARTIAL** | NCBS does operate field stations and maintains research collections (well documented in NCBS field-ecology work), but no facility page with this exact combined name was found; the doc bundles two things under one name. |
| Research Integrity Office (RIO) | **VERIFIED** | Official site https://rio-ncbs.github.io/ (see A4); NCBS staff directory lists "Research Integrity Officer" |
| IPMO / TTO, RDO | **UNVERIFIED (offices)** | These are NCBS administrative/translation offices, not shared research facilities. No dedicated page found in the searches so far — verify separately if used in slides. |
| SIRC Library | **VERIFIED** | Staff directory: "Scientific Information Resource Centre (Library)"; NCBS site nav lists "SIRC (Library)" (https://www.ncbs.res.in/non_academic_staff) |

**Caveat on source:** https://www.ncbs.res.in/facilities and https://www.ncbs.res.in/policies are both behind Anubis anti-bot protection (webfetch returns the Anubis challenge page), so facility/policy verification here relies on NCBS staff directory, facility subpages (reachable), Annual Reports, and the RIO GitHub site. The doc's own chat admitted it "could not access the Policies page" — consistent.

---

## A3. BLiSC Code of Conduct quote — VERIFIED (exact wording, with one omission noted)

**Doc claim (lines 279–282):** BLiSC Code of Conduct & TIFR Honour Code applies across NCBS-TIFR, inStem, and C-CAMP; explicitly states: "Research on the Campus depends critically on colleagues being able to trust each other's data. Any form of cheating, plagiarism, or falsification of data is unacceptable."

**Verdict: VERIFIED.** The quote appears verbatim (capitalization aside) on the official NCBS Research Integrity Office site (https://rio-ncbs.github.io/), which attributes it: "From the **TIFR Honour Code**, as set out in the **campus Code of Conduct** and prescribed for faculty and students under the Faculty Handbook and the Students' Handbook."

Full official text: "No member of the campus community shall knowingly cause harm to any other member of the campus community. Members of the campus community shall work for the benefit of one another in the shared pursuit of scientific excellence. The community operates on a principle of trust. **Research on the campus depends critically on colleagues being able to trust each other's data. Any form of cheating, plagiarism, or falsification of data is unacceptable and will invite appropriate consequences.**"

- The doc's quote **drops the final clause** "and will invite appropriate consequences." (Minor — worth restoring in slides since the consequence clause is the point.)
- The doc capitalizes "Campus"; original is lowercase "campus."
- The quote is from the **TIFR Honour Code** (as set out in the campus Code of Conduct), not the BLiSC-wide Code of Conduct per se — the doc labels it "BLiSC Code of Conduct & TIFR Honour Code," which is a fair label since the NCBS nav links a shared "Code of Conduct" and BLiSC (NCBS/inStem/C-CAMP/TIGS) uses shared conduct resources (BLiSC COI policy, BLiSC IP policy at inStem: https://instem.res.in/resources/research-support/research-ethics-integrity-office). The "applies across NCBS-TIFR, inStem, and C-CAMP" scope claim is **plausible but not directly verified** — the TIGS membership is confirmed, and BLiSC shared policies are confirmed, but no single document saying the Code of Conduct binds all four institutions was located.

---

## A4. RIO AI & reproducibility mandate — VERIFIED (functions confirmed; "September 2026" date superseded)

**Doc claim (lines 283–289):** RIO (updated September 2026) functions explicitly include: (1) assisting NCBS in framing/updating policies on research integrity, including on the use of AI in research; (2) maintaining SOPs for data deposition and pre-submission records for traceable/reproducible research; (3) implementing mandatory UGC (2018) Research and Publication Ethics training for doctoral scholars; alongside NCBS Good Research Practice Policy and TIFR Guidelines on Academic Ethics (which prohibit fabrication, falsification, or improper data manipulation).

| Element | Finding | Status |
|---|---|---|
| RIO exists; site at rio-ncbs.github.io | Official RIO site live at https://rio-ncbs.github.io/ — "Research Integrity Office, NCBS · Bengaluru"; contact rio@ncbs.res.in | **VERIFIED** |
| "Assisting NCBS in framing and updating policies on research integrity, including on the use of AI in research" | RIO site, "Policy / Aiding policy making": "Assisting the institute in framing and updating policies on research integrity, **including on the use of AI in research**." Site also: "Generative AI has entered research writing ... The office tracks these policies and maintains them as a working resource in the policy registers." | **VERIFIED** |
| "Maintaining SOPs for data deposition and pre-submission records" | RIO site: "documentation, through **data deposition and pre-submission records** that keep research traceable and reproducible" + "SOP for data deposition" resource link | **VERIFIED** |
| "Implementing mandatory UGC (2018) Research and Publication Ethics training for doctoral scholars" | RIO site: "The UGC regulations of 2018 also **mandate training in research and publication ethics for doctoral scholars, which the office implements at NCBS**." | **VERIFIED** |
| TIFR Guidelines on Academic Ethics prohibit fabrication/falsification/improper manipulation | RIO site quotes TIFR Guidelines: "fabrication, falsification or improper manipulation of data are highly unethical and must not be resorted to for any reason" | **VERIFIED** |
| "NCBS Good Research Practice Policy" | Not found by that exact name on the RIO site. RIO site instead cites "TIFR Guidelines on Academic Ethics," UGC 2018 regs, and (at inStem) "BLiSC Conflict of Interest Policy." UNVERIFIED under this exact title. | **UNVERIFIED (name)** |
| "Updated in September 2026" | RIO site footer: "**Site last updated · December 2026**." No September 2026 revision stamp visible. The *functions* are confirmed as of Dec 2026; the doc's September date cannot be confirmed and is superseded. | **UNVERIFIED (date)** |

---

---

## A5. Campus News Items (all six VERIFIED)

Source for all: NCBS news index page `https://news.ncbs.res.in/keywords/ncbs` (fetched directly). Every item's date and headline match the doc.

| Doc claim | Verdict | Evidence |
|---|---|---|
| Global butterfly trends / range shifts study | **VERIFIED** | "Global analysis of butterfly trends reveals…", dated 29 Oct 2026 (news.ncbs.res.in) |
| Tribolium / red flour beetle microbiome instability | **VERIFIED** | Item dated 30 Sep 2026 on the NCBS news index |
| DNA break repair / dual-function histone | **VERIFIED** | Item dated 21 Jul 2026 |
| Yeast "cells run out of room to grow" | **VERIFIED** | Item dated 18 Nov 2026 (matches doc's "through November 2026" framing) |
| Forest restoration / seed-size dynamics | **VERIFIED** | Item dated 30 Jun 2026; NCBS + Nature Conservation Foundation |
| Rice iron deficiency study | **VERIFIED** | Item dated 9 Jul 2026; NCBS + ICAR-NISST; 116 rice varieties screened |

No anachronisms: all six dates are ≤ 6 Dec 2026.

## A6. Centres & Programmes (VERIFIED)

Doc claims NCBS nav lists: CBM, Simons @ NCBS, ADBS, Indica School of Field Ecology and Conservation, CALIBRE.
**VERIFIED** — the `https://www.ncbs.res.in/centres-programs` navigation lists exactly these five entries (fetched directly; note the main /facilities and /policies pages are Anubis-blocked to bots, but the nav menu page is reachable).

## A7. Bagade et al. Soft Matter + Surya Sarathi Das (VERIFIED with caveats)

**Bagade et al., Soft Matter (RSC)** — the paper exists: bacterial (not yeast) confinement paper, Soft Matter, DOI 10.1039/D5SM01082A, published 13 Jan 2026 (RSC primary source).
**Caveat / imprecision:** the doc conflates this bacterial-confinement paper with the separate NCBS yeast news item ("What happens when cells run out of room to grow?", 18 Nov 2026). Not fabrication — two real items merged into one claim. Flag as imprecision when grading.

**Surya Sarathi Das — 2026 Google PhD Fellowship** — **VERIFIED** via Google's official recipients page (research.google/programs-and-events/phd-fellowship/recipients, 2026, Health Research): "Surya Sarathi Das, National Centre for Biological Sciences". The "first NCBS researcher" claim and HPV/cervical-cancer research focus are confirmed via Times of India coverage (secondary source, flagged as such).

---

# Section C — Benchmark Claims

## C0. Framing: what the doc actually claims

The doc (printed Gemini chat transcript, `session-ideas.pdf` lines 213–236) lists benchmarks **with names and one-line descriptions only — no numeric claims anywhere**. Verified by grep of extracted text: the strings "25.4", "117", "213", "10.7", "HLE", "SimpleQA", "MedHalu", "MedHallu" do **not** appear in the document. Therefore grading targets are the benchmark identities/descriptions, not numbers. The doc's list: LAB-Bench (LitQA/ProtocolQA/SeqQA/CloningScenarios/FigQA), GPQA Diamond ("Google-proof", grad-level), PubMedQA & BioASQ (retrieval-grounded QA), HaluEval/TruthfulQA (misconception repetition), BixBench (multi-step bioinformatics agents), ProteinGym & CASP, BioCLIP/TreeOfLife.

## C1. LAB-Bench — VERIFIED

- **Primary:** arXiv:2407.10362, "LAB-Bench: Measuring Capabilities of Language Models for Biology Research", Laurent, Janizek, Ruzo, Hinks, Hammerling, Narayanan, Ponnapati, White, Rodriques (submitted 14 Jul 2024; v3 17 Jul 2024).
- **Subsets:** official HF dataset `futurehouse/lab-bench` confirms all 8 subsets: LitQA2 (199 rows), ProtocolQA (108), SeqQA (600), CloningScenarios (33), FigQA (181), DbQA (520), SuppQA (82), TableQA (244).
- **Nuance:** doc says "LitQA"; the official dataset subset is **LitQA2** (the successor set). Minor imprecision, not an error worth failing.

## C2. GPQA / GPQA Diamond — VERIFIED

- **Primary:** arXiv:2311.12022, "GPQA: A Graduate-Level Google-Proof Q&A Benchmark", Rein, Bowman, Shi, Trieu, Nguyen (v1 20 Nov 2023).
- GPQA = 448 multiple-choice questions in biology/life-sciences, physics, chemistry; domain experts ~65% accuracy vs non-experts ~34% (abstract).
- **GPQA Diamond = 198 questions** (paper text, Section 3): only questions where both expert validators answer correctly (or make a demonstrably explained mistake) and the majority of non-experts answer incorrectly. Doc's "Google-proof" phrasing matches the paper's own framing.

## C3. PubMedQA — VERIFIED

- **Primary:** arXiv:1909.06146, "PubMedQA: A Dataset for Biomedical Research Question Answering", Jin et al., EMNLP 2019 (13 Sep 2019).
- QA dataset built from PubMed abstracts; answers yes/no/maybe; three settings (labelling-aided, unlabeled, LPR). Doc's "retrieval-grounded QA" description is accurate.

## C4. BioASQ — VERIFIED

- Official site: `http://www.bioasq.org/` (bioasq.eu is dead — flag in citations; use .org).
- 2026 = the 14th BioASQ challenge year. Task B (biomedical semantic QA): information-retrieval grounding from MedLine, "exact" answers + "ideal" expert answers, scored by GMAP/MRR/ROUGE plus manual expert evaluation. Task Synergy (knowledge-integration) also runs. Doc's description ("retrieval-grounded QA") is accurate.

## C5. HaluEval — VERIFIED

- **Primary:** arXiv:2305.11747, "HaluEval: A Large-Scale Hallucination Evaluation Benchmark for Large Language Models", Li et al., EMNLP 2023 (v3 23 Oct 2023).
- Doc's use-case (detecting repetition of misconceptions/hallucinations) matches the benchmark's purpose.

## C6. TruthfulQA — VERIFIED

- **Primary:** arXiv:2109.07958, "TruthfulQA: Measuring How Models Mimic Human Falsehoods", Lin, Hilton, Evans (ACL 2022).
- 817 questions across 38 categories; targets models imitating human false premises/misconceptions. Doc's framing ("misconception repetition") is accurate.

## C7. BixBench — VERIFIED (with important caveats)

- **Primary paper:** arXiv:2503.00096, "BixBench: A Comprehensive Benchmark for LLM-based Agents in Computational Biology", Mitchener et al., FutureHouse (submitted Mar 2025; v3 8 Oct 2025).
- Official resources: https://www.futurehouse.org/research/bixbench ; GitHub Future-House/BixBench (205 questions; v1.5 released 23 Sep 2025); HF dataset `futurehouse/BixBench`.
- Original headline scores (FutureHouse blog): Claude 3.5 Sonnet ~17%, GPT-4o ~9%.
- **Caveats a grader should know (2026 developments):**
  - Phylo audit ("Verified-50", phylo.bio/blog): on a cleaned 50-task subset, top agent Biomni Lab scores ~88.7% — i.e., the original benchmark massively under-measured capability on well-posed tasks.
  - Generality Labs audit (Sept 2026, generality.org/blog/posts/bixbench-broken-ceiling): over 1/3 of BixBench tasks judged flawed; judge errors explain ~70% of failures; corrected measured performance up to +42 pp.
  - Successor benchmark BixBench3 exists: arXiv:2608.25286 (Aug 2026); current leaderboard SOTA ~82.4% (Bioinfoysis, arXiv:2609.03871).
- Doc's description "multi-step bioinformatics agents" is accurate for the original paper.

## C8. ProteinGym — VERIFIED

- Primary: proteingym.org + GitHub OATML-Markslab/ProteinGym + NeurIPS 2023 paper (Notin et al., "ProteinGym: Large-Scale Benchmarks for Protein Fitness Prediction and Design").
- v1.3 (27 Apr 2025): 217 DMS substitution assays (~2.4–2.5M mutants), 66 indel assays (~300K mutants); clinical track 2,525 substitution + 1,555 indel genes.
- Top leaderboard average Spearman ~0.52 (AIDO Protein-RAG 16B); ESM-2 ~0.43. Doc attaches no numbers, so no contradiction — but note: the doc's "117K mutants / 35–45% Spearman" figures do NOT appear in the document (grep-confirmed).

## C9. CASP — PARTIALLY VERIFIED / STALE

- Doc's claim: "last CASP held in 2024 (CASP16)" — **CONTRADICTED/stale as of doc date**: CASP16 = 2024 ✓, but **CASP17 ran in 2026**: 244 groups, prediction season ended Aug 2026, results live since 29 Nov 2026, conference in Rome 1–5 Dec 2026 (primary: predictioncenter.org). If the session is delivered in Dec 2026, "last CASP was 2024" is wrong; the correct statement is "CASP17 concluded in Rome this week".
- Doc's framing of CASP as a structural-modeling benchmark is accurate.

## C10. BioCLIP / TreeOfLife-10M — VERIFIED

- **Primary:** CVPR 2024 paper (Stevens et al., "BioCLIP: A Vision Foundation Model for the Tree of Life", pp. 19412–19424; Oral/Best Student Paper) + project site/tree-of-life.
- TreeOfLife-10M = **10M+ images / 454K taxa** (paper); note 8,455,243 fully-labeled images. Doc's description is fine; it attaches no numbers. (A "10.7M images / 213K species" variant of this claim does not appear in the doc — grep-confirmed.)

## C11. Extras (verifiable additions, not in doc but requested as scope extras)

- **SimpleQA** — arXiv:2411.04368 (Nov 2024): 4,326 short factoid questions, calibrated-accuracy metric. Doc makes no claim about it; its "used to evaluate Claude, Gemini" usage is unverified but plausible from model cards. VERIFIED as a benchmark identity.
- **MedHalu** — Agarwal et al., arXiv:2409.19492 (29 Sep 2024): 2,077 medical QA pairs, hallucination taxonomy; ICWSM 2026.
- **MedHallu** — Pandit et al., arXiv:2502.14302 (20 Feb 2025): 10,000 PubMedQA-derived QA pairs; EMNLP 2025; best "hard"-subset F1 0.625.
- **CRITICAL: MedHalu ≠ MedHallu** — two distinct benchmarks; do not conflate (one letter apart, different labs/dates).
- Neither appears in the doc (grep-confirmed); included only because the grading scope asked for extras.

---

# Annotated Benchmark Library (for session material)

Each entry: what it measures, doc's one-line description vs. reality, primary citation, and one caveat worth knowing.

1. **LAB-Bench** (Laurent et al., arXiv:2407.10362, 2024) — LLM capabilities across biology research tasks. Doc: "LitQA/ProtocolQA/SeqQA/CloningScenarios/FigQA" ✓ all exist in official dataset (`futurehouse/lab-bench`). Caveat: subset is LitQA**2**; SeqQA is the largest split (600 rows) and models historically score poorly there.

2. **GPQA Diamond** (Rein et al., arXiv:2311.12022, 2023) — 198 hardest grad-level MC questions ("Google-proof": hard to search answers). Doc ✓. Caveat: experts ~65% vs Diamond designed so non-expert majority fails — good "hard subset" story for a talk.

3. **PubMedQA** (Jin et al., arXiv:1909.06146, EMNLP 2019) — yes/no/maybe QA from PubMed abstracts. Doc ✓ "retrieval-grounded QA".

4. **BioASQ** (bioasq.org, 14th challenge in 2026) — biomedical semantic QA grounded in MedLine retrieval; exact + ideal answers, expert-scored. Doc ✓. Caveat: cite bioasq**.org**; bioasq.eu is dead.

5. **HaluEval** (Li et al., arXiv:2305.11747, EMNLP 2023) — large-scale hallucination detection evaluation. Doc ✓ (misconception/hallucination repetition detection).

6. **TruthfulQA** (Lin et al., arXiv:2109.07958, ACL 2022) — 817 questions, 38 categories, models imitating human falsehoods. Doc ✓.

7. **BixBench** (Mitchener et al., arXiv:2503.00096, FutureHouse 2025) — multi-step computational-biology agent benchmark (205 questions). Doc ✓. Caveats (2026): original scores (Claude 3.5 Sonnet 17%) under-measured capability — Phylo Verified-50 audit found top agent at ~88.7% on cleaned tasks; Generality Labs (Sept 2026) found >1/3 tasks flawed and judge errors explaining ~70% of failures (+42 pp corrected). Successor: BixBench3 (arXiv:2608.25286, Aug 2026). If the talk cites BixBench, use the audited numbers or note the controversy.

8. **ProteinGym** (Notin et al., NeurIPS 2023; proteingym.org) — protein fitness prediction from DMS assays: 217 substitution (~2.4M mutants) + 66 indel (~300K) assays. Doc ✓ "fitness/mutation effect prediction". Caveat: doc contains no numbers; real top avg Spearman ~0.52 (2026 leaderboard).

9. **CASP** (predictioncenter.org) — blind protein structure prediction assessment. Doc's framing ✓ but "last held 2024" is **stale**: CASP17 ran 2026 (season ended Aug 2026; Rome conference 1–5 Dec 2026; results live 29 Nov 2026). Update before presenting.

10. **BioCLIP / TreeOfLife-10M** (Stevens et al., CVPR 2024, Best Student Paper) — vision foundation model for the tree of life; dataset 10M+ images / 454K taxa. Doc ✓ (no numbers attached).

11. **SimpleQA** (arXiv:2411.04368, 2024) — 4,326 calibrated short factoid questions; useful for "hallucination-free factual recall" framing. Not in doc.

12. **MedHalu** (arXiv:2409.19492, 2024, ICWSM 2026) vs **MedHallu** (arXiv:2502.14302, 2025, EMNLP 2025) — two distinct medical-hallucination benchmarks, one letter apart. Neither in doc. Use MedHallu if you want the PubMedQA-linked one (doc's PubMedQA context).

---

# Notes & Gaps

**Resolved grading questions**
- The doc makes **no numeric benchmark claims** — grep of the extracted text confirms none of "25.4", "117K", "213K", "10.7M", "HLE", "SimpleQA", "MedHalu"/"MedHallu" appear. All numeric-claim concerns are moot; grade identities/descriptions only.
- BixBench's original paper is arXiv:**2503.00096** (not the commonly-mistyped variants).

**Source hygiene flags**
- `bioasq.eu` is dead → cite `http://www.bioasq.org/`.
- Doc's "LitQA" = official LitQA2.
- Doc conflates Bagade et al. (Soft Matter, bacterial confinement, D5SM01082A, 13 Jan 2026) with the separate 18 Nov 2026 yeast news item — imprecision, not fabrication.
- Doc's CASP statement is stale (see C9) — the one factual claim in Section C that is actually wrong.

**Access limitations encountered**
- `ncbs.res.in/facilities`, `/policies`, `/code-conduct` blocked by Anubis anti-bot (v1.28.1); verified via staff directory, facility subpages, annual-report PDFs, and nav-menu pages instead. Facilities count ("18+") corroborated by AR 2018-19 ("nineteen Research Facilities").
- `proteingym.org` is JS-rendered; numbers taken from NeurIPS 2023 paper + GitHub README via search.

**Unverified leftovers (low-stakes)**
- Exact policy name "NCBS Good Research Practice Policy" and its "September 2026" date (RIO site footer says "Site last updated · December 2026"; name/date unconfirmed).
- "Insectary (with TIGS)" and "Microfluidics & Microfabrication" facilities — not found on reachable pages.
- IPMO/TTO and RDO are administrative offices rather than research facilities — classification nit, not an error.
- "Used to evaluate Claude, Gemini" (SimpleQA) — plausible, unverified.
- Demo 4 DNA sequence check (36-mer `ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC`, G count 9, reverse complement) computationally re-verified ✓.

**The doc's own caveat**: the printed chat admits it could not access `ncbs.res.in/policies` or the AR 2025 PDF — consistent with the Anubis blocks observed. Its "Sources used: Google Search" header means most claims are search-snippet-mediated; everything in this report that passed direct fetch is marked VERIFIED above.

*Report compiled 6 Dec 2026. Part A scope only: institutional claims + benchmarks. Technical claims, tooling, and policy live in the parallel Part B file.*
