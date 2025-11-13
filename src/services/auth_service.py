class AuthService:
    def __init__(self, user_repository):
        self.user_repository = user_repository

    def register(self, username, email, password):
        if self.user_repository.find_by_email(email):
            raise ValueError("Email already registered.")
        user_id = self.user_repository.generate_user_id()
        user = User(user_id=user_id, username=username, email=email, password=password)
        self.user_repository.save(user)
        return user

    def login(self, email, password):
        user = self.user_repository.find_by_email(email)
        if user and user.password == password:
            return user
        raise ValueError("Invalid email or password.")

    def logout(self, user):
        # Logic for logging out the user (e.g., clearing session)
        pass

    def change_password(self, user, old_password, new_password):
        if user.password != old_password:
            raise ValueError("Old password is incorrect.")
        user.password = new_password
        self.user_repository.update(user)

    def reset_password(self, email, new_password):
        user = self.user_repository.find_by_email(email)
        if not user:
            raise ValueError("Email not found.")
        user.password = new_password
        self.user_repository.update(user)

    def delete_account(self, user):
        self.user_repository.delete(user.user_id)

class User:
    def __init__(self, user_id, username, email, password):
        self.user_id = user_id
        self.username = username
        self.email = email
        self.password = password

class UserRepository:
    def __init__(self):
        self.users = {}

    def find_by_email(self, email):
        return self.users.get(email)

    def save(self, user):
        self.users[user.email] = user

    def update(self, user):
        self.users[user.email] = user

    def delete(self, user_id):
        user = next((u for u in self.users.values() if u.user_id == user_id), None)
        if user:
            del self.users[user.email]

    def generate_user_id(self):
        return str(len(self.users) + 1)  # Simple ID generation logic

# Example usage
if __name__ == "__main__":
    user_repo = UserRepository()
    auth_service = AuthService(user_repo)

    # Register a new user
    new_user = auth_service.register("JohnDoe", "john@example.com", "securepassword")
    print(f"User registered: {new_user.username}")

    # Login
    logged_in_user = auth_service.login("john@example.com", "securepassword")
    print(f"User logged in: {logged_in_user.username}")

    # Change password
    auth_service.change_password(logged_in_user, "securepassword", "newsecurepassword")
    print("Password changed successfully.")

    # Reset password
    auth_service.reset_password("john@example.com", "resetpassword")
    print("Password reset successfully.")

    # Delete account
    auth_service.delete_account(logged_in_user)
    print("User account deleted.")