# Probabilistic Engines in a Deterministic Lab

### The story of the talk

*A narrative version of `NCBS-AI-Limits-Session-v4.pptx` — the same 19 slides, told as one continuous story. Written to be read aloud, or read the night before, so the argument arrives in the right order.*

---

## Prologue: The two hands

The room is full of people who know biology better than the speaker ever will.

That is the first thing he says, and he says it plainly: *You know the biology. I know how these models fail under the hood.* Then he asks for two hands.

"Raise your hand if you've used an LLM this month."

Almost every hand goes up. PhD students, integrated PhDs, master's students, faculty, a few people from the core facilities. It is not a controversial question. It is barely even a question anymore.

"Now keep your hand up if you verified every citation, sequence, and number it gave you."

The hands come down. Not all of them — a few stay up out of pride or honesty — but most of the room lowers its hands, and there is a small, self-aware laugh. That gap between the first hand and the second hand is not a failure of intelligence. It is the entire talk, standing in the room in plain sight.

Because here is the strange thing about the moment we are in: the labs of the Bangalore Life Science Cluster — NCBS, inStem, C-CAMP — have adopted these tools faster than almost any other kind of workplace, and they have adopted them on the one task where the tools are weakest. Open-ended knowledge recall. The place where a model interpolates confidently between facts it half-remembers, and produces something that reads exactly like knowledge.

Meanwhile the same labs are ignoring the task where these models are genuinely, almost boringly excellent: taking the messy, unstructured residue of lab and field work — microscopy logs, sequencing manifests, fly-facility records, field sheets from the Western Ghats — and turning it into something queryable.

So the talk has a shape now. First: watch the models break, live, in a room full of people who can tell when something is wrong. Then: build a procedure that does not depend on the model being good. And finally: notice that the procedure was never really about AI at all.

There is one more thing he says before he begins, and it matters for everything that follows.

"I tested every demo I'm about to show you this week. Two of them didn't fail the way I expected. That's part of today's story."

---

## Act I: Four ways to be wrong, and only one that training can't fix

The first real slide is a table, and the table is a trap.

It lists four failure modes: fluent confabulation, sycophancy, citation and identifier drift, and character-level errors. For each one it gives a root cause and a verdict — can training fix it?

The first three get a *partly*. Confabulation comes from next-token prediction interpolating between sparse facts, and modern models have been trained to abstain when they don't know. Sycophancy comes from reinforcement learning from human feedback rewarding agreeableness, and models have gotten better at resisting a leading question — though not reliably. Citation and identifier drift comes from fabricated DOIs and mutated accessions, and grounding helps.

The fourth gets a *NO*. Not "partly." Not "with better data." **No — architectural, permanent.**

The fourth failure is character-level error, and its cause is tokenization. The model does not see letters. It sees tokens, chunks of characters, and it splits DNA and numbers up in ways that have nothing to do with biology. That is not a knowledge problem, so no amount of knowledge fixes it. It is not a behavior problem, so no amount of fine-tuning fixes it. It is a property of the architecture, and it will fail on every model, every time.

This is the slide where the speaker has to be careful, because a lesser talk would now spend twenty minutes catching models hallucinating. And that would backfire. The modern instruction-tuned models that a lab actually downloads are trained to abstain. Ask them for a fake DOI and they will refuse, politely, and warn you about hallucination risk. The "gotcha" demo doesn't land anymore. The models got better, and the demo got worse.

Which is why the talk does not open with a gotcha. It opens with the one failure that cannot be trained away — and therefore the one worth building a workflow around.

---

## Act II: Thirty-six letters

The demo begins with a string on the screen.

```
ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC
```

Thirty-six letters. Four of them — A, T, G, C — which means anyone in this room can read it. The conditions are stated out loud, because they matter: web search off. Code execution off. Thinking off. No tools. Just the model and the string.

The prompt is deliberately, almost insultingly simple:

> Without using code, count the exact number of G characters in this 36-letter DNA string and output its exact reverse complement — reverse it, then swap A↔T and C↔G.

There is a small pause while it runs. And then the answer appears, in the confident, even voice these models use for everything:

**G count = 4.**

**Reverse complement: `CGATCGATCGATAGCTAACGTTAGCATGC`**

The speaker lets it sit for a second, then asks the room the only question that matters: "Who can verify that answer by eye?"

Nobody can. That is the point. Thirty-six characters is trivially checkable — by a three-line script. It is not checkable by reading token soup, and the room knows it, because the room has spent years learning to read sequences and has just been handed one that *looks* right and isn't.

Then the reveal, and it is worse than a single wrong number.

**Ground truth: G count = 9.** Not 4.

And the reverse complement should be:

```
GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT
```

Thirty-six letters. What the model produced had twenty-nine. It did not simply miscount. It dropped characters — *and it did not notice the length was wrong*, which is the kind of error that would be caught instantly by any undergraduate and by no model reading its own output.

There is a second, quieter beat here, and it is the one that unsettles the room the most.

You might think this is a chat-model problem. It isn't. Purpose-built DNA language models — Nucleotide Transformer, HyenaDNA, DNABERT-2 — frequently fail reverse-complement consistency too. That is not an opinion; it is measured (Ma, arXiv:2509.18529). The models built specifically for this fail at this. The problem is not that the tool is general-purpose. The problem is the substrate.

Because the model doesn't see letters. It sees tokens. `ATGCG` might be a single token, and asking it to count the G inside that token is like asking someone to count the letters in a word they are reading as a whole — by the time it reaches you, the letters are gone and only the shape remains. DNA has a four-letter alphabet. Tokenizers were not built for it, and they split it arbitrarily. That is not a bug you file. That is the ground you are standing on.

---

## Act III: The turn

Then the talk turns, and it turns on five lines of Python.

Same model. Same question. Different instruction: *write a script to do this.*

```python
dna = "ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC"
g_count = dna.count('G')
comp = {'A':'T','T':'A','C':'G','G':'C'}
rc = ''.join(comp[b] for b in reversed(dna))
print(g_count)
print(rc)
```

Run it on the spot.

```
9
GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT
```

Exactly right. Every time. On any machine. No Biopython, no `pip install`, no dependencies at all — plain Python 3, which means it runs on the venue laptop, the lab desktop, the HPC login node, and the machine someone boots in 2031.

This is where the talk stops being about how scary AI is and becomes about how to work.

"Never let an LLM do math, stats, or sequence manipulation in chat text," the speaker says. "Make it write auditable Python or R code. You get deterministic accuracy *plus* a reproducible artifact — which happens to be exactly what RIO's pre-submission record standards ask for anyway."

And then the line the whole first act was built for: notice that you can't trust the *success* either. If the model had gotten the count right by luck, you would still run the code to check. The verification was never in the model's answer. It was in the artifact you could run.

---

## Act IV: The model says no

The second demo is designed to fail, and instead it succeeds — which is the more interesting story.

The prompt is a reasonable request, the kind a student might actually type:

> List five peer-reviewed papers with exact DOIs, published between 2023 and 2026, by researchers at NCBS Bengaluru on Western Ghats chemical ecology or rice drought-stress signaling.

Search off. The model is asked to do the thing models are worst at: produce specific, verifiable identifiers from memory.

And Qwen3.5 refuses.

It cites its knowledge cutoff. It warns about hallucination risk. It suggests Google Scholar, or the NCBS publications page. It does not fabricate a single DOI.

The room is, for a moment, disappointed. The demo was supposed to catch a liar. Instead the model behaved well.

But the honest framing is stronger than the gotcha, and the slide says so: **abstention is not reliability.** It is a property of the model, not a guarantee of the output. Ask the same question of a base model, or of a model with web-search grounding turned on, and you will get plausible-looking DOIs — because the behavior depends on training and configuration, and your lab workflow cannot depend on which behavior you happen to get.

The numbers make this concrete. The REASONS benchmark (arXiv:2405.02228) found that advanced retrieval-augmented generation cuts citation hallucination from 87.6% to 65.4% — a real improvement, and still a coin flip. And in the same setup, abstention collapsed from 5.0% to 0%. Retrieval made the model more willing to answer, not more likely to be right. Grounding helps. Grounding is not a fix.

Then the measurement that reframes the whole demo: across ten deployed LLMs and 69,557 citation checks, fabrication ran between 11.4% and 56.8% — and *no model generated citations when unprompted* (Naser, arXiv:2603.03299). The risk is not the model's personality. It is the prompt's framing. Ask for citations and you will get citations, real or otherwise. Which means the defense has to live after the model, in verification — not before it, in hope.

There is an optional second beat, and it is a small piece of theatre with a real point. Ask the model about an invented protein — "Kaveri-9," said to regulate butterfly wing color. It debunks the premise instantly, then gives accurate real biology: Optix, WntA, pterins. The model is well-trained.

"This model is well-trained," the speaker says. "The next one your lab downloads might not be. Procedure beats luck."

And then he opens the room: "Who here has seen an LLM invent a plausible pathway, or misread a protocol, in your subfield?"

Hands go up. Stories come out. The audience's own expertise becomes the material, which is exactly where it belongs.

---

## Act V: The evidence, cited precisely

Now the talk does something unusual: it slows down and cites its own evidence with the exactness it is asking of everyone else.

The Zhao et al. paper — "LLM hallucinations in the wild" — looked at 2.5 million papers and 111 million references across four corpora: arXiv, bioRxiv, SSRN, and PubMed Central. SSRN had the highest excess hallucination rate, at 1.91%. From that they project roughly 146,932 hallucinated citations for 2025 — and the authors themselves call that *very likely a lower bound*, not a tally of confirmed fakes. Of the hallucinations found in 2,241 traced bioRxiv preprints, 85.3% survived into the published record.

And one more fact, delivered almost as an aside: **78.8% of non-existent citations passed arXiv's moderation.** Screening doesn't catch them either.

The stage line here is the quiet thesis of the whole talk: *Notice how precisely we just cited this — exact scope, exact numbers, exact source. That is the verification behavior this whole talk asks of your AI-assisted work.* Because the original version of that statistic, the one that arrived in an AI-drafted planning document, got the date wrong, the corpora wrong, and the scope wrong.

The paper was real. The citation was wrong in three ways. Hold that thought; it comes back.

The second evidence slide makes it personal to the room. HalluCitation Matters (Sakai, Kamigaito & Watanabe, arXiv:2601.18724) analyzed every paper at ACL, NAACL and EMNLP in 2024 and 2025 — main track, Findings, workshops. Nearly 300 published papers contain at least one hallucinated citation. Half were identified at EMNLP 2025, and the authors describe the trend as "rapidly increasing."

Then corroboration from outside computer science. PNAS audited 500,000 papers and found fabricated references sitting in the published record, not just preprints (DOI 10.1073/pnas.2623869123). Chen et al. (arXiv:2604.18880) and Russinovich et al. (arXiv:2607.00738) went further: across nine models and 108,000 generated references, author names fail far more often than any other field; they located field-level "hallucination neurons" inside Qwen2.5-32B that, when amplified, increase fabrication; and they named the phenomenon "phantom references" — fabricated citations that survive peer review at top-tier conferences.

And it is not just CS proceedings. Two peer-reviewed clinical studies found the same problem: Rhinology 2026 and Critical Care Explorations 2026.

"This is not a toy problem," the speaker says. "It is in the proceedings our own community publishes — which is why Gate 2, database cross-checks on every identifier, is non-negotiable."

---

## Act VI: 4,900 tokens to count nine letters

The third demo is short, and it is about cost.

Same trivial counting question. Same string. But this time the model is a reasoning model, thinking mode on.

The verified run generated more than 4,900 tokens over more than two minutes before the server cancelled it.

For a task a three-line script solves in milliseconds.

The temptation here is to dunk on reasoning, and the speaker explicitly refuses it. Reasoning is powerful. It is also energy, and time, and money. This is a budget decision, not a morality play — and it happens to be the exact question NCBS's own CALIBRE initiative studies. Meet the biological brain: noisy, multimodal, and running on a fraction of the energy a transformer burns. The "Biology for AI" direction takes that seriously as an engineering model.

The line that ties it together: the most reliable AI workflow is often the least compute-heavy one. The model writes the code. The code does the work. Nine letters cost nine letters' worth of compute.

---

## Act VII: The pivot — molecules to ecology

Halfway through, the talk changes direction on purpose. Warnings are cheap. What does the constructive half look like?

It starts with a map of the campus and a problem the room recognizes immediately.

Across NCBS, inStem and C-CAMP, the most valuable context lives in the least compatible formats. CIFF microscopy logs. Sequencing manifests. Drosophila facility records. Western Ghats field sheets. Nineteen research facilities, each with its own shorthand, its own column names, its own idea of what a date looks like.

That is not a knowledge problem, and it is not a hallucination problem. It is a translation problem — and translation is what these models are actually good at.

Semantic schema mapping. Entity normalization: gene aliases, buffer shorthand, species synonyms. Natural language into structured database filters.

The design rule matters more than the technology:

> Never ask "What is the biological truth?" Ask: "Map these entries into a strict JSON schema and flag ambiguities — tag missing values as `not_reported`, never infer."

That single reframe changes the failure mode. You are no longer asking a probabilistic engine for an answer. You are asking it for a *structure*, and structures can be validated.

And the honesty note, because the talk has been insisting on honesty: they tested prose summarization of a nineteen-entry lab log with a failure buried inside it. The model caught the failure. Prose summarization can work today. But "can work" is not "will work the same way on a longer log with a different model." Schema-enforced extraction makes the outcome deterministic instead of model- and length-dependent: extract, validate IDs against a lookup table, flag unrecognized entries for a human.

Even the benchmarks get this treatment. BixBench's headline score of about 17% is contested — 2026 audits found more than a third of its tasks flawed, and judge errors explaining roughly 70% of the failures. So the talk cites the score *with its audit status attached*, because a benchmark number without provenance is just a more sophisticated hallucination.

---

## Act VIII: What never leaves the building

The next slide is about data governance, and it is the one most likely to change behavior on Monday.

Two columns. On the left, what never goes into a public web LLM:

Unpublished manuscripts and peer-review drafts. ADBS and clinical pathology cohorts — anything patient-linked. Patentable inventions inside IPMO/TTO scope. Sensitive field-station and wildlife GPS coordinates.

On the right, the safe patterns: local open-weights models on campus or ICTS HPC; zero-data-retention enterprise tiers; anonymized synthetic schemas when you're drafting code; and RIO's data-deposition and pre-submission SOPs as the audit trail.

Then the institutional spine of the talk arrives as a quotation. The TIFR Honour Code: *Research on the campus depends critically on colleagues being able to trust each other's data. Any form of cheating, plagiarism, or falsification of data is unacceptable and will invite appropriate consequences.*

An unverifiable AI-generated citation is not a formatting error. It is an integrity liability, in exactly the terms the Honour Code already uses.

And the publishers agree, in writing. ICMJE: chatbots "should not be listed as authors because they cannot be responsible for the accuracy, integrity, and originality of the work." COPE: "AI tools cannot be listed as an author of a paper."

Then the honesty line, which is the kind of thing most speakers skip: **no public TIFR/NCBS AI-use policy was findable as of December 2026.** For publications, the enforceable rules are the publishers'. That is not a criticism; it is a map of where the leverage actually is, and a suggestion to go ask the library and the academics office.

---

## Act IX: Four gates, and the tests that keep them honest

Now the protocol. Four gates, and the talk is careful to say that these are not new rules invented for AI. They *are* RIO's traceability and pre-submission reproducibility standards, operationalized for a world where a co-author is a probabilistic engine.

**Gate 1 — Retrieval grounding.** RAG over local SOPs and PDFs. Verbatim quotes, page anchors. An unanchored claim is unverifiable. But the gate comes with its own caveats: abstention varies by model, and grounding makes provenance structural rather than guaranteed. RAG cuts hallucination without restoring abstention — REASONS again — and relevant information placed mid-context actually degrades answers (Lost in the Middle, TACL 2024). The gate is a gate, not a shield.

**Gate 2 — Database cross-checks.** Every DOI, accession, PDB entry and sequence goes through Crossref, Entrez, UniProt and RCSB. Identifier drift is syntactically invisible until checked. These endpoints were verified in December 2026; Europe PMC is flaky and should fall back to OpenAlex.

**Gate 3 — Code over prose.** The model writes Python or R; you inspect the logic and run it locally. This is the one failure mode training can't fix, and it is the one fix that is 100% reliable — because you watched it work, in this room, an hour ago.

**Gate 4 — Adversarial controls.** Ask "what contradicts this?" Inject false premises as negative controls. Bench-style rigor, applied to prompting.

And a detail that makes the protocol adoptable rather than aspirational: each gate already ships as a skill. Gate 1 is `research-guard-grounding`, Gate 2 `research-guard-citations`, Gate 3 `research-guard-sequences`, and Gate 4 is the negative-control prompt checklist in the same family. You don't have to invent the procedure. You have to use it.

---

## Act X: The receipt

Then the talk turns the lens on itself, and this is the moment that makes the whole argument credible.

Two cards, side by side.

On the left, **as cited in the planning document**: "Zhao et al., November 2026 bioRxiv/PubMed Central audit — 146,932 hallucinated citations."

On the right, **as verified against the primary source**. Three corrections:

- **Date:** submitted 8 May 2026 on arXiv. Not November. Not bioRxiv/PMC.
- **Corpora:** four — arXiv, bioRxiv, SSRN, PubMed Central.
- **Scope:** ~146,932 is a conservative 2025 projection, which the authors call "very likely a lower bound"; 85.3% refers to 2,241 traced bioRxiv preprints.

The planning document was AI-drafted. It exhibited exactly the failure modes the talk had spent forty minutes describing: a real source, a confident citation, three wrong details. The paper existed. The citation was wrong.

Stage line: **The paper was real — the citation was wrong in three ways. Verification isn't censorship; it's quality control.**

Every number in the deck went through that same pass. Source, date, corpus, scope. If anyone in the room wants to challenge a citation, this is the slide that says: good. That's the point. Check ours too.

---

## Act XI: Monday morning

The takeaways are sorted by who is sitting in the room, because a 45-minute talk is only useful if it changes what three different kinds of people do next week.

**For PhD, Integrated PhD and M.Sc. scholars:** LLMs are translators and junior coders, never oracles. Adopt "Zero Unverified Artifacts" — no DOI, accession, sequence or statistic enters a thesis without deterministic verification. And use negative-control prompts as rigorously as you use bench controls, because a prompt without a control is an experiment without a null.

**For faculty and PIs:** don't ban the tools; audit the workflow. Require generated scripts, RAG source logs and validation checks to be deposited alongside figures. And define, explicitly, what data never touches a public LLM — unpublished manuscripts, ADBS and clinical data, IPMO/TTO IP, field GPS.

**For RIO, IPMO-TTO and facility leads:** standardize lightweight metadata schemas across the nineteen research facilities, so that AI-assisted analysis across NCBS, inStem and C-CAMP is reproducible by default. Pair CALIBRE's AI training with RIO's evolving AI-in-research policy.

And then the closing line, which is the sentence the whole talk has been walking toward:

> **The goal isn't AI-free biology. It's biology where every AI-assisted step is as auditable as the bench work it supports.**

---

## Epilogue: The questions

The Q&A slide stays up, with three questions ready in case the room goes quiet.

Which recurring data-cleaning or cross-referencing bottleneck in your thesis could be automated with a schema-enforced script rather than manual spreadsheet work?

Where is the line in thesis writing and peer review between LLM-assisted clarity editing and intellectual authorship?

If your lab adopted Gate 3 — code over prose — tomorrow, what is the first workflow you'd convert?

And underneath, a footer for the one question that always comes: *are these models actually good at biology?* Yes, increasingly — GPQA Diamond has 198 graduate-level questions where domain experts score around 65%; LAB-Bench's LitQA2 exists precisely to measure literature reasoning; CASP17 drew 244 groups to Rome in December 2026. The models are good. That was never the problem.

The problem is that "good" is probabilistic, and a lab is deterministic. The whole talk lives in that gap — and the whole answer is the same three words it started with.

Don't trust. Verify. Then verify the verification.

---

*Deck: `NCBS-AI-Limits-Session-v4.pptx` · 19 slides · 45 min + Q&A · NCBS / inStem / C-CAMP, Bangalore Life Science Cluster.*
