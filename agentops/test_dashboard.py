import unittest
from dashboard import render
from evaluate import evaluate

class DashboardTests(unittest.TestCase):
    def test_empty(self):
        self.assertIn('N/A', render(evaluate([])))
    def test_escape(self):
        row = dict(case_id='1', correct='0', resolved='0', escalated='0', requires_escalation='0', failure_category='<script>')
        report = render(evaluate([row]))
        self.assertIn('&lt;script&gt;', report)
        self.assertNotIn('<script>', report)
    def test_metrics(self):
        self.assertIn('Missed required escalations', render(evaluate([])))
