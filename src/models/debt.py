class Debt:
    def __init__(self, debt_id: str, principal: float, interest_rate: float, due_date: str, debt_type: str):
        self.debt_id = debt_id
        self.principal = principal
        self.interest_rate = interest_rate
        self.due_date = due_date
        self.debt_type = debt_type

    def calculate_interest(self) -> float:
        """
        Calculate the interest on the debt.
        Formula: Interest = Principal * Rate
        """
        return self.principal * self.interest_rate

    def get_total_amount(self) -> float:
        """
        Get the total amount to be paid back, including interest.
        Total Amount = Principal + Interest
        """
        return self.principal + self.calculate_interest()

    def is_overdue(self, current_date: str) -> bool:
        """
        Check if the debt is overdue.
        Compares the due date with the current date.
        """
        return current_date > self.due_date

    def __str__(self):
        return f"Debt(ID: {self.debt_id}, Principal: {self.principal}, Interest Rate: {self.interest_rate}, Due Date: {self.due_date}, Type: {self.debt_type})"

    def __repr__(self):
        return self.__str__()

    def update_debt(self, principal: float = None, interest_rate: float = None, due_date: str = None, debt_type: str = None):
        """
        Update the debt details.
        """
        if principal is not None:
            self.principal = principal
        if interest_rate is not None:
            self.interest_rate = interest_rate
        if due_date is not None:
            self.due_date = due_date
        if debt_type is not None:
            self.debt_type = debt_type

    def to_dict(self):
        """
        Convert the debt object to a dictionary for easier serialization.
        """
        return {
            "debt_id": self.debt_id,
            "principal": self.principal,
            "interest_rate": self.interest_rate,
            "due_date": self.due_date,
            "debt_type": self.debt_type
        }

    @classmethod
    def from_dict(cls, data: dict):
        """
        Create a Debt object from a dictionary.
        """
        return cls(
            debt_id=data["debt_id"],
            principal=data["principal"],
            interest_rate=data["interest_rate"],
            due_date=data["due_date"],
            debt_type=data["debt_type"]
        )