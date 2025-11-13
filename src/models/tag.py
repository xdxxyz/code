class Tag:
    def __init__(self, tag_id: str, tag_name: str, color: str):
        self.tag_id = tag_id
        self.tag_name = tag_name
        self.color = color

    def add_tag(self):
        # Logic to add the tag to the database
        pass

    def delete_tag(self):
        # Logic to delete the tag from the database
        pass

    def __str__(self):
        return f"Tag(id={self.tag_id}, name={self.tag_name}, color={self.color})"