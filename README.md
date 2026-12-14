# ContextVault

Long-context document intelligence built with SubQ Savant.

ContextVault ingests an entire document set in one pass — contracts, manuals, research papers, codebases — and answers questions with cited excerpts instead of chunked retrieval. It is designed for Savant's long context: no embedding index, no chunk boundaries, no lost cross-references.

## How Savant is used

- `src/contextvault.py` calls the Savant chat API with the full corpus in a single request.
- The system prompt requires verbatim citations for every claim.
- A local extractive fallback runs without an API key so the demo is reproducible offline; it is clearly labeled in output.

## Run

```bash
python3 src/contextvault.py demo
SUBQ_API_KEY=... python3 src/contextvault.py ask docs/sample.txt "What are the deadlines?"
python3 -m pytest tests -q
```

## Category

Document Intelligence — Contextmaxxing Competition.
