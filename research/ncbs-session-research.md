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