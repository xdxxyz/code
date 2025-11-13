from flask import Flask
from controllers.user_controller import UserController
from controllers.transaction_controller import TransactionController
from controllers.tag_controller import TagController
from controllers.template_controller import TemplateController
from controllers.debt_controller import DebtController
from controllers.report_controller import ReportController

app = Flask(__name__)

# Initialize controllers
user_controller = UserController()
transaction_controller = TransactionController()
tag_controller = TagController()
template_controller = TemplateController()
debt_controller = DebtController()
report_controller = ReportController()

# Set up routes
@app.route('/users', methods=['POST'])
def register_user():
    return user_controller.register()

@app.route('/users/login', methods=['POST'])
def login_user():
    return user_controller.login()

@app.route('/transactions', methods=['POST'])
def create_transaction():
    return transaction_controller.create()

@app.route('/transactions', methods=['GET'])
def get_transactions():
    return transaction_controller.get_all()

@app.route('/tags', methods=['POST'])
def add_tag():
    return tag_controller.add()

@app.route('/templates', methods=['POST'])
def create_template():
    return template_controller.create()

@app.route('/debts', methods=['POST'])
def create_debt():
    return debt_controller.create()

@app.route('/reports', methods=['GET'])
def generate_report():
    return report_controller.generate()

if __name__ == '__main__':
    app.run(debug=True)