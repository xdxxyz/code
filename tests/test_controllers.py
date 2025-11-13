from unittest import TestCase
from src.controllers.transaction_controller import TransactionController
from src.services.transaction_service import TransactionService
from src.models.transaction import Transaction

class TestTransactionController(TestCase):
    def setUp(self):
        self.transaction_service = TransactionService()
        self.controller = TransactionController(self.transaction_service)

    def test_create_transaction(self):
        transaction_data = {
            'amount': 100.0,
            'type': 'income',
            'date': '2023-10-01',
            'description': 'Test income'
        }
        response = self.controller.create_transaction(transaction_data)
        self.assertTrue(response['success'])
        self.assertIsNotNone(response['transaction_id'])

    def test_create_transaction_invalid_data(self):
        transaction_data = {
            'amount': -50.0,
            'type': 'expense',
            'date': '2023-10-01',
            'description': 'Test expense'
        }
        response = self.controller.create_transaction(transaction_data)
        self.assertFalse(response['success'])
        self.assertIn('error', response)

    def test_get_transaction(self):
        transaction_data = {
            'amount': 200.0,
            'type': 'income',
            'date': '2023-10-02',
            'description': 'Test income for retrieval'
        }
        create_response = self.controller.create_transaction(transaction_data)
        transaction_id = create_response['transaction_id']
        
        response = self.controller.get_transaction(transaction_id)
        self.assertTrue(response['success'])
        self.assertEqual(response['transaction']['amount'], 200.0)

    def test_update_transaction(self):
        transaction_data = {
            'amount': 150.0,
            'type': 'expense',
            'date': '2023-10-03',
            'description': 'Test expense for update'
        }
        create_response = self.controller.create_transaction(transaction_data)
        transaction_id = create_response['transaction_id']
        
        updated_data = {
            'amount': 120.0,
            'type': 'expense',
            'date': '2023-10-03',
            'description': 'Updated test expense'
        }
        update_response = self.controller.update_transaction(transaction_id, updated_data)
        self.assertTrue(update_response['success'])

        # Verify the update
        response = self.controller.get_transaction(transaction_id)
        self.assertEqual(response['transaction']['amount'], 120.0)

    def test_delete_transaction(self):
        transaction_data = {
            'amount': 300.0,
            'type': 'income',
            'date': '2023-10-04',
            'description': 'Test income for deletion'
        }
        create_response = self.controller.create_transaction(transaction_data)
        transaction_id = create_response['transaction_id']
        
        delete_response = self.controller.delete_transaction(transaction_id)
        self.assertTrue(delete_response['success'])

        # Verify deletion
        response = self.controller.get_transaction(transaction_id)
        self.assertFalse(response['success'])
        self.assertIn('error', response)

    def test_get_all_transactions(self):
        transaction_data1 = {
            'amount': 50.0,
            'type': 'income',
            'date': '2023-10-05',
            'description': 'First test income'
        }
        transaction_data2 = {
            'amount': 75.0,
            'type': 'expense',
            'date': '2023-10-06',
            'description': 'First test expense'
        }
        self.controller.create_transaction(transaction_data1)
        self.controller.create_transaction(transaction_data2)

        response = self.controller.get_all_transactions()
        self.assertTrue(response['success'])
        self.assertEqual(len(response['transactions']), 2)

    def tearDown(self):
        self.transaction_service.clear_transactions()  # Assuming this method exists for cleanup.