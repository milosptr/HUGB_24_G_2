from flask import Flask


def create_app():
    """
    Creates and configures a Flask application instance.

    This function sets up the Flask application with default configurations, including
    a secret key used for session management. The secret key is hard-coded in this example
    but should be securely stored (e.g., in an environment variable) in a production environment.

    Returns:
        Flask: A configured Flask application instance.

    Notes:
        - The secret key is necessary for using sessions and securely signing cookies in Flask.
        - In production, replace the hard-coded secret key with a secure, environment-specific key,
          such as one stored in a `.env` file or environment variable.
    """
    app = Flask(__name__)

    # Set the secret key for session management and secure cookies.
    # WARNING: In production, this key should be securely stored and not hard-coded.
    app.config["SECRET_KEY"] = "hJ8K4Lm9Np2Qs7VwXyZ3aBcD5eFg6HiJkL1mNoPqRsT"

    return app
