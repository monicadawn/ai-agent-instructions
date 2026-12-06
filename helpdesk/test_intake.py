import unittest
from intake import route

class IntakeTests(unittest.TestCase):
    def setUp(self):
        self.data = dict(request_id='demo', summary='Outlook issue', category='email', impact='individual', work_blocked=False)
    def test_preview(self):
        result = route(self.data)
        self.assertEqual(result['priority'], 'P3')
        self.assertIsNone(result['ticket_id'])
    def test_security(self):
        self.data['category'] = 'security'
        result = route(self.data)
        self.assertEqual(result['priority'], 'P1')
        self.assertTrue(result['human_review_required'])
    def test_outage(self):
        self.data.update(impact='organization', work_blocked=True)
        self.assertEqual(route(self.data)['priority'], 'P1')
    def test_invalid_boolean(self):
        self.data['work_blocked'] = 'false'
        with self.assertRaises(ValueError): route(self.data)
    def test_access(self):
        self.data['category'] = 'access'
        self.assertTrue(route(self.data)['human_review_required'])
