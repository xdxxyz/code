import unittest
from src.models.transaction import Transaction
from src.services.transaction_service import TransactionService

class TestTransactionService(unittest.TestCase):

    def setUp(self):
        self.transaction_service = TransactionService()
        self.transaction_data = {
            'record_id': '1',
            'amount': 100.0,
            'type': 'income',
            'date': '2023-10-01',
            'description': 'Salary'
        }
        self.transaction = Transaction(**self.transaction_data)

    def test_create_transaction(self):
        result = self.transaction_service.create_transaction(self.transaction)
        self.assertTrue(result)
        self.assertIn(self.transaction.record_id, self.transaction_service.get_all_transactions())

    def test_update_transaction(self):
        self.transaction_service.create_transaction(self.transaction)
        updated_data = {
            'amount': 150.0,
            'description': 'Updated Salary'
        }
        result = self.transaction_service.update_transaction(self.transaction.record_id, updated_data)
        self.assertTrue(result)
        updated_transaction = self.transaction_service.get_transaction(self.transaction.record_id)
        self.assertEqual(updated_transaction.amount, 150.0)
        self.assertEqual(updated_transaction.description, 'Updated Salary')

    def test_delete_transaction(self):
        self.transaction_service.create_transaction(self.transaction)
        result = self.transaction_service.delete_transaction(self.transaction.record_id)
        self.assertTrue(result)
        self.assertNotIn(self.transaction.record_id, self.transaction_service.get_all_transactions())

    def test_search_transaction(self):
        self.transaction_service.create_transaction(self.transaction)
        results = self.transaction_service.search_transactions(amount=100.0)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].record_id, self.transaction.record_id)

if __name__ == '__main__':
    unittest.main()