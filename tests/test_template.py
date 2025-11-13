import unittest
from src.models.template import Template

class TestTemplate(unittest.TestCase):

    def setUp(self):
        self.template = Template(template_id="1", template_name="Test Template", default_amount=100.0, default_tags=[])

    def test_create_template(self):
        self.assertEqual(self.template.template_id, "1")
        self.assertEqual(self.template.template_name, "Test Template")
        self.assertEqual(self.template.default_amount, 100.0)
        self.assertEqual(self.template.default_tags, [])

    def test_apply_template(self):
        transaction = self.template.apply_template()
        self.assertEqual(transaction.amount, self.template.default_amount)
        self.assertEqual(transaction.tags, self.template.default_tags)

    def test_delete_template(self):
        result = self.template.delete_template()
        self.assertTrue(result)

    def test_update_template(self):
        self.template.template_name = "Updated Template"
        self.assertEqual(self.template.template_name, "Updated Template")

if __name__ == '__main__':
    unittest.main()