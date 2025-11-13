import unittest
from src.models.user import User
from src.models.transaction import Transaction
from src.models.tag import Tag
from src.models.template import Template
from src.models.debt import Debt
from src.models.report import ReportGenerator
from src.services.auth_service import AuthService
from src.services.transaction_service import TransactionService
from src.services.template_service import TemplateService
from src.services.debt_service import DebtService
from src.services.report_service import ReportService

class TestAuthService(unittest.TestCase):
    def setUp(self):
        self.auth_service = AuthService()
        self.user = User(user_id="1", username="testuser", email="test@example.com")

    def test_register_user(self):
        result = self.auth_service.register(self.user)
        self.assertTrue(result)

    def test_login_user(self):
        self.auth_service.register(self.user)
        result = self.auth_service.login("testuser", "password")
        self.assertTrue(result)

    def test_logout_user(self):
        self.auth_service.register(self.user)
        self.auth_service.login("testuser", "password")
        self.auth_service.logout()
        self.assertFalse(self.auth_service.is_logged_in)

class TestTransactionService(unittest.TestCase):
    def setUp(self):
        self.transaction_service = TransactionService()
        self.transaction = Transaction(record_id="1", amount=100.0, type="income", date="2023-01-01", description="Test income")

    def test_create_transaction(self):
        result = self.transaction_service.create_transaction(self.transaction)
        self.assertTrue(result)

    def test_update_transaction(self):
        self.transaction_service.create_transaction(self.transaction)
        self.transaction.amount = 150.0
        result = self.transaction_service.update_transaction(self.transaction)
        self.assertTrue(result)

    def test_delete_transaction(self):
        self.transaction_service.create_transaction(self.transaction)
        result = self.transaction_service.delete_transaction("1")
        self.assertTrue(result)

    def test_search_transaction(self):
        self.transaction_service.create_transaction(self.transaction)
        result = self.transaction_service.search_transaction("1")
        self.assertEqual(result.record_id, "1")

class TestTemplateService(unittest.TestCase):
    def setUp(self):
        self.template_service = TemplateService()
        self.template = Template(template_id="1", template_name="Test Template", default_amount=100.0, default_tags=[])

    def test_create_template(self):
        result = self.template_service.create_template(self.template)
        self.assertTrue(result)

    def test_apply_template(self):
        self.template_service.create_template(self.template)
        transaction = self.template_service.apply_template("1")
        self.assertEqual(transaction.amount, 100.0)

    def test_delete_template(self):
        self.template_service.create_template(self.template)
        result = self.template_service.delete_template("1")
        self.assertTrue(result)

class TestDebtService(unittest.TestCase):
    def setUp(self):
        self.debt_service = DebtService()
        self.debt = Debt(debt_id="1", principal=1000.0, interest_rate=5.0, due_date="2023-12-31", debt_type="personal")

    def test_add_debt(self):
        result = self.debt_service.add_debt(self.debt)
        self.assertTrue(result)

    def test_calculate_interest(self):
        self.debt_service.add_debt(self.debt)
        interest = self.debt_service.calculate_interest("1")
        self.assertEqual(interest, 50.0)

    def test_check_overdue(self):
        self.debt_service.add_debt(self.debt)
        overdue = self.debt_service.check_overdue("1")
        self.assertFalse(overdue)

class TestReportService(unittest.TestCase):
    def setUp(self):
        self.report_service = ReportService()
        self.transaction_service = TransactionService()
        self.transaction_service.create_transaction(Transaction(record_id="1", amount=100.0, type="income", date="2023-01-01", description="Test income"))

    def test_generate_report(self):
        report = self.report_service.generate_report("monthly")
        self.assertIsNotNone(report)

    def test_export_report(self):
        report = self.report_service.generate_report("monthly")
        result = self.report_service.export_report(report)
        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()