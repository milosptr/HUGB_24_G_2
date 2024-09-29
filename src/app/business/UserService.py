import bcrypt

from src.app.business.DataService import DataService
from src.app.models.User import User
from src.app.exceptions.UserNotFoundException import UserNotFoundException
from src.app.exceptions.UserWithEmailAlreadyExists import UserWithEmailAlreadyExists


class UserService:
    @staticmethod
    def get_user_by_id(user_id):
        """
        Returns a user by their ID.
        """
        users = DataService.load(User)
        for user in users:
            if user.id == user_id:
                return user
        raise UserNotFoundException(f"User with id {user_id} not found.")

    @staticmethod
    def hash_password(password):
        """
        Hashes a password using bcrypt.
        :param decode: bool - whether to decode the hashed password to a string
        :param password: str - password to hash
        :return: str - hashed password
        """
        # Adding the salt to password
        salt = bcrypt.gensalt()
        # converting password to array of bytes
        password_bytes = password.encode("utf-8")
        # hashing the password
        hashed = bcrypt.hashpw(password_bytes, salt)

        return hashed.decode("utf-8")

    @staticmethod
    def verify_password(password, hashed_password):
        """
        Verifies a password against a hashed password using bcrypt.
        :param password: str - password to verify
        :param hashed_password: str - hashed password to verify against
        :return: bool - True if the password is correct, False otherwise
        """

        return bcrypt.checkpw(password.encode("utf-8"), hashed_password.encode("utf-8"))

    @staticmethod
    def register_user(username, email, password, age, country, town, tags):
        """
        Registers a new user in the system.
        """
        # Validate the user data fields
        UserService.validate_user_fields(username, email, password, age, country, town)

        # Check if the user already exists by email
        if DataService.exists(User, email=email):
            raise UserWithEmailAlreadyExists(f"User with email {email} already exists.")

        # Hash the password
        password = UserService.hash_password(password)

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
            if user.email == email and UserService.verify_password(
                password, user.password
            ):
                return user
        raise ValueError("Invalid email or password.")

    @staticmethod
    def update_profile(user_id, **kwargs):
        """
        Updates the user's profile.
        """
        users = DataService.load(User)

        # remove password from the update fields
        if "password" in kwargs:
            del kwargs["password"]

        for user in users:
            if user.id == user_id:
                for key, value in kwargs.items():
                    setattr(user, key, value)
                DataService.update(user)
                return user
        raise UserNotFoundException(f"User with id {user_id} not found.")

    @staticmethod
    def change_password(user_id: str, request: dict):
        """
        Changes the user's password.
        :param user_id: str - the user's ID
        :param request: - the request object containing the old and new password
        :return: bool - True if the password was changed successfully, False otherwise
        """
        users = DataService.load(User)

        # Validate fields
        if "old_password" not in request or "new_password" not in request:
            raise ValueError("Invalid request. Missing required fields.")

        for user in users:
            if user.id == user_id:
                if UserService.verify_password(request["old_password"], user.password):
                    user.password = UserService.hash_password(request["new_password"])
                    DataService.update(user)
                    return True
                raise ValueError("Invalid old password.")
        raise UserNotFoundException(f"User with id {user_id} not found.")

    @staticmethod
    def delete_user(user_id):
        """
        Deletes a user by their ID.
        """
        if DataService.delete_by_id(User, user_id):
            return True
        raise UserNotFoundException(f"User with id {user_id} not found.")

    @staticmethod
    def validate_user_fields(username, email, password, age, country, town):
        """
        Validates the user data fields.
        """
        if not username:
            raise ValueError("Username is required.")
        if not email:
            raise ValueError("Email is required.")
        if not password:
            raise ValueError("Password is required.")
        if not age:
            raise ValueError("Age is required.")
        if not country:
            raise ValueError("Country is required.")
        if not town:
            raise ValueError("Town is required.")
        return True
