import unittest
from assign import assign

class AssignmentTests(unittest.TestCase):
    def setUp(self):
        self.ticket = dict(category='email', queue='it-support')
        self.roster = [dict(id='a', available=True, queues=['it-support'], skills=['email'], open_tickets=2, capacity=4), dict(id='b', available=True, queues=['it-support'], skills=['email'], open_tickets=1, capacity=4)]
    def test_balance(self):
        self.assertEqual(assign(self.ticket,self.roster)['owner'],'b')
    def test_unavailable(self):
        self.roster[1]['available'] = False
        self.assertEqual(assign(self.ticket,self.roster)['owner'],'a')
    def test_security_boundary(self):
        self.ticket['queue'] = 'security'
        self.assertIsNone(assign(self.ticket,self.roster)['owner'])
    def test_preserve(self):
        self.ticket['assigned_to'] = 'existing'
        self.assertEqual(assign(self.ticket,self.roster)['owner'],'existing')
    def test_full(self):
        for tech in self.roster: tech['open_tickets'] = tech['capacity']
        self.assertIsNone(assign(self.ticket,self.roster)['owner'])
