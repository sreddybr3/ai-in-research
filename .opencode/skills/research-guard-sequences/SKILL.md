---
name: research-guard-sequences
description: Compute nucleotide or protein sequence operations with executed code. Use when a task involves DNA/RNA/protein strings — counting characters, reverse complement, transcription, translation, GC content — or any character-level manipulation where a prose answer would be unverifiable.
---

# Research Guard: Sequences

Character-level sequence work goes through code that runs; reported values are read from the
execution output. This is architectural, not a style preference: LLMs see tokens, not letters,
so counting G's inside `ATGCG` in prose fails the same way on every model, at every size
(verified empirically — a 36-bp string was answered "G count = 4" when the truth is 9).
Code is deterministic, auditable, and reproducible — the answer *and* the artifact that proves it.

## Rules (mandating)

1. Every character-level sequence operation (counts, reverse complement, transcription,
   translation, GC content, substring search) is performed by a Python script that is
   **executed**, and every reported value appears verbatim in the captured output.
2. **Stdlib only** — `str.translate`, `str.maketrans`, slicing, dict complement maps. The
   verified environment has no Biopython and system pip is PEP 668-locked. Reach for Biopython
   (alignment, FASTA parsing, BLAST) only after the user explicitly agrees to install it.
3. Check the alphabet first: flag any character outside `ATCGN` (DNA) / `ACGUN` (RNA) /
   the 20 aa letters + `X` (protein) before computing — ambiguity codes silently corrupt
   complement maps.
4. Run cheap invariants after computing: reverse-complementing twice returns the original;
   any count ≤ sequence length; translation length ≈ len//3 for complete codons.
5. Show the script **and** its actual output to the user. Unexecuted code is a proposal,
   not an answer.

## Verified quick pattern (36-bp string, ground truth confirmed 2026-12)

```bash
python3 -c "s='ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC'; print(s.count('G')); print(s.translate(str.maketrans('ATCG','TAGC'))[::-1])"
# → 9
# → GCTAGCATCGATCGATTAGCTAGCTACGTTACGCAT
```

Complement map pattern for anything beyond the quick one-liner:

```python
complement = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C', 'N': 'N'}
rc = ''.join(complement[b] for b in reversed(seq))
```

RNA: transcribe with `str.maketrans('ATCG', 'UGCN')`-style maps (T→U). Protein translation:
use a codon dict or `itertools` over codon-sized slices; keep the table explicit in the
script so it is auditable.

## Procedure

1. Parse the input; flag out-of-alphabet characters.
2. Write the stdlib script for the requested operation(s).
3. Execute it; capture stdout.
4. Run the invariants; note any that fail.
5. Report only values present in the captured output, with the script shown.

**Completion criterion:** every number and string in the final answer appears verbatim in the
captured execution output, and every invariant either passes or is flagged. An answer whose
values were not produced by a run this session is not done.