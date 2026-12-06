# Verified public APIs — endpoints, evidence, quirks

Every command below was run and returned the expected result. **Last re-smoke-tested: 2026-12-07.**
All are free, public, no API keys, plain `curl`. Use `--max-time 10` on every call.

## Endpoint table

| Identifier / task | Service | Command | What to read from the response |
|---|---|---|---|
| DOI exists? what does it resolve to? | Crossref | `curl -s --max-time 10 "https://api.crossref.org/works/<DOI>"` | `.message.title[0]`, `.message["container-title"][0]`, `.message.author`, `.message.published`. HTTP 404 = DOI does not exist. |
| Paper record (biomed preferred) | Europe PMC | `curl -s --max-time 10 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%22<DOI>%22&format=json'` | `hitCount` (0 = not indexed), `resultList.result[0]`: `title`, `authorString`, `journalInfo`, `pmid`, `doi`. |
| Paper record (reliable fallback) | OpenAlex | `curl -s --max-time 10 "https://api.openalex.org/works/doi:<DOI>"` — or by title: `"https://api.openalex.org/works?filter=title.search:<query>&per-page=5"` | `title`, `publication_year`, `authorships`, `primary_location.source.display_name`. Add `&mailto=you@inst.org` for the polite pool. |
| Preprint by ID or topic | arXiv | `curl -s --max-time 10 "https://export.arxiv.org/api/query?id_list=<ID>"` — or topic: `"https://export.arxiv.org/api/query?search_query=all:<terms>&max_results=5"` | Atom XML: `<entry><title>`, `<id>`, `<published>`, `<author><name>`. |
| Protein / gene accession | UniProt | `curl -s --max-time 10 "https://rest.uniprot.org/uniprotkb/<AC>.json"` | `primaryAccession`, `proteinDescription.recommendedName.fullName.value`, `organism`, `geneNames`. |
| Protein structure (PDB) | RCSB | `curl -s --max-time 10 "https://data.rcsb.org/rest/v1/core/entry/<PDB_ID>"` | `audit_author` (deposited authors), `struct.title`, `rcsb_entry_info` (method, resolution). |
| PubMed search / record | NCBI E-utilities | `curl -s --max-time 10 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=<query>&retmax=5"` then `efetch.fcgi?db=pubmed&id=<PMID>&rettype=abstract&retmode=text` | `<Count>`, `<IdList>`; efetch returns the citation + abstract as text. |

## Quirks (learned empirically — do not rediscover on stage or at the bench)

- **Europe PMC is intermittent.** On 2026-12-06 one call returned HTTP 200 with the correct
  record, the next returned 503, the next timed out; on 2026-12-07 two consecutive calls
  timed out at 10 s. Treat it as *preferred-but-flaky*: on any non-200 or timeout,
  fall through to OpenAlex.
- **UniProt bare root 403s.** Always use the full REST path `rest.uniprot.org/uniprotkb/...`;
  `https://www.uniprot.org/` and `https://uniprot.org/` return 403 to curl.
- **Semantic Scholar 429s without an API key.** Do not use it in automated checks; it will
  stall the workflow. OpenAlex covers the same ground.
- **Crossref 404 is definitive** for "DOI does not exist" — but a DOI can exist in Crossref
  and still resolve (via doi.org) to a different paper than claimed. When the *content* claim
  matters (not just existence), also fetch the record and compare title/authors.
- **E-utilities rate limit** is 3 req/s without an API key; fine for single checks, batch
  with `id=1,2,3` lists rather than loops.

## Failure policy (applies to every skill in this family)

When a check fails — timeout, HTTP 4xx/5xx, unparseable response:

1. Retry once (transient failures are common, especially Europe PMC).
2. If it fails again, fall through to the next service in the table for that identifier type.
3. If **all** services for that identifier fail, the item ships under this banner — never
   silently, never dropped:

   > ⚠ UNVERIFIED — <service(s)> unreachable (HTTP <code> / timeout) as of <time>.
   > This identifier comes from model memory, not from a live record. Verify before use:
   > `<the exact command from the table>`.

The verification *status* is part of the answer. An answer without a status for each
identifier is incomplete, whatever the reason.