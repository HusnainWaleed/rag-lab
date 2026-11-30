"""Evaluate source retrieval and abstention against labeled queries."""

import argparse
import json
from pathlib import Path

from src.retrieve import retrieve


def evaluate(directory, cases, top_k=3):
    if not cases or top_k < 1:
        raise ValueError("Use at least one case and positive top_k")
    results = []
    for case in cases:
        query = case["query"]
        expected = case["expected_source"]
        response = retrieve(directory, query, top_k)
        sources = [citation["source"] for citation in response["citations"]]
        abstained = response["status"] == "insufficient_evidence"
        results.append({
            "query": query,
            "expected_source": expected,
            "retrieved_sources": sources,
            "abstained": abstained,
            "passed": abstained if expected is None else expected in sources,
        })

    answerable = [result for result in results if result["expected_source"] is not None]
    misses = sum(not result["passed"] for result in results)
    return {
        "top_k": top_k,
        "case_count": len(results),
        "missed_cases": misses,
        "source_hit_rate": (
            sum(result["passed"] for result in answerable) / len(answerable)
            if answerable else None
        ),
        "abstention_rate": sum(result["abstained"] for result in results) / len(results),
        "results": results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("cases", type=Path)
    parser.add_argument("--top-k", type=int, default=3)
    args = parser.parse_args()
    try:
        cases = json.loads(args.cases.read_text(encoding="utf-8"))
        report = evaluate(args.directory, cases, args.top_k)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return int(report["missed_cases"] > 0)


if __name__ == "__main__":
    raise SystemExit(main())
