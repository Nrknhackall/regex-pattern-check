import json
import subprocess
import sys
import unittest
from pathlib import Path
from regex_pattern_check import check_patterns

ROOT = Path(__file__).resolve().parents[1]

class RegexPatternTests(unittest.TestCase):
    def test_valid_multiple_patterns_group_metadata(self):
        r = check_patterns([r'\d+', r'(?P<name>[a-z]+)(\d*)'])
        self.assertEqual([(p.valid, p.group_count, p.named_group_count) for p in r.patterns], [(True,0,0),(True,2,1)])

    def test_unmatched_delimiter_invalid(self):
        result = check_patterns(['(']).patterns[0]
        self.assertFalse(result.valid)
        self.assertEqual(result.issue, 'invalid_pattern')
        self.assertIsNotNone(result.error_position)

    def test_duplicate_named_group_invalid(self):
        self.assertFalse(check_patterns(['(?P<x>a)(?P<x>b)']).patterns[0].valid)

    def test_unknown_escape_invalid(self):
        self.assertFalse(check_patterns([r'\q']).patterns[0].valid)

    def test_flags_enable_pattern_syntax(self):
        import re
        self.assertTrue(check_patterns(['a # comment\nb'], re.VERBOSE).patterns[0].valid)

    def test_empty_pattern_is_valid(self):
        self.assertTrue(check_patterns(['']).patterns[0].valid)

    def test_diagnostics_do_not_echo_pattern(self):
        r = check_patterns(['PRIVATE-PATTERN('])
        self.assertNotIn('PRIVATE-PATTERN', json.dumps(r.__dict__, default=lambda x: x.__dict__))

    def test_cli_exit_codes_and_flags(self):
        good = subprocess.run([sys.executable, str(ROOT / 'regex_pattern_check.py'), '--ignore-case', 'abc'], capture_output=True, text=True, errors='replace')
        bad = subprocess.run([sys.executable, str(ROOT / 'regex_pattern_check.py'), '('], capture_output=True, text=True, errors='replace')
        self.assertEqual((good.returncode, bad.returncode), (0, 1))

if __name__ == '__main__':
    unittest.main()
