class Debt:
    def __init__(self, debt_id, principal, interest_rate, due_date, debt_type):
        self.debt_id = debt_id
        self.principal = principal
        self.interest_rate = interest_rate
        self.due_date = due_date
        self.debt_type = debt_type

    def calculate_interest(self):
        return self.principal * self.interest_rate

    def get_total_amount(self):
        return self.principal + self.calculate_interest()

    def is_overdue(self, current_date):
        return current_date > self.due_date


class DebtService:
    def __init__(self):
        self.debts = {}

    def add_debt(self, debt):
        if debt.debt_id in self.debts:
            raise ValueError("Debt with this ID already exists.")
        self.debts[debt.debt_id] = debt

    def update_debt(self, debt_id, principal=None, interest_rate=None, due_date=None, debt_type=None):
        if debt_id not in self.debts:
            raise ValueError("Debt not found.")
        debt = self.debts[debt_id]
        if principal is not None:
            debt.principal = principal
        if interest_rate is not None:
            debt.interest_rate = interest_rate
        if due_date is not None:
            debt.due_date = due_date
        if debt_type is not None:
            debt.debt_type = debt_type

    def delete_debt(self, debt_id):
        if debt_id not in self.debts:
            raise ValueError("Debt not found.")
        del self.debts[debt_id]

    def get_debt(self, debt_id):
        if debt_id not in self.debts:
            raise ValueError("Debt not found.")
        return self.debts[debt_id]

    def list_debts(self):
        return list(self.debts.values())

    def calculate_total_debt(self):
        return sum(debt.get_total_amount() for debt in self.debts.values())

    def get_overdue_debts(self, current_date):
        return [debt for debt in self.debts.values() if debt.is_overdue(current_date)]


# Example usage
if __name__ == "__main__":
    service = DebtService()
    debt1 = Debt("1", 1000, 0.05, "2023-12-31", "Personal Loan")
    debt2 = Debt("2", 2000, 0.03, "2023-11-30", "Car Loan")

    service.add_debt(debt1)
    service.add_debt(debt2)

    print("Total Debt:", service.calculate_total_debt())
    print("All Debts:", service.list_debts())
    print("Overdue Debts:", service.get_overdue_debts("2023-12-01"))  # Assuming current date is December 1, 2023

    service.update_debt("1", principal=1200)
    print("Updated Debt 1:", service.get_debt("1"))

    service.delete_debt("2")
    print("All Debts after deletion:", service.list_debts())