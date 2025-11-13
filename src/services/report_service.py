class ReportService:
    def __init__(self, report_model):
        self.report_model = report_model

    def generate_daily_report(self):
        # Logic to generate daily report
        report_data = self.report_model.get_daily_data()
        report = self._create_report(report_data, "daily")
        return report

    def generate_monthly_report(self):
        # Logic to generate monthly report
        report_data = self.report_model.get_monthly_data()
        report = self._create_report(report_data, "monthly")
        return report

    def generate_yearly_report(self):
        # Logic to generate yearly report
        report_data = self.report_model.get_yearly_data()
        report = self._create_report(report_data, "yearly")
        return report

    def _create_report(self, data, period_type):
        # Logic to create a report object
        report = {
            "period_type": period_type,
            "data": data,
            "generation_date": self._get_current_date()
        }
        return report

    def _get_current_date(self):
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d")