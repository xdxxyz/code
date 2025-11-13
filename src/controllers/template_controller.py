class TemplateController:
    def __init__(self, template_service):
        self.template_service = template_service

    def create_template(self, template_data):
        """Create a new template."""
        return self.template_service.create_template(template_data)

    def apply_template(self, template_id):
        """Apply a template to create a new transaction record."""
        return self.template_service.apply_template(template_id)

    def delete_template(self, template_id):
        """Delete a template by its ID."""
        return self.template_service.delete_template(template_id)

    def get_all_templates(self):
        """Retrieve all templates."""
        return self.template_service.get_all_templates()

    def get_template_by_id(self, template_id):
        """Retrieve a specific template by its ID."""
        return self.template_service.get_template_by_id(template_id)