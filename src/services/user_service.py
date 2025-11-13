class UserService:
    def __init__(self, user_model):
        self.user_model = user_model

    def register_user(self, username, email, password):
        if self.user_model.is_username_taken(username):
            return {"success": False, "message": "Username is already taken."}
        if self.user_model.is_email_taken(email):
            return {"success": False, "message": "Email is already registered."}
        
        user = self.user_model.create_user(username, email, password)
        return {"success": True, "user_id": user.user_id}

    def login_user(self, username, password):
        user = self.user_model.get_user_by_username(username)
        if user and user.verify_password(password):
            return {"success": True, "user_id": user.user_id}
        return {"success": False, "message": "Invalid username or password."}

    def logout_user(self, user_id):
        # Logic for logging out the user (e.g., clearing session)
        return {"success": True, "message": "User logged out successfully."}

    def update_user(self, user_id, username=None, email=None):
        user = self.user_model.get_user_by_id(user_id)
        if not user:
            return {"success": False, "message": "User not found."}
        
        if username and self.user_model.is_username_taken(username):
            return {"success": False, "message": "Username is already taken."}
        if email and self.user_model.is_email_taken(email):
            return {"success": False, "message": "Email is already registered."}
        
        user.update(username=username, email=email)
        return {"success": True, "message": "User updated successfully."}

    def delete_user(self, user_id):
        user = self.user_model.get_user_by_id(user_id)
        if not user:
            return {"success": False, "message": "User not found."}
        
        self.user_model.delete_user(user_id)
        return {"success": True, "message": "User deleted successfully."}