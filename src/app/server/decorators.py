from functools import wraps
from flask import request, jsonify
import jwt

from src.app.exceptions.UserNotFoundException import UserNotFoundException


def login_required(f):
    """
    Decorator to ensure that a user is logged in before accessing a route.
    """
    from src.app.server.create_app import create_app
    from src.app.business.UserService import UserService

    app = create_app()

    @wraps(f)
    def decorated(*args, **kwargs):
        token = None

        # Get token from the Authorization header
        if "Authorization" in request.headers:
            auth_header = request.headers["Authorization"]
            if auth_header and auth_header.split()[0] == "Bearer":
                token = auth_header.split()[1]

        # Get token from cookies
        if not token and "token" in request.cookies:
            token = request.cookies.get("token")

        if not token:
            return jsonify({"error": "Token is missing!"}), 401

        try:
            data = jwt.decode(token, app.config["SECRET_KEY"], algorithms=["HS256"])
            UserService.get_user_by_id(data["user_id"])
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token has expired!"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Invalid token!"}), 401
        except UserNotFoundException as e:
            return jsonify({"error": str(e)}), 401

        return f(*args, **kwargs)

    return decorated
