class ReportController:
    def __init__(self, report_service):
        self.report_service = report_service

    def generate_daily_report(self, user_id):
        report = self.report_service.generate_daily_report(user_id)
        return report

    def generate_monthly_report(self, user_id):
        report = self.report_service.generate_monthly_report(user_id)
        return report

    def generate_yearly_report(self, user_id):
        report = self.report_service.generate_yearly_report(user_id)
        return report

    def export_report_to_excel(self, report_id):
        file_path = self.report_service.export_report_to_excel(report_id)
        return file_path

    def get_report_by_id(self, report_id):
        report = self.report_service.get_report_by_id(report_id)
        return report

    def get_all_reports(self, user_id):
        reports = self.report_service.get_all_reports(user_id)
        return reports

    def delete_report(self, report_id):
        success = self.report_service.delete_report(report_id)
        return success

    def update_report(self, report_id, updated_data):
        success = self.report_service.update_report(report_id, updated_data)
        return success

    def filter_reports_by_date(self, user_id, start_date, end_date):
        reports = self.report_service.filter_reports_by_date(user_id, start_date, end_date)
        return reports

    def get_report_statistics(self, user_id):
        statistics = self.report_service.get_report_statistics(user_id)
        return statistics

    def get_report_summary(self, user_id):
        summary = self.report_service.get_report_summary(user_id)
        return summary

    def get_report_details(self, report_id):
        details = self.report_service.get_report_details(report_id)
        return details

    def generate_custom_report(self, user_id, criteria):
        report = self.report_service.generate_custom_report(user_id, criteria)
        return report

    def get_report_format_options(self):
        return self.report_service.get_report_format_options()