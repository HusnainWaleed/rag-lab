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

## Run the retrieval benchmark

```sh
python -m src.benchmark examples/corpus examples/retrieval-cases.json --top-k 3
```

Each labeled query specifies an expected source filename or `null` for expected
abstention. The top-k source hit rate is the fraction of answerable queries
whose expected source appears among the first k chunks. It is `null` when
there are no answerable queries. The abstention rate is the fraction of all
queries for which retrieval returns insufficient evidence.

The command prints aggregate metrics and per-case JSON results to stdout.
It exits with status 1 if any expected source is missed or an abstention
label is violated.

## Next milestone

Add embeddings, retrieval comparison and a model adapter that produces evidence-grounded answers and abstains when support is missing.

## Structure

- `src/`: implementation
- `tests/`: behavior and failure checks
- `examples/`: synthetic demonstration inputs
- `docs/`: design decisions, roadmap and demonstration notes
- `.github/workflows/`: CI

Learning reference: https://www.youtube.com/watch?v=sVcwVQRHIc8

See [demonstration notes](docs/demo.md), [decisions](docs/decisions.md), [roadmap](docs/roadmap.md) and [provenance](CONTRIBUTING.md). Commit and push each tested milestone during active development. Scheduled future work is not configured.
