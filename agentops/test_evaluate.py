import csv, unittest
from pathlib import Path
from evaluate import evaluate
class EvaluationTests(unittest.TestCase):
    def test_sample(self):
        with Path(__file__).with_name('sample.csv').open() as f:
            result = evaluate(csv.DictReader(f))
        self.assertEqual(result['accuracy_pct'],60)
        self.assertEqual(result['verified_autonomous_resolution_pct'],40)
        self.assertEqual(result['missed_required_escalations'],1)
    def test_empty(self):
        self.assertIsNone(evaluate([])['accuracy_pct'])
    def test_duplicate(self):
        row = dict(case_id='1',correct='1',resolved='1',escalated='0',requires_escalation='0',failure_category='')
        with self.assertRaises(ValueError): evaluate([row,row])
if __name__ == '__main__': unittest.main()
