import unittest
from evidence_ledger import Ledger, verify


class LedgerTests(unittest.TestCase):
    def test_empty(self):
        self.assertTrue(verify([]))

    def test_chain(self):
        ledger = Ledger()
        ledger.append({'action': 'review'})
        ledger.append({'action': 'approve'})
        records = ledger.export()
        self.assertTrue(verify(records))
        self.assertEqual(records[1]['previous'], records[0]['hash'])

    def test_modified_event(self):
        ledger = Ledger()
        ledger.append({'action': 'review'})
        records = ledger.export()
        records[0]['event']['action'] = 'changed'
        self.assertFalse(verify(records))
        self.assertTrue(verify(ledger.export()))

    def test_reorder(self):
        ledger = Ledger()
        ledger.append('first')
        ledger.append('second')
        self.assertFalse(verify(list(reversed(ledger.export()))))

    def test_detach_input(self):
        ledger = Ledger()
        event = {'items': [1]}
        ledger.append(event)
        event['items'].append(2)
        self.assertEqual(ledger.export()[0]['event']['items'], [1])

    def test_malformed(self):
        self.assertFalse(verify([{}]))
        self.assertFalse(verify([None]))


if __name__ == '__main__':
    unittest.main()
