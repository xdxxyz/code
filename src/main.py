import sys
from services.auth_service import AuthService
from services.transaction_service import TransactionService
from services.template_service import TemplateService
from services.debt_service import DebtService
from services.report_service import ReportService

class BookkeepingApp:
    def __init__(self):
        self.auth_service = AuthService()
        self.transaction_service = TransactionService()
        self.template_service = TemplateService()
        self.debt_service = DebtService()
        self.report_service = ReportService()
        self.current_user = None

    def start(self):
        print("欢迎使用记账本系统")
        self.login_or_register()

    def login_or_register(self):
        choice = input("请选择: 1. 登录 2. 注册: ")
        if choice == '1':
            self.login()
        elif choice == '2':
            self.register()
        else:
            print("无效选择，请重试。")
            self.login_or_register()

    def login(self):
        username = input("请输入用户名: ")
        password = input("请输入密码: ")
        if self.auth_service.login(username, password):
            self.current_user = username
            print("登录成功！")
            self.main_menu()
        else:
            print("登录失败，请重试。")
            self.login_or_register()

    def register(self):
        username = input("请输入用户名: ")
        email = input("请输入邮箱: ")
        password = input("请输入密码: ")
        if self.auth_service.register(username, email, password):
            print("注册成功！")
            self.login()
        else:
            print("注册失败，请重试。")
            self.login_or_register()

    def main_menu(self):
        while True:
            print("\n主菜单:")
            print("1. 账务管理")
            print("2. 报表统计")
            print("3. 模板管理")
            print("4. 债务管理")
            print("5. 退出")
            choice = input("请选择功能模块: ")
            if choice == '1':
                self.manage_transactions()
            elif choice == '2':
                self.view_reports()
            elif choice == '3':
                self.manage_templates()
            elif choice == '4':
                self.manage_debts()
            elif choice == '5':
                print("退出系统。")
                sys.exit()
            else:
                print("无效选择，请重试。")

    def manage_transactions(self):
        print("\n账务管理:")
        action = input("请选择操作: 1. 新增记录 2. 查看记录 3. 返回: ")
        if action == '1':
            self.add_transaction()
        elif action == '2':
            self.view_transactions()
        elif action == '3':
            return
        else:
            print("无效选择，请重试。")

    def add_transaction(self):
        amount = float(input("请输入金额: "))
        trans_type = input("请输入类型 (收入/支出): ")
        description = input("请输入描述: ")
        self.transaction_service.create_transaction(self.current_user, amount, trans_type, description)
        print("交易记录已添加。")

    def view_transactions(self):
        transactions = self.transaction_service.get_transactions(self.current_user)
        for trans in transactions:
            print(trans)

    def view_reports(self):
        print("\n报表统计:")
        report_type = input("请选择报表类型: 1. 日报 2. 月报 3. 年报: ")
        if report_type == '1':
            report = self.report_service.generate_daily_report(self.current_user)
        elif report_type == '2':
            report = self.report_service.generate_monthly_report(self.current_user)
        elif report_type == '3':
            report = self.report_service.generate_yearly_report(self.current_user)
        else:
            print("无效选择，请重试。")
            return
        print(report)

    def manage_templates(self):
        print("\n模板管理:")
        action = input("请选择操作: 1. 创建模板 2. 应用模板 3. 返回: ")
        if action == '1':
            self.create_template()
        elif action == '2':
            self.apply_template()
        elif action == '3':
            return
        else:
            print("无效选择，请重试。")

    def create_template(self):
        template_name = input("请输入模板名称: ")
        default_amount = float(input("请输入默认金额: "))
        self.template_service.create_template(self.current_user, template_name, default_amount)
        print("模板已创建。")

    def apply_template(self):
        template_name = input("请输入要应用的模板名称: ")
        self.template_service.apply_template(self.current_user, template_name)
        print("模板已应用。")

    def manage_debts(self):
        print("\n债务管理:")
        action = input("请选择操作: 1. 添加债务 2. 查看债务 3. 返回: ")
        if action == '1':
            self.add_debt()
        elif action == '2':
            self.view_debts()
        elif action == '3':
            return
        else:
            print("无效选择，请重试。")

    def add_debt(self):
        principal = float(input("请输入本金: "))
        interest_rate = float(input("请输入利率: "))
        due_date = input("请输入到期日 (YYYY-MM-DD): ")
        debt_type = input("请输入债务类型: ")
        self.debt_service.add_debt(self.current_user, principal, interest_rate, due_date, debt_type)
        print("债务已添加。")

    def view_debts(self):
        debts = self.debt_service.get_debts(self.current_user)
        for debt in debts:
            print(debt)

if __name__ == "__main__":
    app = BookkeepingApp()
    app.start()