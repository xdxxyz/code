from src.models.user import User
from src.models.transaction import Transaction
from src.models.tag import Tag
from src.models.template import Template
from src.models.debt import Debt
from src.models.report import ReportGenerator
import unittest

class TestUserModel(unittest.TestCase):
    def setUp(self):
        self.user = User(user_id="1", username="testuser", email="test@example.com")

    def test_registration(self):
        self.assertTrue(self.user.register())

    def test_login(self):
        self.user.register()
        self.assertTrue(self.user.login())

    def test_logout(self):
        self.user.register()
        self.user.login()
        self.user.logout()
        self.assertFalse(self.user.is_logged_in)

class TestTransactionModel(unittest.TestCase):
    def setUp(self):
        self.transaction = Transaction(record_id="1", amount=100.0, type="income", date="2023-01-01", description="Test income")

    def test_create_record(self):
        self.transaction.create_record()
        self.assertIsNotNone(self.transaction.record_id)

    def test_update_record(self):
        self.transaction.create_record()
        self.transaction.amount = 150.0
        self.transaction.update_record()
        self.assertEqual(self.transaction.amount, 150.0)

    def test_delete_record(self):
        self.transaction.create_record()
        self.transaction.delete_record()
        self.assertIsNone(self.transaction.record_id)

class TestTagModel(unittest.TestCase):
    def setUp(self):
        self.tag = Tag(tag_id="1", tag_name="Test Tag", color="blue")

    def test_add_tag(self):
        self.tag.add_tag()
        self.assertIsNotNone(self.tag.tag_id)

    def test_delete_tag(self):
        self.tag.add_tag()
        self.tag.delete_tag()
        self.assertIsNone(self.tag.tag_id)

class TestTemplateModel(unittest.TestCase):
    def setUp(self):
        self.template = Template(template_id="1", template_name="Test Template", default_amount=100.0, default_tags=[])

    def test_create_template(self):
        self.template.create_template()
        self.assertIsNotNone(self.template.template_id)

    def test_apply_template(self):
        self.template.create_template()
        transaction = self.template.apply_template()
        self.assertEqual(transaction.amount, self.template.default_amount)

    def test_delete_template(self):
        self.template.create_template()
        self.template.delete_template()
        self.assertIsNone(self.template.template_id)

class TestDebtModel(unittest.TestCase):
    def setUp(self):
        self.debt = Debt(debt_id="1", principal=1000.0, interest_rate=5.0, due_date="2023-12-31", debt_type="personal")

    def test_calculate_interest(self):
        interest = self.debt.calculate_interest()
        self.assertEqual(interest, 50.0)

    def test_get_total_amount(self):
        total = self.debt.get_total_amount()
        self.assertEqual(total, 1050.0)

    def test_is_overdue(self):
        self.assertFalse(self.debt.is_overdue())

class TestReportGeneratorModel(unittest.TestCase):
    def setUp(self):
        self.report_generator = ReportGenerator(report_id="1", period_type="monthly", generation_date="2023-01-01")

    def test_generate_daily_report(self):
        report = self.report_generator.generate_daily_report()
        self.assertIsNotNone(report)

    def test_generate_monthly_report(self):
        report = self.report_generator.generate_monthly_report()
        self.assertIsNotNone(report)

    def test_export_excel(self):
        file = self.report_generator.export_excel()
        self.assertTrue(file.endswith('.xlsx'))

if __name__ == '__main__':
    unittest.main()