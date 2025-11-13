class DebtService:
    def __init__(self, debt_repository):
        self.debt_repository = debt_repository

    def create_debt(self, principal, interest_rate, due_date, debt_type):
        debt = Debt(principal=principal, interest_rate=interest_rate, due_date=due_date, debt_type=debt_type)
        return self.debt_repository.save(debt)

    def update_debt(self, debt_id, principal=None, interest_rate=None, due_date=None, debt_type=None):
        debt = self.debt_repository.find_by_id(debt_id)
        if debt:
            if principal is not None:
                debt.principal = principal
            if interest_rate is not None:
                debt.interest_rate = interest_rate
            if due_date is not None:
                debt.due_date = due_date
            if debt_type is not None:
                debt.debt_type = debt_type
            return self.debt_repository.save(debt)
        return None

    def delete_debt(self, debt_id):
        return self.debt_repository.delete(debt_id)

    def get_debt(self, debt_id):
        return self.debt_repository.find_by_id(debt_id)

    def calculate_interest(self, debt_id):
        debt = self.get_debt(debt_id)
        if debt:
            return debt.calculate_interest()
        return None

    def get_total_amount(self, debt_id):
        debt = self.get_debt(debt_id)
        if debt:
            return debt.get_total_amount()
        return None

    def is_overdue(self, debt_id):
        debt = self.get_debt(debt_id)
        if debt:
            return debt.is_overdue()
        return None