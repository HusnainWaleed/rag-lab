import tempfile
import unittest
from pathlib import Path
from src.retrieve import retrieve


class RetrievalTests(unittest.TestCase):
    def test_citation_points_to_actual_evidence(self):
        result = retrieve('examples/corpus', 'restore inventory backup', 1)
        hit = result['citations'][0]
        self.assertEqual(hit['source'], 'recovery.md')
        source = Path('examples/corpus', hit['source']).read_text().split('\n\n')
        self.assertEqual(hit['text'], source[hit['chunk'] - 1].strip())

    def test_unknown_abstains(self):
        self.assertEqual(retrieve('examples/corpus', 'zebras')['status'], 'insufficient_evidence')
        self.assertEqual(retrieve('examples/corpus', '!!!')['citations'], [])

    def test_stable_order_and_invalid_input(self):
        self.assertEqual(retrieve('examples/corpus', 'failure'), retrieve('examples/corpus', 'failure'))
        with self.assertRaises(ValueError):
            retrieve('examples/corpus', '')
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                retrieve(folder, 'test')
