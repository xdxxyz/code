class Debt:
    def __init__(self, debt_id: str, principal: float, interest_rate: float, due_date: str, debt_type: str):
        self.debt_id = debt_id
        self.principal = principal
        self.interest_rate = interest_rate
        self.due_date = due_date
        self.debt_type = debt_type

    def calculate_interest(self) -> float:
        return self.principal * self.interest_rate

    def get_total_amount(self) -> float:
        return self.principal + self.calculate_interest()

    def is_overdue(self, current_date: str) -> bool:
        return current_date > self.due_date