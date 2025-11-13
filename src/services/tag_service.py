class TagService:
    def __init__(self, tag_repository):
        self.tag_repository = tag_repository

    def add_tag(self, tag_name, color):
        tag = Tag(tag_name=tag_name, color=color)
        return self.tag_repository.save(tag)

    def delete_tag(self, tag_id):
        return self.tag_repository.delete(tag_id)

    def get_all_tags(self):
        return self.tag_repository.find_all()

    def find_tag_by_id(self, tag_id):
        return self.tag_repository.find_by_id(tag_id)

    def update_tag(self, tag_id, tag_name=None, color=None):
        tag = self.tag_repository.find_by_id(tag_id)
        if tag:
            if tag_name is not None:
                tag.tag_name = tag_name
            if color is not None:
                tag.color = color
            return self.tag_repository.save(tag)
        return None