import unittest
from src.models.debt import Debt
from src.services.debt_service import DebtService

class TestDebt(unittest.TestCase):

    def setUp(self):
        self.debt_service = DebtService()
        self.debt = Debt(debt_id="1", principal=1000.0, interest_rate=0.05, due_date="2023-12-31", debt_type="Personal Loan")

    def test_calculate_interest(self):
        expected_interest = 50.0  # 1000 * 0.05
        self.assertEqual(self.debt.calculate_interest(), expected_interest)

    def test_get_total_amount(self):
        expected_total = 1050.0  # 1000 + 50
        self.assertEqual(self.debt.get_total_amount(), expected_total)

    def test_is_overdue(self):
        self.debt.due_date = "2022-01-01"  # Set a past due date
        self.assertTrue(self.debt.is_overdue())

    def test_create_debt(self):
        result = self.debt_service.create_debt(self.debt)
        self.assertTrue(result)

    def test_update_debt(self):
        self.debt.principal = 1200.0
        result = self.debt_service.update_debt(self.debt)
        self.assertTrue(result)

    def test_delete_debt(self):
        result = self.debt_service.delete_debt(self.debt.debt_id)
        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()