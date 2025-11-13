class User:
    def __init__(self, user_id: str, username: str, email: str):
        self.user_id = user_id
        self.username = username
        self.email = email

    def register(self) -> bool:
        # Logic for registering a new user
        # This would typically involve saving the user to a database
        print(f"Registering user: {self.username} with email: {self.email}")
        return True  # Assume registration is successful

    def login(self) -> bool:
        # Logic for user login
        # This would typically involve checking credentials against a database
        print(f"Logging in user: {self.username}")
        return True  # Assume login is successful

    def logout(self) -> None:
        # Logic for user logout
        print(f"Logging out user: {self.username}")

    def __str__(self):
        return f"User(ID: {self.user_id}, Username: {self.username}, Email: {self.email})"

    def update_email(self, new_email: str) -> None:
        # Logic for updating the user's email
        print(f"Updating email for user: {self.username} to {new_email}")
        self.email = new_email

    def change_username(self, new_username: str) -> None:
        # Logic for changing the user's username
        print(f"Changing username for user: {self.username} to {new_username}")
        self.username = new_username

    def get_user_info(self) -> dict:
        # Return user information as a dictionary
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email
        }