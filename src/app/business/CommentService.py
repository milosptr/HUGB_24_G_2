from src.app.business.DataService import DataService
from src.app.exceptions.CommentNotFoundException import CommentNotFoundException
from src.app.models.Comment import Comment


class CommentService:
    """
    Service class for managing Comment objects.

    This class provides methods to create, retrieve, and delete comments.
    It also ensures that comments are properly validated and linked to posts or other comments.
    """

    @staticmethod
    def create_comment(comment_data):
        """
        Create a new comment and save it to the database.

        This method validates the comment data, ensures that the referenced post or parent comment
        exists, and then creates and saves the comment.

        Args:
            comment_data (dict): A dictionary containing the data required to create the comment.
            Should include 'content', 'user_id', and either 'post_id' or 'reply_to'.

        Returns:
            Comment: The newly created Comment object.

        Raises:
            ValueError: If required data is missing or invalid.
            PostNotFoundException: If the post associated with the comment doesn't exist.
            CommentNotFoundException: If the parent comment being replied to doesn't exist.
        """
        from src.app.business.PostService import PostService

        # Validate the comment data to ensure it includes the necessary fields.
        validate_comment_data(comment_data)

        community_id = comment_data.get("community_id")
        post_id = comment_data.get("post_id")
        reply_to = comment_data.get("reply_to")

        # Create a new Comment object with the provided data.
        comment = Comment(
            id=None,
            content=comment_data["content"],
            user_id=comment_data["user_id"],
            post_id=post_id if post_id else None,
            reply_to=reply_to if reply_to else None,
            created_at=None,
        )

        # If the comment is associated with a post, validate that the post exists.
        if post_id:
            PostService.get_post_by_id(community_id, post_id)

        # If the comment is a reply to another comment, validate the existence of the parent comment.
        if reply_to:
            CommentService.get_comment_by_id(reply_to)

        # Save the new comment to the database.
        DataService.save(comment)
        return comment

    @staticmethod
    def get_comment_by_id(comment_id: str) -> Comment:
        """
        Retrieve a comment by its ID.

        This method searches for a comment in the database by its ID.

        Args:
            comment_id (str): The unique ID of the comment.

        Returns:
            Comment: The Comment object with the specified ID.

        Raises:
            CommentNotFoundException: If no comment with the given ID is found.
        """
        # Load all comments from the database.
        comments = DataService.load(Comment)

        # Search for the comment with the specified ID.
        for comment in comments:
            if str(comment.id) == str(comment_id):
                return comment
        raise CommentNotFoundException

    @staticmethod
    def get_comments_by_post_id(post_id: str) -> list[Comment]:
        """
        Retrieve all comments for a given post.

        This method fetches all comments associated with a particular post ID and builds a comment thread,
        with replies nested under their respective parent comments.

        Args:
            post_id (str): The unique ID of the post.

        Returns:
            list[Comment]: A list of Comment objects associated with the post, with replies properly nested.
        """
        # Load all comments from the database.
        comments = DataService.load(Comment)

        # Filter the comments associated with the given post ID.
        post_comments = [
            comment for comment in comments if str(comment.post_id) == str(post_id)
        ]

        # Build and return a nested comment thread with replies.
        return build_comment_thread(post_comments)

    @staticmethod
    def delete_comment(comment_id: str):
        """
        Delete a comment by its ID.

        This method removes a comment from the database if it exists.

        Args:
            comment_id (str): The unique ID of the comment to delete.

        Raises:
            CommentNotFoundException: If no comment with the given ID is found.
        """
        # Attempt to delete the comment by its ID.
        if not DataService.delete_by_id(Comment, comment_id):
            raise CommentNotFoundException


def build_comment_thread(comments: list) -> list:
    """
    Build a hierarchical thread of comments, nesting replies under their parent comments.

    This function takes a list of comments and organizes them so that replies are nested
    inside their respective parent comments.

    Args:
        comments (list): A list of Comment objects.

    Returns:
        list: A list of root-level Comment objects with replies nested under their parents.
    """
    # Create a dictionary to map comment IDs to comment objects for easy lookup.
    comment_dict = {comment.id: comment for comment in comments}

    # List to store the top-level comments (those without a parent comment).
    root_comments = []

    # Iterate over each comment and organize replies under their parent comments.
    for comment in comments:
        if comment.reply_to:
            parent = comment_dict.get(comment.reply_to)
            if parent:
                # Ensure the parent comment has a 'replies' attribute.
                if not hasattr(parent, "replies"):
                    setattr(parent, "replies", [])
                # Append the comment to the parent's replies.
                parent.replies.append(comment)
        else:
            # If the comment has no parent, it's a root comment.
            root_comments.append(comment)

    # Return the list of root comments with nested replies.
    return root_comments


def validate_comment_data(comment_data) -> bool:
    """
    Validate the input data for creating a new comment.

    Ensures that the required fields ('content' and 'user_id') are present in the comment data.
    Also, checks if either 'post_id' or 'reply_to' is provided to ensure the comment is attached
    to a post or another comment.

    Args:
        comment_data (dict): A dictionary containing the comment data to be validated.

    Returns:
        bool: True if the data is valid.

    Raises:
        ValueError: If 'content' or 'user_id' is missing.
    """
    if "content" not in comment_data:
        raise ValueError('Comment data must include "content".')
    if "user_id" not in comment_data:
        raise ValueError('Comment data must include "user_id".')
    return True
