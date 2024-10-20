from functools import wraps
from flask import request, jsonify
import jwt

from src.app.exceptions.UserNotFoundException import UserNotFoundException


def login_required(f):
    """
    Decorator to ensure that a user is authenticated before accessing a route.

    This decorator checks if a valid JWT (JSON Web Token) is provided in the request headers
    (via the 'Authorization' header) or cookies. If a valid token is present, the user is authenticated,
    and the original function is executed. If not, the decorator returns an error response
    indicating the issue (missing token, expired token, invalid token, or user not found).

    Args:
        f (function): The route function to be wrapped by the decorator.

    Returns:
        function: The wrapped function that checks authentication before executing the route.

    Raises:
        401 Unauthorized: If the token is missing, invalid, or expired, or if the user cannot be found.
    """
    from src.app.server.create_app import create_app
    from src.app.business.UserService import UserService

    app = create_app()

    @wraps(f)
    def decorated(*args, **kwargs):
        token = None

        # Attempt to retrieve token from the Authorization header.
        if "Authorization" in request.headers:
            auth_header = request.headers["Authorization"]
            # Ensure the Authorization header uses Bearer token format.
            if auth_header and auth_header.split()[0] == "Bearer":
                token = auth_header.split()[1]

        # If token is not found in headers, check if it's stored in cookies.
        if not token and "token" in request.cookies:
            token = request.cookies.get("token")

        # If no token is found, return an error response.
        if not token:
            return jsonify({"error": "Token is missing!"}), 401

        try:
            # Decode the JWT token using the application's secret key.
            data = jwt.decode(token, app.config["SECRET_KEY"], algorithms=["HS256"])

            # Verify that the user associated with the token exists.
            UserService.get_user_by_id(data["user_id"])

        except jwt.ExpiredSignatureError:
            # Handle expired token case.
            return jsonify({"error": "Token has expired!"}), 401
        except jwt.InvalidTokenError:
            # Handle invalid token case.
            return jsonify({"error": "Invalid token!"}), 401
        except UserNotFoundException as e:
            # Handle case where user does not exist.
            return jsonify({"error": str(e)}), 401

        # If authentication is successful, proceed with the original function.
        return f(*args, **kwargs)

    return decorated
