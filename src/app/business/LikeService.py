from src.app.business.DataService import DataService
from src.app.exceptions.LikeNotFountException import LikeNotFoundException
from src.app.models.Like import Like


class LikeService:
    @staticmethod
    def get_like(post_id: str or None, comment_id: str or None, user_id: str) -> Like or None:
        likes = DataService.load(Like)
        for like in likes:
            if post_id and like.post_id == post_id and like.user_id == user_id:
                return like
            if comment_id and like.comment_id == comment_id and like.user_id == user_id:
                return like
        return None

    @staticmethod
    def like_post(community_id: str, post_id: str, user_id: str):
        from src.app.business.PostService import PostService
        # Validate the input
        validate_like(post_id, None, user_id)

        # Is the post already liked?
        if LikeService.get_like(post_id, None, user_id):
            return True

        # Get post by ID
        post = PostService.get_post_by_id(community_id, post_id)

        # Create a new like object
        like = Like(
            id=None,
            user_id=user_id,
            post_id=post.id,
            comment_id=None,
            created_at=None
        )

        # Save the like object to the "database"
        DataService.save(like)

    @staticmethod
    def unlike_post(_community_id: str, post_id: str, user_id: str):
        # Validate the input
        validate_like(post_id, None, user_id)

        like = LikeService.get_like(post_id, None, user_id)

        # Check if the like exists
        if not like:
            raise LikeNotFoundException

        # Delete the like object from the "database"
        DataService.delete_by_id(Like, like.id)

    @staticmethod
    def like_comment(comment_id: str, user_id: str):
        from src.app.business.CommentService import CommentService

        # Validate the input
        validate_like(comment_id, None, user_id)

        # Is the comment already liked?
        if LikeService.get_like(None, comment_id, user_id):
            return True

        # Get comment by ID
        comment = CommentService.get_comment_by_id(comment_id)

        # Create a new like object
        like = Like(
            id=None,
            user_id=user_id,
            post_id=None,
            comment_id=comment.id,
            created_at=None
        )

        # Save the like object to the "database"
        DataService.save(like)

    @staticmethod
    def unlike_comment(comment_id: str, user_id: str):
        # Validate the input
        validate_like(None, comment_id, user_id)

        # Get like by ID
        like = LikeService.get_like(None, comment_id, user_id)

        if not like:
            raise LikeNotFoundException

        # Delete the like object from the "database"
        DataService.delete_by_id(Like, like.id)

    @staticmethod
    def get_post_likes(post_id: str):
        likes = DataService.load(Like)
        post_likes = [like for like in likes if like.post_id == post_id]
        return post_likes

    @staticmethod
    def get_comment_likes(comment_id: str):
        likes = DataService.load(Like)
        comment_likes = [like for like in likes if like.comment_id == comment_id]
        return comment_likes


def validate_like(post_id: str or None, comment_id: str or None, user_id: str):
    if post_id is None and comment_id is None:
        raise ValueError('Post ID or Comment ID is required')
    if post_id is not None and comment_id is not None:
        raise ValueError('Only one of Post ID or Comment ID is allowed')
    if user_id is None:
        raise ValueError('User ID is required')
