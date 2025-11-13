import unittest
from src.models.tag import Tag
from src.services.tag_service import TagService

class TestTag(unittest.TestCase):

    def setUp(self):
        self.tag_service = TagService()
        self.tag = Tag(tag_id="1", tag_name="Food", color="Red")

    def test_create_tag(self):
        result = self.tag_service.add_tag(self.tag)
        self.assertTrue(result)
        self.assertIn(self.tag, self.tag_service.get_all_tags())

    def test_delete_tag(self):
        self.tag_service.add_tag(self.tag)
        result = self.tag_service.delete_tag(self.tag.tag_id)
        self.assertTrue(result)
        self.assertNotIn(self.tag, self.tag_service.get_all_tags())

    def test_tag_properties(self):
        self.assertEqual(self.tag.tag_id, "1")
        self.assertEqual(self.tag.tag_name, "Food")
        self.assertEqual(self.tag.color, "Red")

if __name__ == '__main__':
    unittest.main()