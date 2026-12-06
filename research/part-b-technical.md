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