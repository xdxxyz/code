class ReportService:
    def __init__(self, transaction_repository, debt_repository):
        self.transaction_repository = transaction_repository
        self.debt_repository = debt_repository

    def generate_daily_report(self, date):
        transactions = self.transaction_repository.get_transactions_by_date(date)
        report_data = self._prepare_report_data(transactions)
        return report_data

    def generate_monthly_report(self, year, month):
        transactions = self.transaction_repository.get_transactions_by_month(year, month)
        report_data = self._prepare_report_data(transactions)
        return report_data

    def generate_yearly_report(self, year):
        transactions = self.transaction_repository.get_transactions_by_year(year)
        report_data = self._prepare_report_data(transactions)
        return report_data

    def _prepare_report_data(self, transactions):
        total_income = sum(t.amount for t in transactions if t.type == 'income')
        total_expense = sum(t.amount for t in transactions if t.type == 'expense')
        report_data = {
            'total_income': total_income,
            'total_expense': total_expense,
            'net_profit': total_income - total_expense,
            'transactions': transactions
        }
        return report_data

    def export_report_to_excel(self, report_data, file_path):
        import pandas as pd

        df = pd.DataFrame(report_data['transactions'])
        df.to_excel(file_path, index=False)

    def get_debt_report(self):
        debts = self.debt_repository.get_all_debts()
        total_debt = sum(debt.principal for debt in debts)
        report_data = {
            'total_debt': total_debt,
            'debts': debts
        }
        return report_data

    def export_debt_report_to_excel(self, report_data, file_path):
        import pandas as pd

        df = pd.DataFrame(report_data['debts'])
        df.to_excel(file_path, index=False)

    def generate_combined_report(self, date):
        daily_report = self.generate_daily_report(date)
        debt_report = self.get_debt_report()
        combined_report = {
            'daily_report': daily_report,
            'debt_report': debt_report
        }
        return combined_report

    def export_combined_report_to_excel(self, combined_report, file_path):
        import pandas as pd

        daily_df = pd.DataFrame(combined_report['daily_report']['transactions'])
        debt_df = pd.DataFrame(combined_report['debt_report']['debts'])

        with pd.ExcelWriter(file_path) as writer:
            daily_df.to_excel(writer, sheet_name='Daily Report', index=False)
            debt_df.to_excel(writer, sheet_name='Debt Report', index=False)