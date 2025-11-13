class DebtController:
    def __init__(self, debt_service):
        self.debt_service = debt_service

    def add_debt(self, principal, interest_rate, due_date, debt_type):
        debt_id = self.debt_service.add_debt(principal, interest_rate, due_date, debt_type)
        return debt_id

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

    def get_total_debt(self):
        total_debt = self.debt_service.get_total_debt()
        return total_debt

    def check_overdue(self, debt_id):
        is_overdue = self.debt_service.check_overdue(debt_id)
        return is_overdue

    def handle_request(self, request):
        action = request.get('action')
        if action == 'add':
            return self.add_debt(request['principal'], request['interest_rate'], request['due_date'], request['debt_type'])
        elif action == 'update':
            return self.update_debt(request['debt_id'], request.get('principal'), request.get('interest_rate'), request.get('due_date'), request.get('debt_type'))
        elif action == 'delete':
            return self.delete_debt(request['debt_id'])
        elif action == 'get':
            return self.get_debt(request['debt_id'])
        elif action == 'list':
            return self.list_debts()
        elif action == 'calculate_interest':
            return self.calculate_interest(request['debt_id'])
        elif action == 'get_total':
            return self.get_total_debt()
        elif action == 'check_overdue':
            return self.check_overdue(request['debt_id'])
        else:
            raise ValueError("Invalid action")

# Example usage
if __name__ == "__main__":
    from services.debt_service import DebtService

    debt_service = DebtService()
    debt_controller = DebtController(debt_service)

    # Simulating a request to add a debt
    request = {
        'action': 'add',
        'principal': 1000,
        'interest_rate': 5,
        'due_date': '2023-12-31',
        'debt_type': 'Personal Loan'
    }
    debt_id = debt_controller.handle_request(request)
    print(f"Debt added with ID: {debt_id}")

    # Simulating a request to list all debts
    request = {'action': 'list'}
    debts = debt_controller.handle_request(request)
    print("Current debts:", debts)

    # Simulating a request to calculate interest
    request = {'action': 'calculate_interest', 'debt_id': debt_id}
    interest = debt_controller.handle_request(request)
    print(f"Interest for debt ID {debt_id}: {interest}")

    # Simulating a request to check if a debt is overdue
    request = {'action': 'check_overdue', 'debt_id': debt_id}
    is_overdue = debt_controller.handle_request(request)
    print(f"Is debt ID {debt_id} overdue? {is_overdue}")