import bcrypt

from src.app.business.DataService import DataService
from src.app.exceptions.NotAuthorizedException import NotAuthorizedException
from src.app.models.User import User, UserType
from src.app.exceptions.UserNotFoundException import UserNotFoundException
from src.app.exceptions.UserWithEmailAlreadyExists import UserWithEmailAlreadyExists


class UserService:
    """
    Service class for managing User objects.

    This class provides methods for user management, including registration, authentication,
    password management, profile updates, and user deletion.
    """

    @staticmethod
    def get_user_by_id(user_id: str) -> User:
        """
        Retrieves a user by their unique ID.

        Args:
            user_id (str): The unique ID of the user to retrieve.

        Returns:
            User: The User object with the specified ID.

        Raises:
            UserNotFoundException: If no user with the given ID is found.
        """
        users = DataService.load(User)
        for user in users:
            if user.id == user_id:
                return user
        raise UserNotFoundException(f"User with id {user_id} not found.")

    @staticmethod
    def hash_password(password: str) -> str:
        """
        Hashes a password using bcrypt.

        Args:
            password (str): The plaintext password to hash.

        Returns:
            str: The hashed password.
        """
        # Generate a salt and hash the password.
        salt = bcrypt.gensalt()
        password_bytes = password.encode("utf-8")
        hashed = bcrypt.hashpw(password_bytes, salt)
        return hashed.decode("utf-8")

    @staticmethod
    def verify_password(password: str, hashed_password: str) -> bool:
        """
        Verifies a password against its hashed counterpart using bcrypt.

        Args:
            password (str): The plaintext password to verify.
            hashed_password (str): The hashed password to verify against.

        Returns:
            bool: True if the password matches, False otherwise.
        """
        return bcrypt.checkpw(password.encode("utf-8"), hashed_password.encode("utf-8"))

    @staticmethod
    def register_user(
        username: str,
        email: str,
        password: str,
        age: int,
        country: str,
        town: str,
        tags: list,
        zip_code: str,
        user_type: str = UserType.USER.value,
        latitude=0,
        longitude=0
    ) -> User:
        """
        Registers a new user in the system.

        This method validates user data, checks if the email is already registered,
        hashes the password, and saves the new user.

        Args:
            username (str): The username of the user.
            email (str): The email address of the user.
            password (str): The plaintext password of the user.
            age (int): The age of the user.
            country (str): The country of the user.
            town (str): The town of the user.
            tags (list): A list of tags associated with the user.
            zip_code (str): The ZIP code of the user's location.
            user_type (str, optional): The type of user (default is regular user).

        Returns:
            User: The newly created User object.

        Raises:
            UserWithEmailAlreadyExists: If a user with the same email already exists.
            ValueError: If any required field is missing or invalid.
        """
        UserService.validate_user_fields(
            username, email, password, age, country, town, zip_code
        )

        # Check if the email is already in use.
        if DataService.exists(User, email=email):
            raise UserWithEmailAlreadyExists(f"User with email {email} already exists.")

        # Hash the password and create the new user.
        password = UserService.hash_password(password)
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
            latitude=latitude,
            longitude=longitude
        )
        DataService.save(user)
        return user

    @staticmethod
    def authenticate_user(email: str, password: str) -> User:
        """
        Authenticates a user by verifying their email and password.

        Args:
            email (str): The email address of the user.
            password (str): The plaintext password of the user.

        Returns:
            User: The authenticated User object if the credentials are valid.

        Raises:
            ValueError: If the email or password is incorrect.
        """
        users = DataService.load(User)
        for user in users:
            if user.email == email and UserService.verify_password(
                password, user.password
            ):
                return user
        raise ValueError("Invalid email or password.")

    @staticmethod
    def update_profile(user_id: str, **kwargs) -> User:
        """
        Updates the profile of an existing user.

        This method allows updating a user's profile fields (excluding the password)
        and saves the updated data to the database.

        Args:
            user_id (str): The unique ID of the user.
            **kwargs: Key-value pairs representing the fields to update.

        Returns:
            User: The updated User object.

        Raises:
            UserNotFoundException: If no user with the given ID is found.
        """
        users = DataService.load(User)

        # Remove password from the fields to be updated.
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
    def change_password(request: dict) -> bool:
        """
        Changes a user's password.

        Args:
            request (dict): A dictionary containing the user's email, old password, and new password.

        Returns:
            bool: True if the password is successfully changed.

        Raises:
            ValueError: If the old password is incorrect or required fields are missing.
            UserNotFoundException: If no user with the given email is found.
        """
        users = DataService.load(User)

        # Validate required fields in the request.
        if (
            "old_password" not in request
            or "new_password" not in request
            or "email" not in request
        ):
            raise ValueError("Invalid request. Missing required fields.")
        
        for user in users:
            if user.email == request["email"]:
                if UserService.verify_password(request["old_password"], user.password):
                    # Update the user's password
                    user.password = UserService.hash_password(request["new_password"])
                    
                    # Persist the updated user
                    DataService.update(user)
                    return True
                raise ValueError("Invalid old password.")
        
        raise UserNotFoundException(f"User with {request['email']} not found.")


    @staticmethod
    def delete_user(user_id: str, auth_user_id: str) -> bool:
        """
        Deletes a user by their ID.

        This method checks if the authenticated user has the necessary authorization
        to delete another user and removes the user from the system.

        Args:
            user_id (str): The unique ID of the user to be deleted.
            auth_user_id (str): The unique ID of the authenticated user performing the deletion.

        Returns:
            bool: True if the user is successfully deleted.

        Raises:
            NotAuthorizedException: If the authenticated user is not authorized to delete the user.
            UserNotFoundException: If no user with the given ID is found.
        """
        from src.app.models.User import UserType

        authenticated_user = UserService.get_user_by_id(auth_user_id)
        is_user = authenticated_user.type == UserType.USER.value

        # Check if the user is authorized to delete the target user.
        if is_user and authenticated_user.id != user_id:
            raise NotAuthorizedException("You are not authorized to delete this user.")
        if DataService.delete_by_id(User, user_id):
            return True
        raise UserNotFoundException(f"User with id {user_id} not found.")

    @staticmethod
    def validate_user_fields(
        username: str,
        email: str,
        password: str,
        age: int,
        country: str,
        town: str,
        zip_code: str,
    ) -> bool:
        """
        Validates the fields required for user registration.

        Args:
            username (str): The username of the user.
            email (str): The email address of the user.
            password (str): The plaintext password of the user.
            age (int): The age of the user.
            country (str): The country of the user.
            town (str): The town of the user.
            zip_code (str): The ZIP code of the user's location.

        Returns:
            bool: True if all fields are valid.

        Raises:
            ValueError: If any required field is missing or invalid.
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
            raise ValueError("ZIP code is required.")
        return True

    @staticmethod
    def get_users_within_radius(user_id: int) -> list[User]:
        """With a user as the parameter, find all other users within a 50km radius of this user"""
        user_to_compare = UserService.get_user_by_id(user_id) # Start by getting the user object
        users: list[User] = DataService.load(User)
        users_within_radius: list[User] = []
        for user in users:
            if user_to_compare.is_within_radius(user) and user_id != user.id:
                users_within_radius.append(user)
        return users_within_radius


    @staticmethod
    def set_min_tags_for_matching(user_id: str, min_tags_required: int) -> User:
        """
        Updates the minimum number of tags required for matching.

        Args:
            user_id (str): The unique ID of the user.
            min_tags_required (int): The minimum number of tags the user requires for matching.

        Returns:
            User: The updated User object.
        """
        # Fetch the user by ID.
        user = UserService.get_user_by_id(user_id)

        # Update the user's minimum tags required for matching.
        user.min_tags_required = min_tags_required

        # Save the updated user data.
        DataService.update(user)

        return user
