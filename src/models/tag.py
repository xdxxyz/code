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
        return f"Tag(ID: {self.tag_id}, Name: {self.tag_name}, Color: {self.color})"

    def __repr__(self):
        return self.__str__()

    @staticmethod
    def get_all_tags():
        # Logic to retrieve all tags from the database
        pass

    @staticmethod
    def find_tag_by_id(tag_id: str):
        # Logic to find a tag by its ID
        pass

    @staticmethod
    def find_tag_by_name(tag_name: str):
        # Logic to find a tag by its name
        pass

    def update_tag(self, new_name: str = None, new_color: str = None):
        if new_name:
            self.tag_name = new_name
        if new_color:
            self.color = new_color
        # Logic to update the tag in the database
        pass

    def validate_tag(self):
        if not self.tag_name or not isinstance(self.tag_name, str):
            raise ValueError("Tag name must be a non-empty string.")
        if not self.color or not isinstance(self.color, str):
            raise ValueError("Color must be a non-empty string.")