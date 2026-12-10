import unittest
from pathlib import Path
from audit import audit, normalize

class AuditTests(unittest.TestCase):
    def test_demo(self):
        result = audit(Path(__file__).resolve().parents[1] / 'examples/demo.csv')
        self.assertEqual(result['records'], 4)
        self.assertEqual(result['flagged_records'], 2)
        self.assertIn('duplicate_pair', result['issues'][0]['flags'])
        self.assertIn('missing_target', result['issues'][1]['flags'])
    def test_normalize(self):
        self.assertEqual(normalize('  Ａ  B '), 'a b')
