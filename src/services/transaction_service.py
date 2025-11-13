class TransactionService:
    def __init__(self, transaction_repository):
        self.transaction_repository = transaction_repository

    def create_transaction(self, amount, transaction_type, date, description):
        transaction = {
            'amount': amount,
            'type': transaction_type,
            'date': date,
            'description': description
        }
        return self.transaction_repository.save(transaction)

    def update_transaction(self, record_id, amount=None, transaction_type=None, date=None, description=None):
        transaction = self.transaction_repository.find_by_id(record_id)
        if transaction:
            if amount is not None:
                transaction['amount'] = amount
            if transaction_type is not None:
                transaction['type'] = transaction_type
            if date is not None:
                transaction['date'] = date
            if description is not None:
                transaction['description'] = description
            return self.transaction_repository.update(record_id, transaction)
        return None

    def delete_transaction(self, record_id):
        return self.transaction_repository.delete(record_id)

    def search_transactions(self, filters):
        return self.transaction_repository.find_all(filters)