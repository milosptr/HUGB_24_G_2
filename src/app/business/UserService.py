from src.app.business.DataService import DataService
from src.app.models.User import User
from src.app.exceptions.UserNotFoundException import UserNotFoundException
from src.app.exceptions.UserWithEmailAlreadyExists import UserWithEmailAlreadyExists


class UserService:
    @staticmethod
    def register_user(username, email, password, age, country, town, tags):
        """
        Registers a new user in the system.
        """
        # Check if the user already exists by email
        if DataService.exists(User, email=email):
            raise UserWithEmailAlreadyExists(f"User with email {email} already exists.")

        # Create a new user object
        user = User(username, email, password, age, country, town, tags)
        DataService.save(user)
        return user

    @staticmethod
    def authenticate_user(email, password):
        """
        Authenticates a user by their email and password.
        """
        users = DataService.load(User)
        for user in users:
            if user.email == email and user.password == password:
                return user
        raise ValueError("Invalid email or password.")

    @staticmethod
    def update_profile(user_id, **kwargs):
        """
        Updates the user's profile.
        """
        users = DataService.load(User)
        for user in users:
            if user.id == user_id:
                for key, value in kwargs.items():
                    setattr(user, key, value)
                DataService.update(user)
                return user
        raise UserNotFoundException(f"User with id {user_id} not found.")

    @staticmethod
    def delete_user(user_id):
        """
        Deletes a user by their ID.
        """
        if DataService.delete_by_id(User, user_id):
            return True
        raise UserNotFoundException(f"User with id {user_id} not found.")
