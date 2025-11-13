from models.template import Template

class TemplateService:
    def __init__(self):
        self.templates = []

    def create_template(self, template_name, default_amount, default_tags):
        template_id = len(self.templates) + 1
        new_template = Template(template_id, template_name, default_amount, default_tags)
        self.templates.append(new_template)
        return new_template

    def apply_template(self, template_id):
        for template in self.templates:
            if template.template_id == template_id:
                return template
        return None

    def delete_template(self, template_id):
        for template in self.templates:
            if template.template_id == template_id:
                self.templates.remove(template)
                return True
        return False

    def get_all_templates(self):
        return self.templates

    def find_template_by_id(self, template_id):
        for template in self.templates:
            if template.template_id == template_id:
                return template
        return None