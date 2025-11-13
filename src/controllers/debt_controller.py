class DebtController:
    def __init__(self, debt_service):
        self.debt_service = debt_service

    def create_debt(self, principal, interest_rate, due_date, debt_type):
        debt = self.debt_service.create_debt(principal, interest_rate, due_date, debt_type)
        return debt

    def update_debt(self, debt_id, principal=None, interest_rate=None, due_date=None, debt_type=None):
        updated_debt = self.debt_service.update_debt(debt_id, principal, interest_rate, due_date, debt_type)
        return updated_debt

    def delete_debt(self, debt_id):
        result = self.debt_service.delete_debt(debt_id)
        return result

    def get_debt(self, debt_id):
        debt = self.debt_service.get_debt(debt_id)
        return debt

    def list_debts(self):
        debts = self.debt_service.list_debts()
        return debts

    def calculate_interest(self, debt_id):
        interest = self.debt_service.calculate_interest(debt_id)
        return interest

    def check_overdue(self, debt_id):
        is_overdue = self.debt_service.check_overdue(debt_id)
        return is_overdue