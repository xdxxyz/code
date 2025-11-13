class Template:
    def __init__(self, template_id, template_name, default_amount, default_tags=None):
        self.template_id = template_id
        self.template_name = template_name
        self.default_amount = default_amount
        self.default_tags = default_tags if default_tags is not None else []

    def create_template(self):
        # Logic to create a new template in the database
        pass

    def apply_template(self):
        # Logic to apply this template to create a new transaction record
        transaction_record = Transaction(
            record_id=self.generate_record_id(),
            amount=self.default_amount,
            type='income',  # or 'expense', based on your logic
            date=datetime.now(),
            description=f"Transaction created using template: {self.template_name}",
            tags=self.default_tags
        )
        return transaction_record

    def delete_template(self):
        # Logic to delete this template from the database
        pass

    def generate_record_id(self):
        # Logic to generate a unique record ID
        return str(uuid.uuid4())

    def add_tag(self, tag):
        if tag not in self.default_tags:
            self.default_tags.append(tag)

    def remove_tag(self, tag):
        if tag in self.default_tags:
            self.default_tags.remove(tag)

    def __str__(self):
        return f"Template(ID: {self.template_id}, Name: {self.template_name}, Amount: {self.default_amount}, Tags: {self.default_tags})"

    def __repr__(self):
        return self.__str__()