import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from src.benchmark import evaluate


ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "examples" / "corpus"
CASES = ROOT / "examples" / "retrieval-cases.json"


class BenchmarkTests(unittest.TestCase):
    def test_sample_metrics(self):
        report = evaluate(CORPUS, json.loads(CASES.read_text(encoding="utf-8")), top_k=1)
        self.assertEqual(report["source_hit_rate"], 1.0)
        self.assertEqual(report["abstention_rate"], 0.25)
        self.assertEqual(report["missed_cases"], 0)
        self.assertTrue(all(case["passed"] for case in report["results"]))

    def test_wrong_source_and_unexpected_evidence_fail_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            cases = Path(directory) / "cases.json"
            cases.write_text(json.dumps([
                {"query": "chlorophyll", "expected_source": "recovery.md"},
                {"query": "registry credentials", "expected_source": None},
            ]), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-m", "src.benchmark", str(CORPUS), str(cases)],
                cwd=ROOT, capture_output=True, text=True, check=False,
            )

        self.assertEqual(result.returncode, 1, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["missed_cases"], 2)
        self.assertEqual(report["source_hit_rate"], 0.0)
        self.assertEqual(report["abstention_rate"], 0.5)

    def test_no_answerable_cases_has_no_source_hit_rate(self):
        report = evaluate(CORPUS, [{"query": "chlorophyll", "expected_source": None}])
        self.assertIsNone(report["source_hit_rate"])
        self.assertEqual(report["abstention_rate"], 1.0)
