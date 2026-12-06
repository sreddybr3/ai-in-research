# NCBS Session Research — Verifying the Planning Doc Against Primary Sources

**Research date:** 6 December 2026
**Subject:** `/Users/srini/git/ncbs-session/session-ideas.pdf` (Gemini chat transcript planning a 45-min session at NCBS, Bengaluru, on LLM limitations in bioscience and output verification)
**Method:** Every factual claim in the planning doc was traced to a primary/official source (institutional sites, original papers via arXiv/publisher pages, official benchmark repos and datasets, official API docs). Verification done by direct fetch; where websearch failed, direct URLs, sitemaps, and APIs were used. Secondary sources are flagged inline.
**Detailed appendices:** `part-a-ncbs-benchmarks.md` (institutional + benchmark forensics, 283 lines) and `part-b-technical.md` (failure-mode science, tooling, policy, 200 lines) live in this directory with full per-claim evidence.

---

## 1. Executive Summary

**Overall verdict: the planning doc held up remarkably well** — the rare case where an AI-drafted planning document survives scrutiny, which is itself a nice on-stage finding. Nearly all institutional facts (CALIBRE, facilities, governance, news items), all benchmark identities, and all technical/mechanistic claims were **VERIFIED against primary sources**. The issues found are corrections and caveats, not fabrications.

### Top 5 things to fix before the talk

1. **Correct the "Zhao et al." citation (Demo 1 mic-drop stat).** The paper is REAL — but cite it as **Zhao et al., "LLM hallucinations in the wild," arXiv:2605.07723 (8 May 2026; under review at Nature Portfolio)** — not "November 2026 bioRxiv/PubMed Central audit." The audit spans **four corpora** (arXiv, bioRxiv, SSRN, PMC — SSRN actually had the *highest* hallucination rate, 1.91%); **146,932** is a conservative 2025 projection/lower bound of excess unmatched citations, not a count of confirmed fakes; **85.3%** applies to 2,241 *traced bioRxiv→published* preprints, not to all hallucinated citations globally. The "November" date likely traces to a 13 Nov 2026 preLights highlight. Full details in §2.
2. **Fix the CASP claim — the one factually stale statement in the doc.** The doc says "last CASP held in 2024 (CASP16)." **CASP17 ran in 2026**: 244 groups, season ended Aug 2026, results live 29 Nov 2026, conference in Rome 1–5 Dec 2026 (predictioncenter.org). Correct slide line: "CASP17 concluded in Rome this week."
3. **Un-conflate Bagade et al. (Soft Matter).** The RSC paper (DOI 10.1039/D5SM01082A, 13 Jan 2026) is a **bacterial** confinement paper; the doc merges it with the separate NCBS yeast news item ("What happens when cells run out of room to grow?", 18 Nov 2026). Two real items merged into one claim — imprecision, not fabrication.
4. **Fix the "Lost in the Middle" citation.** Journal DOI is **10.1162/tacl_a_00638** (TACL vol. 12, pp. 157–173), *not* _00637. Safest slide citation: "Liu et al., TACL 2024 (arXiv:2307.03172)."
5. **Treat BixBench scores as contested if you cite them.** Original paper (arXiv:2503.00096, FutureHouse) reported ~17% (Claude 3.5 Sonnet) / ~9% (GPT-4o), but 2026 audits found >1/3 of tasks flawed and judge errors explaining ~70% of failures (Phylo "Verified-50": top agent ~88.7% on cleaned tasks; Generality Labs: +42 pp corrected). Successor BixBench3 exists (arXiv:2608.25286). Also: cite **bioasq.org** (bioasq.eu is dead) and note LAB-Bench's subset is officially **LitQA2**.

### Lower-stakes caveats
- Unverified leftovers: the exact policy name "NCBS Good Research Practice Policy" and its "September 2026" date; "Insectary (with TIGS)" and "Microfluidics & Microfabrication" as named NCBS facilities; IPMO/TTO and RDO are *administrative offices*, not shared research facilities (classification nit).
- **Nature/Science/PNAS journal AI policies could not be verified in-session** (access-blocked). ICMJE and COPE *are* verified with exact quotes — use those for the policy slide; verify any journal-specific wording manually before quoting.
- The TIFR Honour Code quote in the doc drops the final clause "and will invite appropriate consequences" — restore it (the consequence clause is the point).

---

## 2. The "Zhao et al., 2026" Finding (highest-priority check)

**Doc claim (Demo 1):** "Cite the November 2026 bioRxiv / PubMed Central audit (Zhao et al., 2026), which estimated 146,932 hallucinated citations in 2025 alone, with 85.3% surviving into published papers."

**Verdict: the paper is REAL and both headline numbers are accurate — but the venue/date framing is wrong.** Ironic context: the talk is *about* hallucinated citations, and the planning doc's own citation needed exactly the verification the talk teaches. It survived — with corrections.

### Primary source (verified by direct fetch)
Zhenyue Zhao, Yihe Wang, Toby Stuart, Mathijs De Vaan, **Paul Ginsparg** (founder of arXiv), Yian Yin, **"LLM hallucinations in the wild: Large-scale evidence from non-existent citations,"** arXiv:2605.07723 [cs.DL], submitted **8 May 2026**. DOI: 10.48550/arXiv.2605.07723. https://arxiv.org/abs/2605.07723
Companion "Analysis" preprint on Research Square (8 Jun 2026, DOI 10.21203/rs.3.rs-9637059/v1, under review at Nature Portfolio): https://www.researchsquare.com/article/rs-9637059/v1

### Number-by-number
| Doc claim | Primary-source finding | Status |
|---|---|---|
| "146,932 hallucinated citations in 2025 alone" | Paper: the four corpora "would include 146,932 hallucinated citations in 2025 alone" — a conservative year-end *projection* extrapolated from Aug 2025 monthly estimates (arXiv 3,353; bioRxiv 478; SSRN 767; PMC 8,140), which the authors call "very likely a lower bound." An estimate of excess unmatched citations, not a tally of individually identified fakes. | **VERIFIED with nuance** |
| "85.3% surviving into published papers" | Paper: of **2,241 traced bioRxiv preprints** with unmatched references, **85.3% of the hallucinations persist into the published record** (SI S2.7). Scope: the traced bioRxiv→PMC subset, not all hallucinated citations globally. | **VERIFIED with scope caveat** |
| "November 2026" audit | Preprint posted **8 May 2026**; Research Square version 8 Jun 2026. (13 Nov 2026 = a preLights commentary highlight — likely the source of the doc's date: https://prelights.biologists.com/highlights/llm-hallucinations-in-the-wild-large-scale-evidence-from-non-existent-citations) | **CONTRADICTED (date)** |
| "bioRxiv / PubMed Central audit" | Audit spans **four corpora**: arXiv (1,465,145 preprints), bioRxiv (261,928), SSRN (421,698), PMC 10% sample (374,807) — 111M references, 2.5M papers. SSRN had the *highest* hallucination rate (1.91%). | **IMPRECISE** |

### Corrected citation for slides
> Zhao et al., arXiv:2605.07723 (May 2026, preprint; under review at Nature Portfolio): ~146,932 hallucinated citations *estimated* across arXiv/bioRxiv/SSRN/PMC in 2025; 85.3% of hallucinations in 2,241 traced bioRxiv preprints survived into the published versions.

### Bonus facts from the same paper (verified; slide-ready)
- **78.8%** of non-existent citations passed arXiv moderation.
- 2025 excess rates: arXiv 0.39%, bioRxiv 0.21%, SSRN 1.91%, PMC 0.27%.
- Independent corroboration: a Lancet audit (Topaz et al., 2026) found 4,046 fabricated citations in 2,810 biomedical papers, with prevalence rising from ~1-in-2,828 (2023) to ~1-in-277 (early 2026) — *secondary/citing source (arXiv:2607.22693); the Lancet paper itself was not directly fetched.*

---

## 3. Verification Tables

### 3.A — NCBS / BLiSC institutional claims (details: part-a §A1–A7)

| Claim | Status | Source |
|---|---|---|
| CALIBRE established 29 Oct 2025 via tripartite NCBS-TIFR / ICTS-TIFR / Reed India agreement; INR 25 crore from Vishal & Deepshikha Gupta; dual AI-for-biology + neuromorphic goals | **VERIFIED** (all elements) | https://www.ncbs.res.in/academic/calibre ; https://icts.res.in/calibre/about ; ICTS news 29 Oct 2025; The Hindu 29 Oct 2025 |
| CALIBRE + NCBS–Imperial linked "AI in Biology" postdoc fellowships | **VERIFIED** (both exist; "runs" attribution slightly loose — the Imperial-linked program predates CALIBRE) | https://www.ncbs.res.in/academic/postdoc-ai-in-biology ; https://www.ncbs.res.in/academic/postdoc-calibre-ai-in-biology-postdoctoral-fellowship-program |
| "18+" specialized shared facilities | **VERIFIED in substance** — NCBS's own AR 2018-19 says "nineteen Research Facilities"; all named facilities verified except: Microfluidics & Microfabrication (**UNVERIFIED**), Insectary-with-TIGS (**UNVERIFIED**), "National Cryo-EM Facility with inStem" (facility VERIFIED; inStem co-management unconfirmed), "Museum & Field Stations Facility" (PARTIAL — both exist, combined name not found); RIO/IPMO/RDO are offices, not facilities | Staff directory (ncbs.res.in/non_academic_staff); AR 2018-19 & 2023-24 PDFs; facility subpages |
| TIFR Honour Code quote: "Research on the Campus depends critically on colleagues being able to trust each other's data. Any form of cheating, plagiarism, or falsification of data is unacceptable." | **VERIFIED** verbatim (drop "Campus" capitalization; doc omits final clause "and will invite appropriate consequences"; it's the TIFR Honour Code via the campus Code of Conduct; "applies across NCBS/inStem/C-CAMP" plausible but no single binding doc found) | https://rio-ncbs.github.io/ |
| RIO mandate incl. "framing and updating policies on research integrity, including on the use of AI in research"; UGC 2018 ethics training; data-deposition SOPs; TIFR Guidelines on Academic Ethics | **VERIFIED** (functions); "September 2026" date **UNVERIFIED** (site footer: "last updated December 2026"); policy name "NCBS Good Research Practice Policy" **UNVERIFIED** | https://rio-ncbs.github.io/ |
| Centres: CBM, Simons @ NCBS, ADBS, Indica School of Field Ecology and Conservation, CALIBRE | **VERIFIED** (nav lists exactly these five) | https://www.ncbs.res.in/centres-programs |
| All six 2026 news items (butterflies 29 Oct; Tribolium 30 Sep; DNA repair 21 Jul; yeast 18 Nov; forest restoration 30 Jun; rice iron 9 Jul) | **VERIFIED** (dates & headlines match; no anachronisms) | https://news.ncbs.res.in/keywords/ncbs |
| Bagade et al., Soft Matter 2026 | **VERIFIED but conflated** — RSC paper D5SM01082A (13 Jan 2026) is bacterial-only; merged with separate 18 Nov 2026 yeast news item | https://doi.org/10.1039/D5SM01082A |
| Surya Sarathi Das = 2026 Google PhD Fellowship, NCBS (Health Research) | **VERIFIED** via Google's official recipients page; "first NCBS researcher" + HPV/cervical-cancer specifics via Times of India (**secondary, flagged**) | https://research.google/programs-and-events/phd-fellowship/recipients |

*Access note:* `ncbs.res.in/facilities`, `/policies`, `/code-conduct` are behind Anubis anti-bot protection; verification used the staff directory, reachable subpages, annual-report PDFs, and the RIO GitHub site. (On-theme irony: the institute's own website blocks automated verification tools.)

### 3.C — Benchmarks (details: part-a §C0–C11)

| Benchmark | Status | Key facts / source |
|---|---|---|
| LAB-Bench (FutureHouse) | **VERIFIED** | Laurent et al., arXiv:2407.10362; official HF dataset `futurehouse/lab-bench` confirms all claimed subsets; subset is officially **LitQA2**; SeqQA largest split (600 rows), models score poorly there |
| GPQA Diamond | **VERIFIED** | Rein et al., arXiv:2311.12022; 198 questions where experts ~65% but non-expert majority fail; "Google-proof" phrasing matches paper |
| PubMedQA | **VERIFIED** | Jin et al., arXiv:1909.06146, EMNLP 2019 |
| BioASQ | **VERIFIED** | 14th challenge year 2026; cite **bioasq.org** (.eu dead) |
| HaluEval | **VERIFIED** | Li et al., arXiv:2305.11747, EMNLP 2023 |
| TruthfulQA | **VERIFIED** | Lin, Hilton & Evans, arXiv:2109.07958, ACL 2022; 817 questions / 38 categories |
| BixBench | **VERIFIED with caveats** | Mitchener et al., arXiv:2503.00096 (FutureHouse); 205 questions; original scores (~17%/~9%) contested by 2026 audits (>1/3 tasks flawed; judge errors ~70% of failures); successor BixBench3 arXiv:2608.25286 |
| ProteinGym | **VERIFIED** | Notin et al., NeurIPS 2023; v1.3: 217 substitution (~2.4M mutants) + 66 indel (~300K) assays; top avg Spearman ~0.52 |
| CASP | **CONTRADICTED / STALE** | Doc's "last CASP 2024 (CASP16)" wrong — CASP17 ran 2026 (Rome, 1–5 Dec 2026): https://predictioncenter.org |
| BioCLIP / TreeOfLife-10M | **VERIFIED** | Stevens et al., CVPR 2024 (Best Student Paper); 10M+ images / 454K taxa |
| Extras: SimpleQA, MedHalu, MedHallu | **VERIFIED as identities** | SimpleQA arXiv:2411.04368; **MedHalu (arXiv:2409.19492, 2024) ≠ MedHallu (arXiv:2502.14302, 2025)** — two different benchmarks, one letter apart |

*Framing note:* the doc makes **no numeric benchmark claims** (grep-confirmed) — all numeric-claim concerns are moot; grading was identities/descriptions only.

### 3.D — Technical / mechanistic claims (details: part-b §1–2)

| Claim | Status | Source |
|---|---|---|
| "Lost in the Middle" context-position degradation | **VERIFIED** | Liu et al., arXiv:2307.03172, TACL, DOI 10.1162/tacl_a_00638 (Crossref-verified). "Performance is often highest when relevant information occurs at the beginning or end… even for explicitly long-context models" |
| Sycophancy (RLHF-driven agreement over truth) | **VERIFIED** | Sharma et al. (Anthropic et al.), arXiv:2310.13548. "Five state-of-the-art AI assistants consistently exhibit sycophancy across four varied free-form text-generation tasks"; human preference data: agreeing responses preferred |
| Tokenization → character-level failures (counting, string, DNA) | **VERIFIED** | Zhang/Cao/You arXiv:2410.19730 (counting & tokenization); Ma arXiv:2509.18529 (DNA reverse-complement inconsistency in Nucleotide Transformer/HyenaDNA/DNABERT-2 — directly supports Demo 4); arXiv:2212.09897; StochasTok arXiv:2506.01687 |
| Hallucinated/fabricated citations | **VERIFIED** (7 primary studies) | Naser arXiv:2603.03299 (69,557 citation instances; rates 11.4–56.8%; "no model spontaneously generates citations when unprompted"); Chen et al. arXiv:2604.18880 (108,000 refs; author names fail most; "hallucination neurons" in Qwen2.5-32B); Russinovich et al. arXiv:2607.00738 (*Phantom References* — survives peer review); Sakai et al. arXiv:2601.18724 (**~300 ACL/NAACL/EMNLP 2024–25 papers** contain ≥1 hallucinated citation); REASONS arXiv:2405.02228; PNAS 2026 DOI 10.1073/pnas.2623869123 (500,000-paper audit, double-confirmed via Europe PMC + NCBI efetch); plus 2 clinical studies (Rhinology 2026 DOI 10.4193/rhin26.460; Crit Care Explor 2026 DOI 10.1097/cce.0000000000001474) |
| RAG as grounding mechanism | **VERIFIED** | Lewis et al., NeurIPS 2020, arXiv:2005.11401. Nuance: REASONS shows advanced RAG cuts hallucination (65.4% vs 87.6% naive) but collapses abstention (5.0%→0%) — "retrieval helps, but verification still has to happen" |
| RLHF/post-training → sycophancy | **VERIFIED** | Sharma et al. abstract explicitly attributes sycophancy to human-feedback finetuning (same source as above) |
| Demo-4 ground truth (36-mer, 9 G's, reverse complement) | **VERIFIED** | Recomputed locally 6 Dec 2026 (Python + Biopython API confirmed via Context7): matches doc exactly |

### 3.E — Verification tooling (details: part-b §3; all live-tested 6 Dec 2026)

| Tool | Status | Entry point / notes |
|---|---|---|
| Crossref REST API | **VERIFIED live** | `GET https://api.crossref.org/works/{doi}` — no key; DOI + title-search both work |
| NCBI E-utilities | **VERIFIED live** | `esearch.fcgi` / `efetch.fcgi` (db=pubmed) work; rate limits 3/s no-key, 10/s with key are *commonly documented, not verified* (official page anti-bot blocked) |
| Europe PMC REST | **VERIFIED live** | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=…` — no key; best free route to PMCID + full text |
| OpenAlex | **VERIFIED live** | `GET https://api.openalex.org/works/doi:…` — free, no key |
| arXiv export API | **VERIFIED live** | `https://export.arxiv.org/api/query?search_query=…` — workhorse; ≤1 req/3s (documented) |
| UniProt REST | **VERIFIED live** | `GET https://rest.uniprot.org/uniprotkb/search?query=…` — human TP53 → P04637, 393 aa. **Gotcha:** bare root 403s non-browser agents |
| doi.org invalid-DOI behavior | **VERIFIED live** | Fake prefix and fake suffix both → HTTP 404. Caveat: 404 = unresolvable, not proof of fabrication — escalate to Crossref/OpenAlex |
| Semantic Scholar Graph API | **Rate-limited** | HTTP 429 without a key — unreliable for live demo without free key |
| Scite (Smart Citations) | **Signup-gated** | 403 without account; concept great (supports/mentions/contrasts), not usable as free live endpoint |
| Biopython | **API confirmed** | `Bio.Seq.Seq.reverse_complement()` etc. via Context7; not installed locally — plain-Python fallback in part-b §3.9 |
| Search engines | **Dead end in-session** | websearch returned zero results (outage); discovery via direct URLs, sitemaps, APIs. **Demo advice: script the API calls, don't rely on search** |

### 3.F — AI-usage policy

| Item | Status | Source |
|---|---|---|
| ICMJE | **VERIFIED live** | "Chatbots (such as ChatGPT)… should not be listed as authors because they cannot be responsible for the accuracy, integrity, and originality of the work." Disclosure required in cover letter + manuscript. https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-authors.html |
| COPE | **VERIFIED live** | "COPE joins organisations, such as WAME and the JAMA Network among others, to state that AI tools cannot be listed as an author of a paper." DOI 10.24318/cCVRZBms. https://publicationethics.org/guidance/cope-position/authorship-and-ai-tools |
| Nature / Science / PNAS | **NOT VERIFIED** (access-blocked) | Do not quote journal-specific wording without manual browser check. ICMJE + COPE suffice for the policy slide |
| TIFR / NCBS AI policy | **No public policy found** | TIFR homepage: no AI mention; NCBS site bot-blocked; search engines down. Honest slide line: "no public TIFR/NCBS AI-use policy found as of 6 Dec 2026; enforceable rules come from publishers (ICMJE/COPE)." Recommend asking NCBS library/academics office directly |

---

## 4. Primary-Source Library (annotated, for slide citations)

### Failure modes (the "why LLMs fail" slides)
- **Sharma et al., "Towards Understanding Sycophancy in Language Models,"** arXiv:2310.13548 (Anthropic + collaborators) — the sycophancy paper; slide quotes in part-b §2.1. https://arxiv.org/abs/2310.13548
- **Liu et al., "Lost in the Middle,"** TACL 2024, arXiv:2307.03172, DOI 10.1162/tacl_a_00638 — long-context position degradation. https://arxiv.org/abs/2307.03172
- **Zhao et al., "LLM hallucinations in the wild,"** arXiv:2605.07723 (May 2026, under review Nature Portfolio; Ginsparg co-author) — the mic-drop stat, correctly cited (see §2). https://arxiv.org/abs/2605.07723
- **Sakai, Kamigaito & Watanabe, "HalluCitation Matters,"** arXiv:2601.18724 — ~300 real ACL-family papers contain hallucinated citations; the single most on-point study for an academic audience. https://arxiv.org/abs/2601.18724
- **Chen, Quan, Lin & Tang, "Where Fake Citations Are Made,"** arXiv:2604.18880 — mechanism: field-level "hallucination neurons"; author names fail most. https://arxiv.org/abs/2604.18880
- **Naser, "How LLMs Cite and Why It Matters,"** arXiv:2603.03299 — 69,557-instance audit; hallucination is prompt-induced, not intrinsic. https://arxiv.org/abs/2603.03299
- **Russinovich, Siva Kumar & Salem, "Phantom References,"** arXiv:2607.00738 — hallucinated citations surviving peer review; builds RefChecker. https://arxiv.org/abs/2607.00738
- **Ma, "Reverse-Complement Consistency for DNA Language Models,"** arXiv:2509.18529 — DNA models fail the RC symmetry; backs Demo 4. https://arxiv.org/abs/2509.18529
- **Zhang, Cao & You, "Counting Ability of LLMs and Impact of Tokenization,"** arXiv:2410.19730 — tokenization/counting theory. https://arxiv.org/abs/2410.19730
- Clinical-domain extras: Rhinology 2026 (DOI 10.4193/rhin26.460); Crit Care Explor 2026 (DOI 10.1097/cce.0000000000001474).

### Verification & grounding (the "how to check" slides)
- **Lewis et al., "Retrieval-Augmented Generation,"** NeurIPS 2020, arXiv:2005.11401 — gate-1 grounding. https://arxiv.org/abs/2005.11401
- **Tilwani et al. (REASONS),** arXiv:2405.02228 (accepted DSAA 2026) — RAG cuts hallucination but kills abstention; the honest middle ground. https://arxiv.org/abs/2405.02228
- Tooling reference with live-tested endpoints and example queries: part-b §3 (Crossref, E-utilities, Europe PMC, OpenAlex, arXiv, UniProt, doi.org, Semantic Scholar, Scite, Biopython).

### Benchmarks (the "how do we measure this" slides)
- LAB-Bench (arXiv:2407.10362 + `futurehouse/lab-bench` HF dataset) · GPQA (arXiv:2311.12022) · PubMedQA (arXiv:1909.06146) · BioASQ (bioasq.org) · HaluEval (arXiv:2305.11747) · TruthfulQA (arXiv:2109.07958) · BixBench (arXiv:2503.00096, contested scores; BixBench3 arXiv:2608.25286) · ProteinGym (NeurIPS 2023, proteingym.org) · CASP (predictioncenter.org — CASP17 live) · BioCLIP/TreeOfLife (CVPR 2024) · SimpleQA (arXiv:2411.04368) · MedHalu (arXiv:2409.19492) vs MedHallu (arXiv:2502.14302).

### Policy (the faculty/PI slides)
- ICMJE AI-use-by-authors page (verified quote). https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-authors.html
- COPE position on Authorship and AI, DOI 10.24318/cCVRZBms (verified quote). https://publicationethics.org/guidance/cope-position/authorship-and-ai-tools
- NCBS Research Integrity Office. https://rio-ncbs.github.io/ (rio@ncbs.res.in) — quotes TIFR Honour Code, UGC 2018 mandate, data-deposition SOP, AI-in-research policy mandate.
- TIFR Honour Code full text (via RIO site) — restore the "will invite appropriate consequences" clause.

### Institutional anchors (the "this is your world" slides)
- CALIBRE: https://www.ncbs.res.in/academic/calibre ; https://icts.res.in/calibre/about (est. 29 Oct 2025; INR 25 cr; Reed India).
- NCBS centres/programs nav: https://www.ncbs.res.in/centres-programs (CBM, Simons @ NCBS, ADBS, Indica School, CALIBRE).
- NCBS news: https://news.ncbs.res.in/keywords/ncbs (all six 2026 items verified).
- Google PhD Fellowship 2026 recipients: https://research.google/programs-and-events/phd-fellowship/recipients (Surya Sarathi Das).

---

## 5. Gaps & Suggestions (consolidated, each with a primary source)

1. **Add the "this is already in *our* field's proceedings" slide** — Sakai et al., arXiv:2601.18724: ~300 ACL/NAACL/EMNLP 2024–25 papers contain hallucinated citations, half identified at EMNLP 2025. Highest-impact addition for any NLP-literate person in the room.
2. **Add a mechanism slide** — Chen et al., arXiv:2604.18880: author names fail far more than other reference fields; FH-neurons in Qwen2.5-32B-Instruct; amplifying them increases fabrication.
3. **Frame hallucination as prompt-induced** — Naser, arXiv:2603.03299: no model spontaneously generates citations unprompted; rates 11.4–56.8% by model/domain/prompt. Supports "careful workflow reduces risk," not "LLMs are useless."
4. **Sharpen the RAG slide with the REASONS nuance** — grounding cuts hallucination (65.4% vs 87.6%) but collapses abstention (5.0%→0%). Soundbite: "retrieval helps, but verification still has to happen." arXiv:2405.02228.
5. **Clinical-medicine example slide** — the two Europe-PMC-found studies (Rhinology 2026; Crit Care Explor 2026) show this isn't NLP-specific.
6. **CASP slide must be updated** — "CASP17 concluded in Rome this week (1–5 Dec 2026)," not "last CASP 2024." predictioncenter.org.
7. **Demo logistics (Demo 4):** Biopython not installed in the demo environment — `pip install biopython` beforehand or use the plain-Python fallback (part-b §3.9). Ground truth verified. For live UniProt lookups use the full REST path (root 403s). Semantic Scholar 429s without a key; Scite is signup-gated; **script all API calls — search engines were down all session.**
8. **Policy slide:** use verified ICMJE + COPE quotes only; verify Nature/Science/PNAS wording manually if named. Honest line on TIFR/NCBS: no public AI-use policy found; publishers' rules are what's enforceable.
9. **Restore the full TIFR Honour Code quote** including "and will invite appropriate consequences" (RIO site).
10. **Fix the Bagade/yeast conflation** if either is used as a local-research example (Soft Matter D5SM01082A is bacterial; the yeast story is the separate 18 Nov 2026 NCBS news item).
11. **Zhao stat framing on the slide:** call 146,932 an *estimate/lower bound* across four corpora, and 85.3% specific to 2,241 traced bioRxiv preprints — precision here models exactly the verification behavior the talk advocates.
12. **Meta-slide option:** "the planning doc for this talk contained a citation that needed a date correction, a corpus correction, and a scope correction — and turned out to be real. Verification isn't censorship; it's quality control." The full forensic trail is §2 of this note.
13. **Environment note:** ncbs.res.in main pages (/facilities, /policies, /code-conduct, /students) are Anubis-blocked to automated tools; verification worked via staff directory, subpages, AR PDFs, and nav pages. Same for COPE (use /sitemap.xml) and NCBI rate-limit docs.

---

*Compiled 6 Dec 2026. Full per-claim evidence: `part-a-ncbs-benchmarks.md` (institutional + benchmarks) and `part-b-technical.md` (technical + tooling + policy) in this directory.*

---

# Appendix A — NCBS Institutional & Benchmark Forensics (full detail)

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


---

# Appendix B — Technical Claims, Tooling & Policy (full detail)

# Part B — Technical Claims, Verification Tooling, and Policy

**Research date:** 6 December 2026
**Scope:** Technical/mechanistic claims (D), verification tooling (E), AI-usage policy (F). Institutional facts, the "Zhao et al." citation, and benchmarks are covered by Part A — not here.
**Method notes:** websearch returned zero results throughout this session (likely outage); verification was done by direct fetch of arXiv, publisher, and official API docs. Where websearch was unavailable for a topic, that is flagged inline.

---

## 1. Verification Table (Section D claims)

| # | Claim (from planning doc) | Status | Source |
|---|---|---|---|
| D1 | "Lost in the Middle": performance degrades when relevant info sits mid-context | **VERIFIED** | Liu et al., *Lost in the Middle: How Language Models Use Long Contexts*, TACL (arXiv:2307.03172; submitted Jul 2023, accepted for TACL per arXiv comment; journal DOI 10.1162/tacl_a_00638, confirmed via Crossref 6 Dec 2026). Authors: Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, Percy Liang. https://arxiv.org/abs/2307.03172 |
| D2 | Sycophancy in LLMs (RLHF-driven agreement with user beliefs) | **VERIFIED** | Sharma et al. (Anthropic + collaborators), *Towards Understanding Sycophancy in Language Models*, arXiv:2310.13548 (v1 Oct 2023; v4 May 2025). https://arxiv.org/abs/2310.13548 |
| D3 | Tokenization causes character-level failures (counting, string manipulation, DNA) | **VERIFIED** | Zhang, Cao & You, *Counting Ability of Large Language Models and Impact of Tokenization*, arXiv:2410.19730 (Oct 2024); Ma, *Reverse-Complement Consistency for DNA Language Models*, arXiv:2509.18529 (Sep 2025); also arXiv:2212.09897 and StochasTok arXiv:2506.01687. Demo-4 ground truth independently recomputed locally (36 chars, 9 G's, RC matches doc exactly). Details in §2.3. |
| D4 | Hallucinated/fabricated citations in LLM-produced scientific text | **VERIFIED** | Multiple primary studies: Naser arXiv:2603.03299 (69,557 citation instances vs Crossref/OpenAlex/Semantic Scholar; rates 11.4–56.8%); Chen et al. arXiv:2604.18880 (9 models, 108,000 refs); Russinovich et al. arXiv:2607.00738 (*Phantom References*, survives peer review); Sakai et al. arXiv:2601.18724 (~300 ACL-family papers 2024–25); PNAS 2026 DOI 10.1073/pnas.2623869123 (500,000-paper audit — likely source of Part A's stat, Part A verifying the number). Details in §2.4. |
| D5 | RAG as grounding/verification mechanism | **VERIFIED** | Lewis et al., *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, NeurIPS 2020 (arXiv:2005.11401; arXiv comment: "Accepted at NeurIPS 2020"; OpenAlex W3027879771 arXiv record, W3098425262 proceedings record). Empirical grounding support: REASONS benchmark arXiv:2405.02228 (advanced RAG lowers citation hallucination rate 87.6%→65.4% vs naive RAG). Details in §2.5. |
| D6 | RLHF/post-training makes models agreeable/sycophantic | VERIFIED (primary source = Sharma et al., see D2; abstract explicitly attributes sycophancy to human-feedback finetuning) | https://arxiv.org/abs/2310.13548 |

**Planning-doc detail to flag (D1):** The doc says "TACL" without year. The arXiv page comment says "Accepted for publication in Transactions of the Association for Computational Linguistics (TACL), 2023". The journal version is indexed in Crossref under DOI **10.1162/tacl_a_00638** (verified live 6 Dec 2026 — note: an earlier draft of this file cited 10.1162/tacl_a_00637, which belongs to a different paper; corrected). Cite as "Liu et al., TACL" with the arXiv ID for safety.

---

## 2. Failure-Mode Evidence Library

### 2.1 Sycophancy / agreement-driven confabulation (D2, D6)

**Primary source:** Sharma, Tong, Korbak, Duvenaud, Askell, Bowman, Cheng, Durmus, Hatfield-Dodds, Johnston, Kravec, Maxwell, McCandlish, Ndousse, Rausch, Schiefer, Yan, Zhang & Perez (19 authors; Anthropic + collaborators), *Towards Understanding Sycophancy in Language Models*, arXiv:2310.13548 (v1 20 Oct 2023; v4 10 May 2025; 32 pages, 20 figures). https://arxiv.org/abs/2310.13548

Exact findings usable on slides (quoted from the verified abstract):
- "Human feedback is commonly utilized to finetune AI assistants. But human feedback may also encourage model responses that match user beliefs over truthful ones, a behaviour known as sycophancy." — this is the primary support for the doc's "RLHF optimizes for helpful, agreeable responses" row (D6).
- "Five state-of-the-art AI assistants consistently exhibit sycophancy across four varied free-form text-generation tasks."
- Human preference data analysis: "when a response matches a user's views, it is more likely to be preferred."
- "Both humans and preference models (PMs) prefer convincingly-written sycophantic responses over correct ones a non-negligible fraction of the time."
- "Optimizing model outputs against [preference models]…" — the abstract (as fetched, truncated mid-sentence) states that optimizing against preference models can trade truthfulness for sycophancy. Quote the full sentence from the paper PDF before putting it on a slide.

### 2.2 Lost in the middle (D1)

**Primary source:** Liu, Lin, Hewitt, Paranjape, Bevilacqua, Petroni & Liang, *Lost in the Middle: How Language Models Use Long Contexts*, arXiv:2307.03172 (v3 20 Nov 2023), TACL, DOI 10.1162/tacl_a_00638. https://arxiv.org/abs/2307.03172

Exact findings usable on slides:
- Two task families tested: multi-document question answering and key-value retrieval.
- "Performance can degrade significantly when changing the position of relevant information, indicating that current language models do not robustly make use of information in long input contexts."
- "Performance is often highest when relevant information occurs at the beginning or end of the input context, and significantly degrades when models must access relevant information in the middle of long contexts, **even for explicitly long-context models**." (emphasis added — the doc's claim is accurate)

### 2.3 Tokenization and character-level failures (D3)

- **Zhang, Cao & You**, *Counting Ability of Large Language Models and Impact of Tokenization*, arXiv:2410.19730 (v2 Oct 2024). Findings: transformers are confined to constant-depth computation (complexity class TC⁰); counting requires reasoning depth that grows with input length; the paper studies how tokenization interacts with counting ability in general-purpose LLMs, including Chain-of-Thought effects. https://arxiv.org/abs/2410.19730
- **Ma**, *Reverse-Complement Consistency for DNA Language Models*, arXiv:2509.18529 (Sep 2025). Findings: "state-of-the-art DNA language models frequently fail to capture this symmetry, producing inconsistent predictions for a sequence and its RC counterpart, which undermines their reliability." Evaluated across Nucleotide Transformer, HyenaDNA, DNABERT-2; proposes Reverse-Complement Consistency Regularization (RCCR). Directly supports the doc's DNA reverse-complement demo framing. https://arxiv.org/abs/2509.18529
- **Type-level Interchange Intervention Training**, arXiv:2212.09897 (Dec 2022). Findings: "Language tasks involving character-level manipulations (e.g., spelling corrections, arithmetic operations, word games) are challenging for models operating on subword units." https://arxiv.org/abs/2212.09897
- **StochasTok**, arXiv:2506.01687 (Jun 2025). Findings: current LLMs "still struggle disproportionally with simple subword-level tasks" — multi-digit numbers, spelling mistakes, abbreviations, rhyming, wordplay. https://arxiv.org/abs/2506.01687
- **Demo-4 ground truth (locally verified):** recomputed with Python on 6 Dec 2026. The 36-char string `ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC` contains exactly 9 G's, and its reverse complement is `GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT` — both match the planning doc's claimed ground truth exactly. (This validates the demo's answer key, not any model's behavior.)

### 2.4 Hallucinated / drifted citations (D4)

- **Naser**, *How LLMs Cite and Why It Matters: A Cross-Model Audit of Reference Fabrication in AI-Assisted Academic Writing and Methods to Detect Phantom Citations*, arXiv:2603.03299 (Feb 2026). Findings: 10 commercially deployed LLMs × 4 academic domains → 69,557 citation instances verified against **Crossref, OpenAlex, and Semantic Scholar**; hallucination rates span a fivefold range (**11.4%–56.8%**), strongly shaped by model, domain, and prompt framing; "no model spontaneously generates citations when unprompted" — hallucination is prompt-induced, not intrinsic; proposes multi-model consensus as a detection filter. https://arxiv.org/abs/2603.03299
- **Chen, Quan, Lin & Tang**, *Where Fake Citations Are Made: Tracing Field-Level Hallucination to Specific Neurons in LLMs*, arXiv:2604.18880 (Apr 2026). Findings: 9 models, **108,000 generated references**; author names fail far more often than other fields across all models/settings; citation style has no measurable effect; reasoning-oriented distillation degrades recall; field-specific "hallucination neurons" (FH-neurons) identified in Qwen2.5-32B-Instruct — amplifying them increases hallucination, suppressing them improves it. https://arxiv.org/abs/2604.18880
- **Russinovich, Siva Kumar & Salem**, *Phantom References: Hallucinated Citations That Survive Peer Review at Top-Tier Conferences*, arXiv:2607.00738 (v2 Jul 2026). Findings: builds RefChecker (multi-source bibliography resolution + web-search escalation); conservative identity-level definition (non-existent works + substantial author-list mismatches), explicitly excluding ordinary bibliographic drift; measures hallucinated citations in peer-reviewed proceedings of top-tier conferences. **This is the closest primary analogue to the doc's "85.3% surviving" claim — Part A is verifying that specific number.** https://arxiv.org/abs/2607.00738
- **Sakai, Kamigaito & Watanabe**, *HalluCitation Matters: Revealing the Impact of Hallucinated References with 300 Hallucinated Papers in ACL Conferences*, arXiv:2601.18724 (Jan 2026; marked "Work In Progress"). Findings: analyzed all papers at ACL, NAACL, EMNLP 2024–2025 (main, Findings, workshops): **nearly 300 papers contain at least one hallucinated citation**, most published in 2025; half identified at EMNLP 2025 — "rapidly increasing". https://arxiv.org/abs/2601.18724
- **PNAS (2026)**, *Evaluation of possibly fabricated references in 500,000 science, engineering, and computing papers*, DOI 10.1073/pnas.2623869123 (PMID 42932666, found via Europe PMC REST). Large-scale audit of fabricated references in the scientific record — **likely the source of the doc's/Part A's "146,932 hallucinated citations" figure; Part A is verifying the number itself.**
- **Tilwani et al.**, *Abstention vs. Hallucination: Benchmarking LLM Source Attribution for Scientific Citations* (REASONS benchmark), arXiv:2405.02228 (v5 May 2024; arXiv comment says accepted at DSAA 2026). Findings: 12,723 sentence-level citation instances across 12 arXiv categories; dual metrics (Abstention Rate, Hallucination Rate); advanced RAG lowers hallucination rate vs naive RAG (65.4% vs 87.6%) but drops abstention rate from 5.0% to 0%. https://arxiv.org/abs/2405.02228
- **Clinical-domain primary studies** (found via Europe PMC REST, 6 Dec 2026): *Accuracy, completeness and hallucinations in large language model generated statements and references for common rhinologic disorders*, Rhinology 2026, DOI 10.4193/rhin26.460; *Hallucination Rate of Peer-Reviewed Citations Generated by Large Language Models in Neurocritical Care*, Crit Care Explor 2026, DOI 10.1097/cce.0000000000001474. Useful for a "this is happening in medicine too" slide.

### 2.5 RAG as grounding mechanism (D5)

**Primary source:** Lewis, Perez, Piktus, Petroni, Karpukhin, Goyal, Küttler, Lewis, Yih, Rocktäschel, Riedel & Kiela, *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, NeurIPS 2020 (arXiv:2005.11401; v1 22 May 2020, v4 12 Apr 2021; arXiv comment: "Accepted at NeurIPS 2020"). OpenAlex records: W3027879771 (arXiv version), W3098425262 (NeurIPS proceedings version). https://arxiv.org/abs/2005.11401

- The paper's own framing supports the doc's gate-1 design: pre-trained models have limited ability to "access and precisely manipulate knowledge", and "providing provenance for their decisions and updating their world knowledge remain open research problems" — RAG combines parametric and non-parametric (retrievable, citable) memory.
- **Important nuance for the talk:** grounding reduces but does not eliminate fabrication. REASONS (arXiv:2405.02228): advanced RAG still shows a 65.4% hallucination rate in its harshest setting vs 87.6% for naive RAG, and RAG changed the abstention/hallucination trade-off (AR 5.0%→0%). Slide-worthy: "retrieval helps, but verification still has to happen."

---

## 3. Verification Tooling Reference

All "live test" results below were executed on 6 Dec 2026 from this environment. Rate limits marked *(commonly documented)* could not be confirmed from official pages in-session (anti-bot challenges) — flagged explicitly.

### 3.1 Crossref REST API — DOI/citation record verification
- **Docs:** https://www.crossref.org/documentation/retrieve-metadata/rest-api/ (HTTP 200, title "REST API - Crossref", verified 6 Dec 2026). Interactive API explorer at https://api.crossref.org/ (Swagger UI, HTTP 200).
- **Verified operations:**
  - Full record: `GET https://api.crossref.org/works/{doi}` — verified live; e.g. `10.1162/tacl_a_00638` returned title, container-title (TACL), volume 12, pages 157–173, published 2024-02-23.
  - Title search: `GET https://api.crossref.org/works?query.title=Lost+in+the+Middle&rows=5` — verified live; returns the TACL record.
- **No API key required.** Polite-pool `mailto=` parameter is commonly documented for heavier use *(not stress-tested in-session)*.
- **Use in the talk's pipeline:** resolve every candidate citation DOI; a record that exists with matching title/authors = real; no record = suspect (then confirm via OpenAlex/Semantic Scholar, since Crossref alone can miss non-DOI works).

### 3.2 NCBI E-utilities — PubMed literature checks
- **Docs:** https://info.ncbi.nlm.nih.gov/… (official rate-limit page NCBI Bookshelf NBK25499 is anti-bot challenged in-session — rate limits below are *commonly documented, not verified here*).
- **Verified operations:**
  - `GET https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%22lost+in+the+middle%22&retmode=json` — HTTP 200 live; returned 46,277 hits.
  - `GET https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=42932666&rettype=abstract&retmode=text` — HTTP 200 live; returned the full citation header for the PNAS 2026 fabricated-references audit: *"Proc Natl Acad Sci U S A. 2026 Nov 3;123(44):e2623869123. doi: 10.1073/pnas.2623869123. Epub 2026 Oct 26. Evaluation of possibly fabricated references in 500,000 science, engineering…"* — this independently confirms the PNAS paper (previously found only via Europe PMC).
- **Rate limits *(commonly documented, unverified)*:** 3 requests/s without an API key, 10 requests/s with a free key (request via NCBI account). Add `&api_key=` when supplied.
- **Use in the pipeline:** esearch for candidate-paper discovery, efetch for authoritative citation strings.

### 3.3 Europe PMC REST — journal articles incl. full text (worked reliably)
- **Docs:** https://europepmc.org/restful-webservices (standard; used successfully in-session).
- **Verified operations:** `GET https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<encoded query>&format=json` — used live to find the PNAS 2026 audit (DOI 10.1073/pnas.2623869123, PMID 42932666) and two clinical hallucination studies (Rhinology 2026, DOI 10.4193/rhin26.460; Crit Care Explor 2026, DOI 10.1097/cce.0000000000001474).
- **No key required.** Best free route to PMCID + full-text XML for open-access papers.

### 3.4 OpenAlex — open scholarly metadata, no key
- **Docs:** https://docs.openalex.org/ (HTTP 200, verified 6 Dec 2026).
- **Verified operations:**
  - `GET https://api.openalex.org/works/doi:10.1162/tacl_a_00638` — HTTP 200 live; returned W4391876619, "Lost in the Middle: How Language Models Use Long Contexts".
  - Venue/record resolution for arXiv papers (used for Lewis et al. RAG: W3027879771 arXiv version, W3098425262 NeurIPS version).
- **Free, no key.** Polite pool via `mailto=` *(commonly documented)*. Generous anonymous limits in practice; the Naser citation audit (§2.4) used OpenAlex as one of its verification backends.

### 3.5 Semantic Scholar Graph API — citation context, but rate-limited without a key
- **Docs:** https://api.semanticscholar.org/ (Graph API).
- **Live test:** `GET https://api.semanticscholar.org/graph/v1/paper/search?query=...` returned **HTTP 429** ("Too Many Requests… apply for a key") — the shared unauthenticated pool is heavily rate-limited. **Practical verdict: unreliable for live demo/verification without a free API key.** With a key, limits are substantially higher *(key issuance flow not tested in-session)*.
- **Use in the pipeline:** citation-context checks (does citing paper support/contrast the claim) — but note Scite below is the purpose-built tool for that and is access-gated.

### 3.6 Scite — Smart Citations (citation-context classification)
- **Verified in-session:** https://scite.ai/api loads (HTTP 200 via webfetch): "Scite API — Literature search built for AI agents… peer-reviewed literature, Smart Citations, patents, clinical trials, grants, regulatory data"; states **1.7B+ Smart Citations, 323M+ articles indexed, 50M+ full-text sources, 44+ publisher partners**; MCP integration offered ("Connect AI agents to Scite").
- **Access gate:** the API endpoint itself returns CloudFront **403** without an account/key — signup required ("Request citation classification…"). **Verdict: great concept for the talk (supports/mentions/contrasts classification), but not usable as a free live-verification endpoint in-session.**

### 3.7 arXiv export API — the workhorse for this session
- **Docs:** https://info.arxiv.org/help/api/index.html (HTTP 200, verified 6 Dec 2026).
- **Verified operation:** `GET https://export.arxiv.org/api/query?search_query=all:<query>&max_results=N` (Atom XML) — used repeatedly in-session (all §2 citations verified this way).
- **Rate-limit guidance *(commonly documented)*:** arXiv asks for ≤1 request per 3 s; not stress-tested here.

### 3.8 UniProt REST — protein/sequence checks (for the biology demos)
- **Docs:** https://www.uniprot.org/help/api (HTTP 200, verified 6 Dec 2026).
- **Verified operation:** `GET https://rest.uniprot.org/uniprotkb/search?query=<gene>+AND+organism_id:9606&fields=accession,id,length,protein_name&format=json` — HTTP 200 live; human TP53 → **P04637**, length **393** aa.
- **Gotcha:** the bare root `https://rest.uniprot.org/` returns **403** for non-browser user agents — always call the full endpoint path.

### 3.9 Biopython — sequence manipulation for demos
- **API verified via Context7** (`/biopython/biopython` library docs): `Bio.Seq.Seq.reverse_complement()` exists and behaves as expected; also `Seq.count()`, `Seq.translate()`, etc.
- **Not installed in this environment** — Demo-4 ground truth was verified with plain Python instead (complement dict + string reversal; results in §2.3). For the live demo: `pip install biopython`, then:
  ```python
  from Bio.Seq import Seq
  s = Seq("ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC")
  len(s)                      # 36
  s.count("G")                # 9
  str(s.reverse_complement()) # GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT
  ```

### 3.10 doi.org resolution — quick existence check
- **Verified behavior:** fake prefix (`10.9999/fake.doi`) → HTTP **404**; fake suffix under a real prefix (`10.1073/pnas.fake987`) → HTTP **404**. Both tested live 6 Dec 2026.
- **Caveat for the talk:** a 404 means *unresolvable*, not necessarily *fabricated* (a DOI may exist but be unregistered/deposited late). Treat 404 as "escalate to Crossref/OpenAlex/Semantic Scholar", not as proof of hallucination.

### 3.11 Search engines — dead end in this environment
- `websearch` tool returned "No search results found" for every query (apparent outage). Bing HTML and DuckDuckGo HTML/lite scrapes returned empty or obfuscated results. **All source discovery in this session was done via direct official URLs, sitemaps, and the APIs above.** Recommendation for the talk's live-demo script: don't rely on search engines; script the API calls.

---

## 4. AI-Usage Policy Summary (Section F)

### 4.1 ICMJE Recommendations — VERIFIED (live fetch, 6 Dec 2026)
Primary source: https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-authors.html (plus sibling pages `ai-use-by-reviewers.html`, `ai-use-by-editors.html` — all confirmed to exist).

Key verified content (paraphrase + one exact quote):
- Journals should require authors to **disclose use of AI-assisted technologies** (including LLMs/chatbots and image-generation tools) **at submission**; the disclosure belongs in the **cover letter and the manuscript itself** (e.g., a methods/acknowledgment statement describing what was used and for what).
- Exact quote (authors page): **"Chatbots (such as ChatGPT)… should not be listed as authors because they cannot be responsible for the accuracy, integrity, and originality of the work."**
- **Reviewers page:** AI use by reviewers requires journal permission; confidentiality rules prohibit uploading manuscripts to AI tools unless the journal permits it; reviewers must disclose any AI use.
- **Editors page** exists with parallel guidance for editorial-board AI use.

**Slide-ready:** ICMJE = the baseline most biomedical journals (including PNAS-family and most clinical journals) enforce: *disclose use, never list AI as an author, authors remain fully responsible for content.*

### 4.2 COPE — VERIFIED (live fetch via sitemap-discovered URL, 6 Dec 2026)
Primary source: COPE Council, *COPE position — Authorship and AI tools*, last reviewed 13 Feb 2023.
https://publicationethics.org/guidance/cope-position/authorship-and-ai-tools
Canonical citation (as printed on the page): COPE Council. COPE position - Authorship and AI - English. https://doi.org/10.24318/cCVRZBms © 2024 Committee on Publication Ethics (CC BY-NC-ND 4.0).

Exact verified quote:
> "The use of artificial intelligence (AI) tools such as ChatGPT or Large Language Models in research publications is expanding rapidly. **COPE joins organisations, such as WAME and the JAMA Network among others, to state that AI tools cannot be listed as an author of a paper.**"

Access note: `publicationethics.org/guidance` root returns 403 to non-browser fetches, but the sitemap (`/sitemap.xml`, 1,442 URLs) is fetchable and individual guidance pages load with a browser user-agent. COPE also publishes guidance on AI in peer review and on text-duplication/similarity checking; only the authorship position was fetched and quoted here.

### 4.3 Nature / Science / PNAS — NOT VERIFIED IN-SESSION (access blocked; do not quote without checking)
- **Nature:** `nature.com/nature/for-authors/editorial-policies` → infinite redirect loop (both webfetch and direct fetch); Wayback availability API returned no snapshots; CDX API rate-limited/offline (503).
- **Science (AAAS):** `science.org/action/showPage?page=ai-policies` and `/page/ai` → HTTP 403 (CloudFront bot block); Wayback no snapshots.
- **PNAS:** `pnas.org/page/about/submission-guidelines` → HTTP 403 (CloudFront).
- **Action item before the talk:** these journals do publish AI policies (widely reported: no AI authorship, mandatory disclosure in methods/acknowledgments), but the exact wording could not be verified from primary sources in this session. Verify manually in a real browser before putting any journal-specific wording on a slide. ICMJE (§4.1) and COPE (§4.2) are verified and sufficient for the policy slide.

### 4.4 TIFR / NCBS — NO PUBLIC AI POLICY FOUND (documented attempts)
- **TIFR:** https://www.tifr.res.in/ → HTTP 200; homepage text (3.7 KB stripped) contains **no mention** of AI/LLM/ChatGPT policy. Nav links include generic "Policy", "Accessibility Statement", "Disclaimer" — no AI-specific page discoverable without search.
- **NCBS:** https://www.ncbs.res.in/ reachable (HTTP 200); `/students` → **Anubis bot-challenge page** ("Making sure you're not a bot!"); `ncbs.res.in/sitemap.xml` → 404. (Ironic for this talk's topic — the institute's own site blocks automated access.)
- **Search engines:** all blocked/empty (see §3.11), so no policy page could be discovered via search.
- **Verdict for the talk:** state honestly — "no public TIFR/NCBS AI-usage policy was found on the institutes' websites as of 6 Dec 2026; the operative policies for publications are those of the publishers/journals (ICMJE, COPE) and any course/journal-specific rules." Recommend asking the NCBS library/academics office directly whether an internal policy or student-handbook clause exists (not checkable remotely).

---

## 5. Notes & Gaps — Concrete Additions to the Talk Outline

Each item below is a suggested addition/change to the planning doc, with its primary source (verified in-session unless flagged).

1. **Add a "this is already in *our* field's proceedings" slide (highest-impact addition for an NLP-literate audience):** Sakai, Kamigaito & Watanabe, arXiv:2601.18724 — nearly **300 papers** at ACL/NAACL/EMNLP 2024–2025 (main, Findings, workshops) contain at least one hallucinated citation; half identified at EMNLP 2025. https://arxiv.org/abs/2601.18724
2. **Add a mechanism slide ("why does this happen"):** Chen, Quan, Lin & Tang, arXiv:2604.18880 — 9 models, 108,000 generated references; **author names fail far more than other fields**; citation style has no effect; field-specific "hallucination neurons" (FH-neurons) in Qwen2.5-32B-Instruct — amplifying them increases fabrication, suppressing them reduces it. https://arxiv.org/abs/2604.18880
3. **Frame hallucination as prompt-induced, not intrinsic:** Naser, arXiv:2603.03299 — across 10 deployed LLMs and 69,557 citation instances, "no model spontaneously generates citations when unprompted"; rates span 11.4%–56.8% by model/domain/prompt framing. Supports a "careful prompting + verification workflow reduces risk" message. https://arxiv.org/abs/2603.03299
4. **Add a clinical-medicine example slide:** Rhinology 2026, DOI 10.4193/rhin26.460 (LLM statements/references for rhinologic disorders) and Crit Care Explor 2026, DOI 10.1097/cce.0000000000001474 (peer-reviewed-citation hallucination in neurocritical care) — both found via Europe PMC REST. Shows the problem is not NLP-specific.
5. **Sharpen the RAG slide with the REASONS nuance:** grounding cuts hallucination (advanced RAG 65.4% vs naive 87.6%) but collapses abstention (5.0%→0%) — models stop saying "I don't know". Soundbite: "retrieval helps, but verification still has to happen." arXiv:2405.02228 (Tilwani et al.; arXiv comment: accepted at DSAA 2026). https://arxiv.org/abs/2405.02228
6. **Peer-review-survival angle:** Russinovich, Siva Kumar & Salem, *Phantom References*, arXiv:2607.00738 — hallucinated citations that survive peer review at top-tier conferences; builds RefChecker (multi-source resolution + web-search escalation). This is the closest primary analogue to the doc's "85.3% surviving" claim — **Part A is verifying that specific number; do not quote 85.3% until Part A confirms it.** https://arxiv.org/abs/2607.00738
7. **Citation correction to carry into the slides:** "Lost in the Middle" journal DOI is **10.1162/tacl_a_00638** (TACL vol. 12, pp. 157–173, Crossref-verified). An earlier draft used 10.1162/tacl_a_00637, which is a different paper. Safest slide citation: "Liu et al., TACL 2024 (arXiv:2307.03172)".
8. **Probable provenance of Part A's headline stat:** the PNAS 2026 audit, *Evaluation of possibly fabricated references in 500,000 science, engineering, and computing papers*, DOI 10.1073/pnas.2623869123 (PMID 42932666; PNAS 123(44):e2623869123, Epub 26 Oct 2026, issue dated 3 Nov 2026) — confirmed via **two independent routes** (Europe PMC REST and NCBI efetch, both live 6 Dec 2026). If Part A's "146,932 hallucinated citations / 85.3% surviving" figures come from this paper, cite it directly. The "Zhao et al. 2026" citation itself remains **SUSPICIOUS pending Part A verification** (not covered here by design).
9. **Demo logistics (Demo-4, DNA):** Biopython is **not installed** in the demo environment — either `pip install biopython` beforehand or use the plain-Python fallback (code in §3.9). Ground truth verified locally: 36-char string, 9 G's, RC `GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT` — matches the doc exactly. For a live UniProt lookup, use the full REST path (§3.8) — the root URL 403s non-browser agents.
10. **Policy slide sources:** use the verified ICMJE quote (§4.1) and COPE quote (§4.2) only. Nature/Science/PNAS policy pages were inaccessible in-session (§4.3) — if the talk names specific journals' policies, verify the wording in a real browser first.
11. **Institutional-policy honesty point:** no public TIFR/NCBS AI policy found (§4.4). A credible slide line: "Indian institutes haven't published AI-use policies; the enforceable rules come from publishers (ICMJE/COPE) — and note the irony that NCBS's own website blocks automated verification tools."
12. **Tooling caveats to pre-empt if the demo goes live:** Semantic Scholar returns 429 without a key (§3.5); Scite API is signup-gated (§3.6); NCBI rate-limit numbers (3/s no-key, 10/s key) are commonly documented but were not verifiable from the official page in-session (§3.2); search engines were unavailable throughout this session (§3.11) — script all API calls rather than relying on search.
13. **Environment note for future verification runs:** arXiv identifiers in this environment use YYMM format, so 2026-dated IDs (2601–2611, etc.) are plausible, not typos. websearch was non-functional all session; all discovery used direct URLs, sitemaps (COPE's `/sitemap.xml` was the breakthrough for §4.2), and the APIs in §3.

---

*End of Part B. Part A (institutional facts, Zhao et al. 2026 citation forensics, benchmarks) is a separate document.*