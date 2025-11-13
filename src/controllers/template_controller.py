class TemplateController:
    def __init__(self, template_service):
        self.template_service = template_service

    def create_template(self, template_name, default_amount, default_tags):
        try:
            template = self.template_service.create_template(template_name, default_amount, default_tags)
            return {"success": True, "template": template}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def apply_template(self, template_id):
        try:
            transaction_record = self.template_service.apply_template(template_id)
            return {"success": True, "transaction_record": transaction_record}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def delete_template(self, template_id):
        try:
            self.template_service.delete_template(template_id)
            return {"success": True}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def list_templates(self):
        try:
            templates = self.template_service.list_templates()
            return {"success": True, "templates": templates}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_template(self, template_id):
        try:
            template = self.template_service.get_template(template_id)
            return {"success": True, "template": template}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def update_template(self, template_id, template_name=None, default_amount=None, default_tags=None):
        try:
            updated_template = self.template_service.update_template(template_id, template_name, default_amount, default_tags)
            return {"success": True, "template": updated_template}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def search_templates(self, query):
        try:
            templates = self.template_service.search_templates(query)
            return {"success": True, "templates": templates}
        except Exception as e:
            return {"success": False, "error": str(e)}