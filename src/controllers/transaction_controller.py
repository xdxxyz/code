class TransactionController:
    def __init__(self, transaction_service):
        self.transaction_service = transaction_service

    def create_transaction(self, transaction_data):
        result = self.transaction_service.create_transaction(transaction_data)
        return result

    def update_transaction(self, record_id, transaction_data):
        result = self.transaction_service.update_transaction(record_id, transaction_data)
        return result

    def delete_transaction(self, record_id):
        result = self.transaction_service.delete_transaction(record_id)
        return result

    def get_transaction(self, record_id):
        transaction = self.transaction_service.get_transaction(record_id)
        return transaction

    def search_transactions(self, filters):
        transactions = self.transaction_service.search_transactions(filters)
        return transactions

    def get_all_transactions(self):
        transactions = self.transaction_service.get_all_transactions()
        return transactions