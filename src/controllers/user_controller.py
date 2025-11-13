class UserController:
    def __init__(self, user_service):
        self.user_service = user_service

    def register_user(self, user_data):
        result = self.user_service.register(user_data)
        return result

    def login_user(self, username, password):
        result = self.user_service.login(username, password)
        return result

    def logout_user(self, user_id):
        result = self.user_service.logout(user_id)
        return result

    def get_user_profile(self, user_id):
        user_profile = self.user_service.get_user_profile(user_id)
        return user_profile

    def update_user_profile(self, user_id, updated_data):
        result = self.user_service.update_user_profile(user_id, updated_data)
        return result

    def delete_user(self, user_id):
        result = self.user_service.delete_user(user_id)
        return result