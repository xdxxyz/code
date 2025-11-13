class TransactionController:
    def __init__(self, transaction_service):
        self.transaction_service = transaction_service

    def create_transaction(self, user_id, amount, transaction_type, date, description):
        try:
            transaction = self.transaction_service.create_transaction(user_id, amount, transaction_type, date, description)
            return {"success": True, "transaction": transaction}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def update_transaction(self, record_id, amount=None, transaction_type=None, date=None, description=None):
        try:
            updated_transaction = self.transaction_service.update_transaction(record_id, amount, transaction_type, date, description)
            return {"success": True, "transaction": updated_transaction}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def delete_transaction(self, record_id):
        try:
            self.transaction_service.delete_transaction(record_id)
            return {"success": True}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def search_transactions(self, user_id, filters):
        try:
            transactions = self.transaction_service.search_transactions(user_id, filters)
            return {"success": True, "transactions": transactions}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_transaction_by_id(self, record_id):
        try:
            transaction = self.transaction_service.get_transaction_by_id(record_id)
            return {"success": True, "transaction": transaction}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def list_user_transactions(self, user_id):
        try:
            transactions = self.transaction_service.list_user_transactions(user_id)
            return {"success": True, "transactions": transactions}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def categorize_transaction(self, record_id, tag_id):
        try:
            transaction = self.transaction_service.categorize_transaction(record_id, tag_id)
            return {"success": True, "transaction": transaction}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def generate_report(self, user_id, period):
        try:
            report = self.transaction_service.generate_report(user_id, period)
            return {"success": True, "report": report}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def export_transactions_to_excel(self, user_id):
        try:
            file_path = self.transaction_service.export_transactions_to_excel(user_id)
            return {"success": True, "file_path": file_path}
        except Exception as e:
            return {"success": False, "error": str(e)}