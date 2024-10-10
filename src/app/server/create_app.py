from flask import Flask


def create_app():
    """Create a Flask application instance."""
    app = Flask(__name__)
    # Set the secret key to enable session storage in Flask
    # NOTE: This is not secure and should be changed in a production environment stored in a .env file
    # but for the sake of this project, we will keep it simple
    app.config["SECRET_KEY"] = "hJ8K4Lm9Np2Qs7VwXyZ3aBcD5eFg6HiJkL1mNoPqRsT"
    return app
