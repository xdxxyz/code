class ReportGenerator:
    def __init__(self, report_id, period_type, generation_date):
        self.report_id = report_id
        self.period_type = period_type
        self.generation_date = generation_date
        self.transactions = []
        self.debts = []

    def add_transaction(self, transaction):
        self.transactions.append(transaction)

    def add_debt(self, debt):
        self.debts.append(debt)

    def generate_daily_report(self):
        report_data = self._filter_transactions_by_date()
        return self._format_report(report_data, "Daily Report")

    def generate_monthly_report(self):
        report_data = self._filter_transactions_by_month()
        return self._format_report(report_data, "Monthly Report")

    def generate_yearly_report(self):
        report_data = self._filter_transactions_by_year()
        return self._format_report(report_data, "Yearly Report")

    def _filter_transactions_by_date(self):
        # Logic to filter transactions for daily report
        return [transaction for transaction in self.transactions if transaction.date == self.generation_date]

    def _filter_transactions_by_month(self):
        # Logic to filter transactions for monthly report
        return [transaction for transaction in self.transactions if transaction.date.month == self.generation_date.month and transaction.date.year == self.generation_date.year]

    def _filter_transactions_by_year(self):
        # Logic to filter transactions for yearly report
        return [transaction for transaction in self.transactions if transaction.date.year == self.generation_date.year]

    def _format_report(self, report_data, report_title):
        report = f"{report_title}\n"
        report += f"Generated on: {self.generation_date}\n"
        report += "Transactions:\n"
        for transaction in report_data:
            report += f"- {transaction.description}: {transaction.amount} on {transaction.date}\n"
        return report

    def export_to_excel(self, filename):
        import pandas as pd

        report_data = self._filter_transactions_by_date()  # Example for daily report
        data = {
            "Description": [transaction.description for transaction in report_data],
            "Amount": [transaction.amount for transaction in report_data],
            "Date": [transaction.date for transaction in report_data],
        }
        df = pd.DataFrame(data)
        df.to_excel(filename, index=False)

    def __str__(self):
        return f"Report ID: {self.report_id}, Period Type: {self.period_type}, Generation Date: {self.generation_date}"