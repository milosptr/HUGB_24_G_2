import bcrypt

from src.app.business.DataService import DataService
from src.app.exceptions.NotAuthorizedException import NotAuthorizedException
from src.app.models.User import User, UserType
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
    def register_user(
        username,
        email,
        password,
        age,
        country,
        town,
        tags,
        zip_code,
        user_type=UserType.USER.value,
    ):
        """
        Registers a new user in the system.
        """
        # Validate the user data fields
        UserService.validate_user_fields(
            username, email, password, age, country, town, zip_code
        )

        # Check if the user already exists by email
        if DataService.exists(User, email=email):
            raise UserWithEmailAlreadyExists(f"User with email {email} already exists.")

        # Hash the password
        password = UserService.hash_password(password)

        # Create a new user object
        user = User(
            username=username,
            email=email,
            password=password,
            age=age,
            country=country,
            town=town,
            tags=tags,
            zip_code=zip_code,
            user_type=user_type,
        )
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
    def change_password(request: dict):
        """
        Changes the user's password.
        :param request: - the request object containing the old and new password
        :return: Returns bool if the password was changed successfully, otherwise raise an error
        """
        users = DataService.load(User)

        # Validate fields
        if (
            "old_password" not in request
            or "new_password" not in request
            or "email" not in request
        ):
            raise ValueError("Invalid request. Missing required fields.")

        for user in users:
            if user.email == request["email"]:
                if UserService.verify_password(request["old_password"], user.password):
                    user.password = UserService.hash_password(request["new_password"])
                    DataService.update(user)
                    return True
                raise ValueError("Invalid old password.")
        raise UserNotFoundException(f"User with {request['email']} not found.")

    @staticmethod
    def delete_user(user_id: str, auth_user_id: str):
        """
        Deletes a user by their ID.
        """
        from src.app.models.User import UserType

        authenticated_user = UserService.get_user_by_id(auth_user_id)
        is_user = authenticated_user.type == UserType.USER.value

        if is_user and authenticated_user.id != user_id:
            raise NotAuthorizedException("You are not authorized to delete this user.")
        if DataService.delete_by_id(User, user_id):
            return True
        raise UserNotFoundException(f"User with id {user_id} not found.")

    @staticmethod
    def validate_user_fields(username, email, password, age, country, town, zip_code):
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
        if not zip_code:
            raise ValueError("ZIP is required.")
        return True


    @staticmethod
    def set_min_tags_for_matching(user_id, min_tags_required):
        """
        Updates the minimum number of tags a user requires for matching.
        """
        # Fetch the user by ID
        user = UserService.get_user_by_id(user_id)

        # Set the new minimum tags required value
        user.min_tags_required = min_tags_required

        # Save the updated user data
        DataService.update(user)

        return user
