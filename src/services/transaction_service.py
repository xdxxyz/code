class TransactionService:
    def __init__(self, transaction_repository):
        self.transaction_repository = transaction_repository

    def create_transaction(self, amount, transaction_type, date, description):
        transaction = Transaction(amount=amount, type=transaction_type, date=date, description=description)
        return self.transaction_repository.save(transaction)

    def update_transaction(self, record_id, amount=None, transaction_type=None, date=None, description=None):
        transaction = self.transaction_repository.find_by_id(record_id)
        if not transaction:
            return None
        
        if amount is not None:
            transaction.amount = amount
        if transaction_type is not None:
            transaction.type = transaction_type
        if date is not None:
            transaction.date = date
        if description is not None:
            transaction.description = description
        
        return self.transaction_repository.update(transaction)

    def delete_transaction(self, record_id):
        transaction = self.transaction_repository.find_by_id(record_id)
        if transaction:
            return self.transaction_repository.delete(transaction)
        return None

    def get_transaction(self, record_id):
        return self.transaction_repository.find_by_id(record_id)

    def get_all_transactions(self):
        return self.transaction_repository.find_all()

    def search_transactions(self, **kwargs):
        return self.transaction_repository.search(**kwargs)

    def get_transactions_by_date_range(self, start_date, end_date):
        return self.transaction_repository.find_by_date_range(start_date, end_date)

    def get_total_amount(self):
        transactions = self.get_all_transactions()
        return sum(transaction.amount for transaction in transactions)

    def get_transactions_by_type(self, transaction_type):
        return self.transaction_repository.find_by_type(transaction_type)

    def categorize_transactions(self):
        transactions = self.get_all_transactions()
        categorized = {}
        for transaction in transactions:
            if transaction.type not in categorized:
                categorized[transaction.type] = []
            categorized[transaction.type].append(transaction)
        return categorized

    def generate_report(self, period):
        transactions = self.get_all_transactions()
        report_data = {}
        for transaction in transactions:
            key = transaction.date.strftime(period)
            if key not in report_data:
                report_data[key] = 0
            report_data[key] += transaction.amount
        return report_data

    def apply_template(self, template):
        transaction = template.apply()
        return self.create_transaction(transaction.amount, transaction.type, transaction.date, transaction.description)

    def get_transaction_summary(self):
        transactions = self.get_all_transactions()
        summary = {
            'total_transactions': len(transactions),
            'total_amount': self.get_total_amount(),
            'average_amount': self.get_total_amount() / len(transactions) if transactions else 0,
        }
        return summary

    def get_transactions_with_tags(self, tag_ids):
        return self.transaction_repository.find_by_tags(tag_ids)

    def get_transactions_by_user(self, user_id):
        return self.transaction_repository.find_by_user(user_id)

    def get_recent_transactions(self, limit=10):
        return self.transaction_repository.find_recent(limit)

    def get_transaction_statistics(self):
        transactions = self.get_all_transactions()
        stats = {
            'count': len(transactions),
            'total': sum(transaction.amount for transaction in transactions),
            'average': (sum(transaction.amount for transaction in transactions) / len(transactions)) if transactions else 0,
        }
        return stats

    def validate_transaction_data(self, amount, transaction_type):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if transaction_type not in ['income', 'expense']:
            raise ValueError("Transaction type must be 'income' or 'expense'.")