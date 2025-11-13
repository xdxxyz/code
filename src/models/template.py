class Template:
    def __init__(self, template_id: str, template_name: str, default_amount: float, default_tags: list):
        self.template_id = template_id
        self.template_name = template_name
        self.default_amount = default_amount
        self.default_tags = default_tags

    def create_template(self):
        # Logic to create a new template
        pass

    def apply_template(self):
        # Logic to apply the template to a transaction record
        pass

    def delete_template(self):
        # Logic to delete the template
        pass