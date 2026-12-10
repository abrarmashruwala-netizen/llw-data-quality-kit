import unittest
from pathlib import Path

from audit import audit, unexpected_script


class ScriptTest(unittest.TestCase):
    def test_urdu_demo_flags_devanagari_target(self):
        example = Path(__file__).resolve().parents[1] / 'examples' / 'urdu-demo.csv'
        self.assertEqual(
            audit(example)['issues'],
            [{'record': 2, 'flags': ['unexpected_target_script']}],
        )

    def test_unknown_language_and_non_letters_are_skipped(self):
        self.assertFalse(unexpected_script('123 !', 'ur'))
        self.assertFalse(unexpected_script('bonjour', 'fr'))
