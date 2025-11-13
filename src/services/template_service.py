class TemplateService:
    def __init__(self, template_repository):
        self.template_repository = template_repository

    def create_template(self, template_name, default_amount, default_tags):
        template_id = self.template_repository.generate_template_id()
        new_template = Template(template_id, template_name, default_amount, default_tags)
        self.template_repository.save_template(new_template)
        return new_template

    def apply_template(self, template_id):
        template = self.template_repository.get_template_by_id(template_id)
        if not template:
            raise ValueError("Template not found")
        transaction_record = Transaction(
            record_id=self.template_repository.generate_transaction_id(),
            amount=template.default_amount,
            type="Income" if template.default_amount > 0 else "Expense",
            date=datetime.now(),
            description=f"Applied template: {template.template_name}",
        )
        self.template_repository.save_transaction(transaction_record)
        return transaction_record

    def delete_template(self, template_id):
        template = self.template_repository.get_template_by_id(template_id)
        if not template:
            raise ValueError("Template not found")
        self.template_repository.delete_template(template_id)

    def get_all_templates(self):
        return self.template_repository.get_all_templates()

    def get_template_by_id(self, template_id):
        return self.template_repository.get_template_by_id(template_id)

    def update_template(self, template_id, template_name=None, default_amount=None, default_tags=None):
        template = self.template_repository.get_template_by_id(template_id)
        if not template:
            raise ValueError("Template not found")
        
        if template_name is not None:
            template.template_name = template_name
        if default_amount is not None:
            template.default_amount = default_amount
        if default_tags is not None:
            template.default_tags = default_tags
        
        self.template_repository.update_template(template)

    def search_templates(self, search_term):
        all_templates = self.template_repository.get_all_templates()
        return [template for template in all_templates if search_term.lower() in template.template_name.lower()]