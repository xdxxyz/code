from flask import Blueprint, request, jsonify
from services.tag_service import TagService

class TagController:
    def __init__(self):
        self.tag_service = TagService()
        self.tag_blueprint = Blueprint('tag', __name__)
        self.setup_routes()

    def setup_routes(self):
        self.tag_blueprint.add_url_rule('/tags', 'create_tag', self.create_tag, methods=['POST'])
        self.tag_blueprint.add_url_rule('/tags/<tag_id>', 'delete_tag', self.delete_tag, methods=['DELETE'])
        self.tag_blueprint.add_url_rule('/tags', 'get_tags', self.get_tags, methods=['GET'])

    def create_tag(self):
        data = request.json
        tag_name = data.get('tag_name')
        color = data.get('color')
        if not tag_name or not color:
            return jsonify({'error': 'Tag name and color are required'}), 400
        tag = self.tag_service.add_tag(tag_name, color)
        return jsonify(tag), 201

    def delete_tag(self, tag_id):
        success = self.tag_service.delete_tag(tag_id)
        if success:
            return jsonify({'message': 'Tag deleted successfully'}), 200
        return jsonify({'error': 'Tag not found'}), 404

    def get_tags(self):
        tags = self.tag_service.get_all_tags()
        return jsonify(tags), 200