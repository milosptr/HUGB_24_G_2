from src.app.business.DataService import DataService
from src.app.exceptions.CommentNotFoundException import CommentNotFoundException
from src.app.models.Comment import Comment


class CommentService:
    """
    Service class for handling Comment objects
    This class contains methods for creating, updating, and deleting comments
    """
    @staticmethod
    def create_comment(comment_data):
        """
        Create a new comment and save it to the "database"
        :param comment_data: dict containing the comment data
        :return: Comment object
        """
        from src.app.business.PostService import PostService
        # Validate the comment data
        validate_comment_data(comment_data)

        community_id = comment_data.get('community_id')
        post_id = comment_data.get('post_id')
        reply_to = comment_data.get('reply_to')

        # Create a new comment object
        comment = Comment(
            id=None,
            content=comment_data['content'],
            user_id=comment_data['user_id'],
            post_id=post_id if post_id else None,
            reply_to=reply_to if reply_to else None,
            created_at=None
        )

        # Validate the post or reply to comment exists
        if post_id:
            PostService.get_post_by_id(community_id, post_id)
        if reply_to:
            CommentService.get_comment_by_id(reply_to)

        # Save the comment object to the "database"
        DataService.save(comment)
        return comment

    @staticmethod
    def get_comment_by_id(comment_id: str) -> Comment:
        """
        Get a comment by its ID
        :param comment_id: str ID
        :return: Comment object
        """
        # Get the comments from the "database"
        comments = DataService.load(Comment)
        for comment in comments:
            if str(comment.id) == str(comment_id):
                return comment
        raise CommentNotFoundException

    @staticmethod
    def get_comments_by_post_id(post_id: str) -> list[Comment]:
        """
        Get all comments for a post
        :param post_id: str ID of the post
        :return: list of Comment objects
        """
        comments = DataService.load(Comment)
        post_comments = [comment for comment in comments if str(comment.post_id) == str(post_id)]

        return build_comment_thread(post_comments)

    @staticmethod
    def delete_comment(comment_id: str):
        """
        Delete a comment by its ID
        :param comment_id: str ID
        """
        if not DataService.delete_by_id(Comment, comment_id):
            raise CommentNotFoundException


def build_comment_thread(comments: list) -> list:
    """
    Build a comment thread from a list of comments
    Each comment will have its replies nested inside it
    Each reply will have its own replies nested inside it as well
    :param comments: list of Comment object
    :return: list of Comment objects with replies nested inside each parent comment
    """
    comment_dict = {comment.id: comment for comment in comments}
    root_comments = []
    for comment in comments:
        if comment.reply_to:
            parent = comment_dict.get(comment.reply_to)
            if parent:
                if not hasattr(parent, 'replies'):
                    setattr(parent, 'replies', [])
                parent.replies.append(comment)
        else:
            root_comments.append(comment)
    return root_comments


def validate_comment_data(comment_data) -> bool:
    """
    Validate the data for creating a new comment
    :param comment_data: dict that should contain 'content', 'post_id' or 'reply_to', 'user_id', and 'community_id'
    :return: True if the data is valid (raises an exception if not)
    """
    if 'content' not in comment_data:
        raise ValueError('Comment data must include "content"')
    if 'user_id' not in comment_data:
        raise ValueError('Comment data must include "user_id"')
    return True
