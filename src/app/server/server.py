import sys
import os
import jwt

from src.app.exceptions.GeoServiceException import GeoServiceError
from src.app.exceptions.NotAuthorizedException import NotAuthorizedException
from src.app.exceptions.UserIdAlreadyPartOfCommunity import UserIdAlreadyPartOfCommunity
from src.app.exceptions.UserIdNotFoundInCommunity import UserIdNotFoundInCommunity
from src.app.exceptions.UserWithEmailAlreadyExists import UserWithEmailAlreadyExists
from src.app.models.User import UserType
from src.app.server.create_app import create_app
from src.app.server.decorators import login_required
from src.app.server.utils import generate_jwt_token

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

from src.app.business.GeoService import GeoService
from src.app.business.CommentService import CommentService
from src.app.business.LikeService import LikeService
from src.app.business.PostService import PostService
from src.app.business.CommunityService import CommunityService
from src.app.business.ChatService import ChatService
from src.app.business.MatchService import MatchService
from src.app.business.UserService import UserService
from flask import Flask, jsonify, request

from src.app.exceptions.ChatAlreadyExistsException import ChatAlreadyExistsException
from src.app.exceptions.ChatNotFoundException import ChatNotFoundException
from src.app.exceptions.CommentNotFoundException import CommentNotFoundException
from src.app.exceptions.LikeNotFountException import LikeNotFoundException
from src.app.exceptions.PostNotFoundException import PostNotFoundException
from src.app.exceptions.CommunityAlreadyExistsException import (
    CommunityAlreadyExistsException,
)
from src.app.exceptions.CommunityNotFoundException import CommunityNotFoundException
from src.app.exceptions.MessageNotFoundException import MessageNotFoundException
from src.app.exceptions.SameUserIdException import SameUserIdException
from src.app.exceptions.UserIdNotFoundInMessage import UserIdNotFoundInMessage
from src.app.exceptions.MatchExceptions import (
    MatchNotFoundException,
    UserAlreadyMatchedException,
    NoMoreUsersToMatchException,
)
from src.app.exceptions.UserNotFoundException import UserNotFoundException


# This is our Flask application. In this project, we will keep this file relatively empty
#  and move logic to the interface class or other classes


app = create_app()


# region Post Endpoints
@app.route("/api/community/<community_id>/post/<post_id>", methods=["GET"])
def get_post(community_id: str, post_id: str):
    try:
        post = PostService.get_post_by_id(community_id, post_id)
        return post.to_json(), 200
    except PostNotFoundException:
        return jsonify({"error": "Post not found"}), 404


@app.route("/api/community/<community_id>/post", methods=["POST"])
@login_required
def create_post(community_id: str):
    try:
        post_data = request.json
        post_data["community"] = community_id
        post = PostService.create_post(post_data)
        return (
            jsonify({"message": "Post created successfully", "post": post.to_json()}),
            201,
        )
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/community/<community_id>/post/<post_id>", methods=["PUT"])
@login_required
def update_post(community_id: str, post_id: str):
    try:
        post_data = request.json
        post_data["id"] = post_id
        post_data["community"] = community_id
        post = PostService.update_post(post_id, post_data)
        return (
            jsonify({"message": "Post updated successfully", "post": post.to_json()}),
            200,
        )
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except PostNotFoundException:
        return jsonify({"error": "Post not found"}), 404


@app.route("/api/community/<community_id>/post/<post_id>", methods=["DELETE"])
@login_required
def delete_post(community_id: str, post_id: str):
    try:
        PostService.delete_post(post_id)
        return jsonify({"message": "Post deleted successfully"}), 200
    except PostNotFoundException:
        return jsonify({"error": "Post not found"}), 404

@app.route("/api/community/<community_id>/member/<user_id>", methods=["PUT"])
@login_required
def join_community(community_id: str, user_id: str):
    """Join a community as a registered user, updates the members property of the community"""
    try:
        CommunityService.user_join_community(community_id, user_id)
        return jsonify({"message": "User joined community successfully."}), 200
    except UserIdAlreadyPartOfCommunity as error:
        return jsonify({"error": str(error)}), 400

# endregion


# region Comment Endpoints
@app.route("/api/community/<community_id>/post/<post_id>/comments", methods=["GET"])
def get_post_comments(community_id: str, post_id: str):
    try:
        post = PostService.get_post_by_id(community_id, post_id)
        comments = post.get_comments()
        comments_json = [comment.to_json() for comment in comments]
        return jsonify({"comments": comments_json}), 200
    except PostNotFoundException:
        return jsonify({"error": "Post not found"}), 404


@app.route("/api/community/<community_id>/post/<post_id>/comment/<id>", methods=["GET"])
def get_comment_by_id(community_id: str, post_id: str, id: str):
    try:
        comment = CommentService.get_comment_by_id(id)
        return comment.to_json(), 200
    except CommentNotFoundException:
        return jsonify({"error": "Comment not found"}), 404


@app.route("/api/community/<community_id>/post/<post_id>/comment", methods=["POST"])
@login_required
def create_comment(community_id: str, post_id: str):
    try:
        comment_data = request.json
        comment_data["post_id"] = post_id
        comment_data["community_id"] = community_id
        comment = CommentService.create_comment(comment_data)
        return (
            jsonify(
                {
                    "message": "Comment created successfully",
                    "comment": comment.to_json(),
                }
            ),
            201,
        )
    except PostNotFoundException:
        return jsonify({"error": "Post not found"}), 404
    except CommentNotFoundException:
        return jsonify({"error": "Comment not found"}), 404
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route(
    "/api/community/<community_id>/post/<post_id>/comment/<id>", methods=["DELETE"]
)
@login_required
def delete_comment(community_id: str, post_id: str, id: str):
    try:
        CommentService.delete_comment(id)
        return jsonify({"message": "Comment deleted successfully"}), 200
    except CommentNotFoundException:
        return jsonify({"error": "Comment not found"}), 404

# region Community endpoints
@app.route("/api/community/create", methods=["POST"])
@login_required
def create_community():
    try:
        community_data = request.json
        community = CommunityService.create_community(community_data)
        return (
            jsonify(
                {
                    "message": "Community created successfully",
                    "community": community.to_json(),
                }
            ),
            201,
        )
    except CommunityAlreadyExistsException:
        return jsonify({"error": "Community already exists"}), 400


@app.route("/api/community/<community_id>", methods=["GET"])
def get_community_by_id(community_id: str):
    try:
        community = CommunityService.get_community_by_id(community_id)
        return community.to_json(), 200
    except CommunityNotFoundException:
        return jsonify({"error": "Community not found"}), 404


@app.route("/api/community/<community_id>", methods=["PUT"])
@login_required
def update_community(community_id: str):

    try:
        community_data = request.json
        community_data["id"] = (
            community_id  # community_data['id'] is a string that should not be changed
        )
        community = CommunityService.update_community(community_id, community_data)
        return (
            jsonify(
                {
                    "message": "Community updated successfully",
                    "community": community.to_json(),
                }
            ),
            200,
        )
    except CommunityNotFoundException:
        return jsonify({"error": "Community not found"}), 404


# endregion


# region Like Endpoints
@app.route("/api/community/<community_id>/post/<post_id>/likes", methods=["GET"])
def get_post_likes(community_id: str, post_id: str):
    try:
        post = PostService.get_post_by_id(community_id, post_id)
        likes = post.get_likes()
        likes_json = [like.to_json() for like in likes]
        return jsonify({"likes": likes_json}), 200
    except PostNotFoundException:
        return jsonify({"error": "Post not found"}), 404


@app.route(
    "/api/community/<community_id>/post/<post_id>/comment/<comment_id>/likes",
    methods=["GET"],
)
def get_comment_likes(community_id: str, post_id: str, comment_id: str):
    try:
        comment = CommentService.get_comment_by_id(comment_id)
        likes = comment.get_likes()
        likes_json = [like.to_json() for like in likes]
        return jsonify({"likes": likes_json}), 200
    except CommentNotFoundException:
        return jsonify({"error": "Comment not found"}), 404


@app.route("/api/community/<community_id>/post/<post_id>/like", methods=["POST"])
@login_required
def like_post(community_id: str, post_id: str):
    try:
        data = request.json
        LikeService.like_post(community_id, post_id, data["user_id"])
        return jsonify({"message": "Post liked successfully"}), 200
    except PostNotFoundException:
        return jsonify({"error": "Post not found"}), 404
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/community/<community_id>/post/<post_id>/unlike", methods=["POST"])
@login_required
def unlike_post(community_id: str, post_id: str):
    try:
        data = request.json
        LikeService.unlike_post(community_id, post_id, data["user_id"])
        return jsonify({"message": "Post unliked successfully"}), 200
    except LikeNotFoundException:
        return jsonify({"error": "Like not found"}), 404
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route(
    "/api/community/<community_id>/post/<post_id>/comment/<comment_id>/like",
    methods=["POST"],
)
@login_required
def like_comment(community_id: str, post_id: str, comment_id: str):
    try:
        data = request.json
        LikeService.like_comment(comment_id, data["user_id"])
        return jsonify({"message": "Comment liked successfully"}), 200
    except CommentNotFoundException:
        return jsonify({"error": "Comment not found"}), 404
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route(
    "/api/community/<community_id>/post/<post_id>/comment/<comment_id>/unlike",
    methods=["POST"],
)
@login_required
def unlike_comment(community_id: str, post_id: str, comment_id: str):
    try:
        data = request.json
        LikeService.unlike_comment(comment_id, data["user_id"])
        return jsonify({"message": "Comment unliked successfully"}), 200
    except LikeNotFoundException:
        return jsonify({"error": "Like not found"}), 404
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


# endregion


# region Chat Endpoints
@app.route("/api/<sender_id>/chat/<receiver_id>", methods=["POST"])
def post_new_chat(sender_id: str, receiver_id: str):
    """Post request to create a chat between two matched user ids and return the chat"""
    try:
        chat = ChatService.create_chat(sender_id, receiver_id)
        return jsonify({"Chat": chat.to_json()}), 200
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except ChatAlreadyExistsException as error:
        return jsonify({"error": str(error)}), 400
    except SameUserIdException as error:
        return jsonify({"error": str(error)}), 400
    except MatchNotFoundException as error:
        return jsonify({"error": str(error)}), 400


@app.route("/api/chat/<chat_id>", methods=["GET"])
def get_chat(chat_id: str):
    """Get request to get a chat between two users by chat id and return the chat"""
    try:
        chat = ChatService.get_chat(chat_id)
        return jsonify({"Chat": chat.to_json()}), 200
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except ChatNotFoundException as error:
        return jsonify({"error": str(error)}), 404


@app.route("/api/chat/<chat_id>/messages", methods=["POST"])
def post_message_to_chat(chat_id: str):
    """Post request to send a message from sender to the receiver
    sender_id: str, receiver_id: str, content: str,
    and optionally id -> Sent via JSON body in the request."""
    try:
        data = request.json
        id = data.get("id", None)  # If set, we use id, otherwise None
        message = ChatService.send_message(
            chat_id, data["sender_id"], data["receiver_id"], data["content"], id
        )
        return jsonify({"Message": message.to_json()}), 200
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except ChatNotFoundException as error:
        return jsonify({"error": str(error)}), 404


@app.route("/api/chat/<chat_id>/messages", methods=["GET"])
def get_messages_from_chat(chat_id: str):
    """Get request to retrieve the messages from the chat id"""
    try:
        messages = ChatService.get_messages_by_chat_id(chat_id)
        return jsonify({"Messages": [message.to_json() for message in messages]}), 200
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except MessageNotFoundException as error:
        return jsonify({"error": str(error)}), 404


@app.route("/api/chat/<chat_id>/<user_id>/messages/seen", methods=["GET"])
def get_messages_from_chat_seen(chat_id: str, user_id: str):
    """Get request to retrieve the messages from the chat id and set to seen"""
    try:
        messages = ChatService.get_messages_by_chat_id_seen(chat_id, user_id)
        return jsonify({"Messages": [message.to_json() for message in messages]}), 200
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except MessageNotFoundException as error:
        return jsonify({"error": str(error)}), 404
    except UserIdNotFoundInMessage as error:
        return jsonify({"error": str(error)}), 404


@app.route("/api/chat/<chat_id>/message/<message_id>", methods=["PATCH"])
def patch_message(chat_id: str, message_id: str):
    """Patch a message content with new content"""
    try:
        data = request.json
        message = ChatService.edit_message(chat_id, message_id, data["content"])
        return jsonify({"Message": message.to_json()}), 200
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except MessageNotFoundException as error:
        return jsonify({"error": str(error)}), 404


@app.route("/api/chat/<chat_id>/message/<message_id>", methods=["DELETE"])
def delete_message(chat_id: str, message_id: str):
    """Delete a message by the message id"""
    try:
        message = ChatService.delete_message(chat_id, message_id)
        return jsonify({"Message": message.to_json()}), 200
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except MessageNotFoundException as error:
        return jsonify({"error": str(error)}), 404

@app.route("/api/<sender_id>/chat/<receiver_id>/community/<community_id>", methods=["POST"])
def post_community_chat(sender_id: str, receiver_id: str, community_id: str):
    """Create a chat between two community members, no match required"""
    try:
        chat = ChatService.create_community_chat(sender_id, receiver_id, community_id)
        return jsonify({"Chat": chat.to_json()}), 200
    except CommunityNotFoundException as _:
        return jsonify({"error": "Community not found."}), 404
    except ChatAlreadyExistsException as error:
        return jsonify({"error": str(error)}), 400
    except SameUserIdException as error:
        return jsonify({"error": str(error)}), 400
    except UserIdNotFoundInCommunity as error:
        return jsonify({"error": str(error)}), 404

# endregion

# region Matching Endpoints


@app.route("/api/matches/<string:user_id>", methods=["GET"])
@login_required
def get_potential_matches(user_id: str):
    """
    Get potential matches for a user.
    """
    try:
        potential_matches = MatchService.find_potential_matches(user_id)
        return (
            jsonify(
                {
                    "status": "success",
                    "matches": [match.to_dict() for match in potential_matches],
                }
            ),
            200,
        )
    except NoMoreUsersToMatchException as err:
        return jsonify({"status": "error", "message": str(err)}), 404
    except Exception as err:
        return (
            jsonify({"status": "error", "message": "An unexpected error occurred."}),
            500,
        )


@app.route(
    "/api/matches/<string:user_id>/swipe-right/<string:target_id>", methods=["POST"]
)
@login_required
def swipe_right(user_id: str, target_id: str):
    """
    Handle user swiping right (expressing interest).
    """
    try:
        match = MatchService.swipe_right(user_id, target_id)
        return (
            jsonify(
                {
                    "status": "success",
                    "message": "Swiped right successfully.",
                    "match": match.to_dict(),
                }
            ),
            200,
        )
    except UserAlreadyMatchedException as err:
        return jsonify({"status": "error", "message": str(err)}), 400
    except Exception as err:
        return (
            jsonify({"status": "error", "message": "An unexpected error occurred."}),
            500,
        )


@app.route(
    "/api/matches/<string:user_id>/swipe-left/<string:target_id>", methods=["POST"]
)
@login_required
def swipe_left(user_id: str, target_id: str):
    """
    Handle user swiping left (dismissing).
    """
    try:
        match = MatchService.swipe_left(user_id, target_id)
        return (
            jsonify(
                {
                    "status": "success",
                    "message": "Swiped left successfully.",
                    "match": match.to_dict(),
                }
            ),
            200,
        )
    except MatchNotFoundException as err:
        return jsonify({"status": "error", "message": str(err)}), 404
    except Exception as err:
        return (
            jsonify({"status": "error", "message": "An unexpected error occurred."}),
            500,
        )


@app.route("/api/matches/<string:user_id>/check/<string:target_id>", methods=["GET"])
@login_required
def check_if_matched(user_id: str, target_id: str):
    """
    Check if two users have matched.
    """
    try:
        match = MatchService.check_match(user_id, target_id)
        if match.user_swiped_right and match.target_swiped_right:
            return (
                jsonify(
                    {
                        "status": "success",
                        "message": "It's a match!",
                        "match": match.to_dict(),
                    }
                ),
                200,
            )
        return (
            jsonify(
                {
                    "status": "success",
                    "message": "No match yet.",
                    "match": match.to_dict(),
                }
            ),
            200,
        )
    except MatchNotFoundException as err:
        return jsonify({"status": "error", "message": str(err)}), 404
    except Exception as err:
        return (
            jsonify({"status": "error", "message": "An unexpected error occurred."}),
            500,
        )


@app.route("/api/matches/<string:user_id>/list", methods=["GET"])
@login_required
def get_match_list(user_id: str):
    """
    Get the match list for a user.
    """
    try:
        match_list = MatchService.get_match_list(user_id)
        return (
            jsonify(
                {
                    "status": "success",
                    "matches": [match.to_dict() for match in match_list],
                }
            ),
            200,
        )
    except Exception as err:
        return (
            jsonify({"status": "error", "message": "An unexpected error occurred."}),
            500,
        )


@app.route("/api/matches/<string:user_id>/block/<string:target_id>", methods=["POST"])
@login_required
def block_match(user_id: str, target_id: str):
    """
    Block a match.
    """
    try:
        match = MatchService.block_match(user_id, target_id)
        return (
            jsonify(
                {
                    "status": "success",
                    "message": "Match blocked successfully.",
                    "match": match.to_dict(),
                }
            ),
            200,
        )
    except MatchNotFoundException as err:
        return jsonify({"status": "error", "message": str(err)}), 404
    except Exception as err:
        return (
            jsonify({"status": "error", "message": "An unexpected error occurred."}),
            500,
        )


@app.route("/api/matches/<string:user_id>/remove/<string:target_id>", methods=["DELETE"])
@login_required
def remove_match(user_id: str, target_id: str):
    """
    Remove a match.
    """
    try:
        MatchService.remove_match(user_id, target_id)
        return (
            jsonify({"status": "success", "message": "Match removed successfully."}),
            200,
        )
    except MatchNotFoundException as err:
        return jsonify({"status": "error", "message": str(err)}), 404
    except Exception as err:
        return (
            jsonify({"status": "error", "message": "An unexpected error occurred."}),
            500,
        )


# endregion


# region User Endpoints
@app.route("/api/users/register", methods=["POST"])
def register_user():
    try:
        user_data = request.get_json()
        user_type = user_data.get("user_type", UserType.USER.value)
        user = UserService.register_user(
            user_data["username"],
            user_data["email"],
            user_data["password"],
            user_data["age"],
            user_data["country"],
            user_data["town"],
            user_data["tags"],
            user_data["zip_code"],
            user_type,
            user_data["latitude"],
            user_data["longitude"]
        )
        return (
            jsonify(
                {"message": "User registered successfully", "user": user.to_json()}
            ),
            201,
        )
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except UserWithEmailAlreadyExists as e:
        return jsonify({"error": str(e)}), 422


@app.route("/api/users/login", methods=["POST"])
def login_user():
    try:
        user_data = request.get_json()
        user = UserService.authenticate_user(user_data["email"], user_data["password"])
        token = generate_jwt_token(app, user.id)

        response = jsonify(
            {"message": "User authenticated successfully", "user": user.to_json()}
        )

        # Set the token in a secure HTTP-only cookie
        response.set_cookie(
            "token", token, httponly=True, secure=True, samesite="Strict"
        )
        return response, 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/users/<user_id>/min-tags", methods=["PUT"])
@login_required  # Ensure the user is logged in to make this change
def update_min_tags(user_id):
    """
    Update the user's minimum tags required for matching.
    """
    try:
        # Get the data from the request body
        data = request.get_json()

        # Extract the new minimum tags required from the request
        min_tags_required = data.get("min_tags_required")
        
        # Validate that min_tags_required is provided and is a valid integer
        if min_tags_required is None or not isinstance(min_tags_required, int):
            return jsonify({"error": "min_tags_required must be a valid integer"}), 400
        
        # Use the UserService to update the user's min_tags_required
        user = UserService.set_min_tags_for_matching(user_id, min_tags_required)
        
        # Return a success message with the updated user data
        return jsonify({
            "message": "Minimum tags required updated successfully",
            "user": user.to_json()
        }), 200
    except UserNotFoundException as e:
        return jsonify({"error": str(e)}), 404
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.route("/api/users/<user_id>", methods=["PUT"])
@login_required
def update_user(user_id):
    try:
        user_data = request.get_json()
        user = UserService.update_profile(user_id, **user_data)
        return (
            jsonify({"message": "User updated successfully", "user": user.to_json()}),
            200,
        )
    except UserNotFoundException as e:
        return jsonify({"error": str(e)}), 404


@app.route("/api/users/change-password", methods=["POST"])
def change_password():
    """Change the password for a user."""
    try:
        user_data = request.get_json()
        UserService.change_password(user_data)
        return jsonify({"message": "Password changed successfully"}), 200
    except UserNotFoundException:
        return jsonify({"error": "User not found."}), 404
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/users/<user_id>", methods=["DELETE"])
@login_required
def delete_user(user_id):
    try:
        # Get the user_id from the token
        token = request.cookies.get("token")
        data = jwt.decode(token, app.config["SECRET_KEY"], algorithms=["HS256"])
        auth_user_id = data["user_id"]
        UserService.delete_user(user_id, auth_user_id)
        return jsonify({"message": "User deleted successfully"}), 200
    except UserNotFoundException as e:
        return jsonify({"error": str(e)}), 404
    except NotAuthorizedException as e:
        return jsonify({"error": str(e)}), 403

@app.route("/api/users/<user_id>/radius", methods=["GET"])
def find_users_within_radius(user_id: int):
    """Find users that are within the radius of the user_id"""
    try:
        users = UserService.get_users_within_radius(user_id)
        return jsonify({"users": [user.to_json() for user in users]}), 200
    except ValueError as e:
        return jsonify({"error": str(e)})

# endregion

# region GeoService Endpoints
# Load environment variables from .env file
from dotenv import load_dotenv
load_dotenv()

# Fetch the API key from the environment
API_KEY = os.getenv("GEOAPIFY_API_KEY")

# Initialize the GeoService with the API key
geo_service = GeoService(api_key=API_KEY)

@app.route("/api/geo/location", methods=["GET"])
def get_location_by_country_zip():
    """
    Fetches locations based on country and/or postal code
    Query Parameters:
        - country: Country code (ISO 3166-1 alpha-2)
        - postal_code: Postal code
    """
    try:
        # Get query parameters
        country = request.args.get("country")
        postal_code = request.args.get("postal_code")
        
        # Fetch locations using GeoService
        locations = geo_service.get_location_by_country_zip(country=country, postal_code=postal_code)
        
        return jsonify({"locations": locations}), 200
    except GeoServiceError as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/geo/coordinates", methods=["GET"])
def get_radius_by_country_zip():
    """
    Fetches the radius based on the country and/or postal code
    Query Params:
        - country: Country Code (ISO 3166-1 alpha-2)
        - postal_code: Postal Code
    On success returns a tuple -> A tuple containing latitude, longitude, and radius (in km)
    """
    try:
        # Get query params
        user_data = request.get_json()
        country = user_data["country"]
        postal_code = user_data["zip"]

        if not country or not postal_code:
            return jsonify({
                "error": 
                "Both 'country' and 'postal_code' query parameters are required"
            }), 400

        # Fetch latitude, longitude and radius using GeoService
        latitude, longitude = geo_service.get_location_radius(
                country=country,
                postal_code=postal_code
        )

        # Return the result as JSON
        return jsonify({"coordinates": {"latitude": latitude,"longitude": longitude}}), 200

    except GeoServiceError as e:
        return jsonify({"error": str(e)}), 500
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":  # pragma: no cover.
    app.run(debug=True)
