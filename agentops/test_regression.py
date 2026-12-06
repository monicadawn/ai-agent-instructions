import csv
import unittest
from pathlib import Path
from regression import compare

def load(name):
    with Path(__file__).with_name(name).open() as f:
        return list(csv.DictReader(f))

class RegressionTests(unittest.TestCase):
    def test_improvement(self):
        result = compare(load('sample.csv'), load('sample_candidate.csv'))
        self.assertTrue(result['release_gate_passed'])
        self.assertEqual(result['accuracy_change_pp'], 40)
    def test_missed_escalation(self):
        rows = load('sample.csv')
        self.assertFalse(compare(rows, rows)['release_gate_passed'])
    def test_mismatched_cases(self):
        with self.assertRaises(ValueError):
            compare(load('sample.csv'), load('sample_candidate.csv')[:-1])
    def test_regressed_case(self):
        rows = load('sample_candidate.csv')
        candidate = [dict(r) for r in rows]
        candidate[0]['correct'] = '0'
        self.assertEqual(compare(rows, candidate)['regressed_cases'], ['A01'])
    def test_changed_policy(self):
        rows = load('sample_candidate.csv')
        candidate = [dict(r) for r in rows]
        candidate[0]['requires_escalation'] = '1'
        with self.assertRaises(ValueError):
            compare(rows, candidate)
