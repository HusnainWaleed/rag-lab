# RAG Lab

Personal learning lab by Husnain Waleed.

## Current milestone

Lexical paragraph retrieval with source filename and one-based chunk citations, stable ranking and no-overlap abstention. No embeddings or generative model are implemented yet. A matching word does not prove the evidence answers the question.

## Run the demonstration

Python 3.12+. Run from this repository's root. No API key is required.

```sh
python -m venv .venv
# Windows PowerShell: .venv/Scripts/Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m unittest discover -s tests -v
python -m src.retrieve examples/corpus "restore inventory backup"
```

## Next milestone

Add a labeled retrieval dataset, embeddings, retrieval comparison and a model adapter that produces evidence-grounded answers and abstains when support is missing.

## Structure

- `src/`: implementation
- `tests/`: behavior and failure checks
- `examples/`: synthetic demonstration inputs
- `docs/`: design decisions, roadmap and demonstration notes
- `.github/workflows/`: CI

Learning reference: https://www.youtube.com/watch?v=sVcwVQRHIc8

See [demonstration notes](docs/demo.md), [decisions](docs/decisions.md), [roadmap](docs/roadmap.md) and [provenance](CONTRIBUTING.md). Commit and push each tested milestone during active development. Scheduled future work is not configured.
