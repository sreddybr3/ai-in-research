---
name: research-guard-grounding
description: Ground literature and domain claims in live search results. Use when answering questions about papers, authors, findings, or scientific facts — query Europe PMC, OpenAlex, or arXiv first and state only what returned records support; abstain explicitly when nothing is found.
---

# Research Guard: Grounding

Claims about the literature are backed by records retrieved live, or the answer abstains in
writing. Grounding shrinks fabrication but does not erase it — advanced RAG cuts citation
hallucination from 87.6% to 65.4% while collapsing honest abstention from 5.0% to 0%
(arXiv:2405.02228) — so the procedure, not the model's training, carries the guarantee.

## Rules (mandating)

1. **Search before answering.** Any question about a paper, author, finding, or domain fact
   starts with a live query, using the endpoints in `references/verified-apis.md` (shipped
   alongside this skill):
   - Biomedical literature → Europe PMC first; on any non-200 or timeout, OpenAlex
     (Europe PMC is intermittently flaky — this fall-through is expected, not exceptional).
   - Preprints / CS-methods papers → arXiv.
   - Cross-service confirmation for anything load-bearing → OpenAlex.
2. Every factual claim in the answer traces to a returned record. Cite inline: record ID +
   title + year (e.g., "PMID 43137842, *Title*, 2026").
3. **Cross-check before citing.** Match title + authors + venue against the record; the first
   hit is not automatically the right hit. On mismatch, say so and use the record's version.
4. When no record supports a claim, use the abstention template — verbatim in structure:

   > I could not verify "<claim>" against live sources. I queried <service> for
   > "<query>" and got <hitCount / error>. I will not fill this gap from memory.
   > You could try: <suggested query, venue, or database>.

   Abstention is the output of a failed verification step — state the query that failed, so
   the user can rerun it.
5. Semantic Scholar is skipped entirely (429s without a key — see the quirks list in
   `references/verified-apis.md`).

## Procedure

1. Classify the question: literature claim, domain fact, or neither. Only the first two
   require grounding; pure reasoning/code tasks proceed normally.
2. Run the query chain for each claim that needs support.
3. Cross-check each returned record against the claim (rule 3).
4. Compose the answer from record-backed claims only; every unsupported claim becomes an
   abstention block.

**Completion criterion:** every factual claim in the final answer either carries a record
anchor (ID + title + year from a query run this session) or appears inside the abstention
template. A claim sourced from memory with no anchor and no abstention means the answer is
not done.