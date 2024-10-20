from src.app.business.DataService import DataService
from src.app.exceptions.LikeNotFountException import LikeNotFoundException
from src.app.models.Like import Like


class LikeService:
    """
    Service class for managing Like objects.

    This class provides methods to handle 'like' actions on posts and comments.
    It includes functionality to like/unlike posts or comments, retrieve likes,
    and validate the input for like actions.
    """

    @staticmethod
    def get_like(
        post_id: str or None, comment_id: str or None, user_id: str
    ) -> Like or None:
        """
        Retrieves a like by user for a specific post or comment.

        This method searches for a 'like' on a post or comment by a specific user.
        It checks if the user has already liked the post or comment.

        Args:
            post_id (str, optional): The unique ID of the post to check for a like.
            comment_id (str, optional): The unique ID of the comment to check for a like.
            user_id (str): The unique ID of the user performing the like.

        Returns:
            Like: The Like object if it exists, otherwise None.
        """
        likes = DataService.load(Like)

        # Check if the user has liked the post or comment.
        for like in likes:
            if post_id and like.post_id == post_id and like.user_id == user_id:
                return like
            if comment_id and like.comment_id == comment_id and like.user_id == user_id:
                return like
        return None

    @staticmethod
    def like_post(community_id: str, post_id: str, user_id: str) -> bool:
        """
        Adds a 'like' to a post by a user.

        This method validates the input, checks if the post is already liked, and adds
        a new 'like' if it hasn't been liked by the user yet.

        Args:
            community_id (str): The unique ID of the community where the post exists.
            post_id (str): The unique ID of the post to be liked.
            user_id (str): The unique ID of the user liking the post.

        Returns:
            bool: True if the post is already liked, otherwise adds the like.

        Raises:
            ValueError: If input validation fails.
        """
        from src.app.business.PostService import PostService

        # Validate the like data.
        validate_like(post_id, None, user_id)

        # Check if the post is already liked by the user.
        if LikeService.get_like(post_id, None, user_id):
            return True

        # Retrieve the post by its ID to ensure it exists.
        post = PostService.get_post_by_id(community_id, post_id)

        # Create a new Like object for the post.
        like = Like(
            id=None, user_id=user_id, post_id=post.id, comment_id=None, created_at=None
        )

        # Save the like to the database.
        DataService.save(like)

    @staticmethod
    def unlike_post(community_id: str, post_id: str, user_id: str) -> None:
        """
        Removes a 'like' from a post by a user.

        This method checks if the user has liked the post, and if so, removes the like.

        Args:
            community_id (str): The unique ID of the community where the post exists.
            post_id (str): The unique ID of the post to unlike.
            user_id (str): The unique ID of the user unliking the post.

        Raises:
            LikeNotFoundException: If the like does not exist for the post.
            ValueError: If input validation fails.
        """
        # Validate the like data.
        validate_like(post_id, None, user_id)

        # Retrieve the like object.
        like = LikeService.get_like(post_id, None, user_id)

        # Check if the like exists.
        if not like:
            raise LikeNotFoundException

        # Remove the like from the database.
        DataService.delete_by_id(Like, like.id)

    @staticmethod
    def like_comment(comment_id: str, user_id: str) -> bool:
        """
        Adds a 'like' to a comment by a user.

        This method validates the input, checks if the comment is already liked, and
        adds a new 'like' if it hasn't been liked by the user yet.

        Args:
            comment_id (str): The unique ID of the comment to be liked.
            user_id (str): The unique ID of the user liking the comment.

        Returns:
            bool: True if the comment is already liked, otherwise adds the like.

        Raises:
            ValueError: If input validation fails.
        """
        from src.app.business.CommentService import CommentService

        # Validate the like data.
        validate_like(None, comment_id, user_id)

        # Check if the comment is already liked by the user.
        if LikeService.get_like(None, comment_id, user_id):
            return True

        # Retrieve the comment by its ID to ensure it exists.
        comment = CommentService.get_comment_by_id(comment_id)

        # Create a new Like object for the comment.
        like = Like(
            id=None,
            user_id=user_id,
            post_id=None,
            comment_id=comment.id,
            created_at=None,
        )

        # Save the like to the database.
        DataService.save(like)

    @staticmethod
    def unlike_comment(comment_id: str, user_id: str) -> None:
        """
        Removes a 'like' from a comment by a user.

        This method checks if the user has liked the comment, and if so, removes the like.

        Args:
            comment_id (str): The unique ID of the comment to unlike.
            user_id (str): The unique ID of the user unliking the comment.

        Raises:
            LikeNotFoundException: If the like does not exist for the comment.
            ValueError: If input validation fails.
        """
        # Validate the like data.
        validate_like(None, comment_id, user_id)

        # Retrieve the like object.
        like = LikeService.get_like(None, comment_id, user_id)

        # Check if the like exists.
        if not like:
            raise LikeNotFoundException

        # Remove the like from the database.
        DataService.delete_by_id(Like, like.id)

    @staticmethod
    def get_post_likes(post_id: str) -> list[Like]:
        """
        Retrieves all likes for a specific post.

        This method returns a list of likes associated with a specific post ID.

        Args:
            post_id (str): The unique ID of the post to retrieve likes for.

        Returns:
            list[Like]: A list of Like objects for the specified post.
        """
        likes = DataService.load(Like)

        # Filter likes that are associated with the post.
        post_likes = [like for like in likes if like.post_id == post_id]
        return post_likes

    @staticmethod
    def get_comment_likes(comment_id: str) -> list[Like]:
        """
        Retrieves all likes for a specific comment.

        This method returns a list of likes associated with a specific comment ID.

        Args:
            comment_id (str): The unique ID of the comment to retrieve likes for.

        Returns:
            list[Like]: A list of Like objects for the specified comment.
        """
        likes = DataService.load(Like)

        # Filter likes that are associated with the comment.
        comment_likes = [like for like in likes if like.comment_id == comment_id]
        return comment_likes


def validate_like(post_id: str or None, comment_id: str or None, user_id: str) -> None:
    """
    Validates the input data for liking a post or comment.

    This function ensures that either a post ID or a comment ID is provided, but not both,
    and that a user ID is present.

    Args:
        post_id (str, optional): The ID of the post being liked (if applicable).
        comment_id (str, optional): The ID of the comment being liked (if applicable).
        user_id (str): The ID of the user performing the like.

    Raises:
        ValueError: If both post_id and comment_id are None, or if both are provided.
        ValueError: If user_id is None.
    """
    if post_id is None and comment_id is None:
        raise ValueError("Post ID or Comment ID is required")
    if post_id is not None and comment_id is not None:
        raise ValueError("Only one of Post ID or Comment ID is allowed")
    if user_id is None:
        raise ValueError("User ID is required")
