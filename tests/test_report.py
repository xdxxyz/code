import unittest
from src.models.report import Report
from src.services.report_service import ReportService

class TestReport(unittest.TestCase):

    def setUp(self):
        self.report_service = ReportService()
        self.report = Report(report_id="1", period_type="monthly", generation_date="2023-10-01")

    def test_generate_daily_report(self):
        result = self.report_service.generate_daily_report()
        self.assertIsNotNone(result)
        self.assertEqual(result['period_type'], 'daily')

    def test_generate_monthly_report(self):
        result = self.report_service.generate_monthly_report()
        self.assertIsNotNone(result)
        self.assertEqual(result['period_type'], 'monthly')

    def test_generate_yearly_report(self):
        result = self.report_service.generate_yearly_report()
        self.assertIsNotNone(result)
        self.assertEqual(result['period_type'], 'yearly')

    def test_export_report_to_excel(self):
        report_data = self.report_service.generate_monthly_report()
        file_path = self.report_service.export_to_excel(report_data)
        self.assertTrue(file_path.endswith('.xlsx'))

if __name__ == '__main__':
    unittest.main()