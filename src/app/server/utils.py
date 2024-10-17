from datetime import date, datetime, timedelta, timezone
import jwt


def json_serial(obj):
    """
    JSON serializer for objects that are not serializable by default.

    This function provides a custom serializer for objects that are not serializable by the default
    JSON encoder. It handles `datetime` and `date` objects by converting them to ISO format strings.

    Args:
        obj: The object to serialize. Expected to be a `datetime` or `date` object.

    Returns:
        str: The ISO 8601 formatted string representation of the date or datetime object.

    Raises:
        TypeError: If the object is not of a serializable type (i.e., not `datetime` or `date`).
    """

    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    raise TypeError("Type %s not serializable" % type(obj))


def generate_jwt_token(app, user_id: str):
    """
    Generates a JSON Web Token (JWT) for a user.

    This function creates a JWT token for the provided user ID, with an expiration time of 24 hours.
    The token is signed using the secret key stored in the application's configuration.

    Args:
        app: The Flask app instance, used to retrieve the secret key.
        user_id (str): The unique identifier of the user for whom the token is generated.

    Returns:
        str: The generated JWT token.

    Raises:
        Any exceptions related to JWT encoding, if the secret key or token generation fails.
    """

    return jwt.encode(
        {"user_id": user_id, "exp": datetime.now(timezone.utc) + timedelta(hours=24)},
        app.config["SECRET_KEY"],
        algorithm="HS256",
    )
