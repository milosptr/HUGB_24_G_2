from src.app.business.DataService import DataService
from src.app.exceptions.PostNotFoundException import PostNotFoundException
from src.app.models.Post import Post


# TODO: There has to be a validation for the author and his privileges in the community (when user model is in)
# TODO: There has to be a validation for the community existence (when community model is in)


class PostService:
    """
    Service class for handling Post objects
    This class contains methods for creating, updating, and deleting posts
    """

    @staticmethod
    def create_post(post_data) -> Post:
        """
        Create a new post and save it to the "database"
        :param post_data: dict containing the post data
        :return: Post object
        """
        # Validate the post data
        validate_post_data(post_data)

        # Create a new post object
        post = Post(
            id=None,
            title=post_data['title'],
            content=post_data['content'],
            community_id=post_data['community'],
            author=post_data['author']
        )

        # Save the post object to the "database"
        DataService.save(post)
        return post

    @staticmethod
    def get_post_by_id(community_id: str, post_id: str) -> Post or None:
        """
        Get a post by its ID and community ID
        :param community_id: string ID of the community
        :param post_id: str ID of the post
        :return: Post object or None
        """
        # Get the post from the "database"
        posts = DataService.load(Post)
        for post in posts:
            if str(post.id) == str(post_id) and str(post.community_id) == str(community_id):
                return post
        raise PostNotFoundException

    @staticmethod
    def update_post(id: str, post_data):
        # Validate the post data
        validate_post_data(post_data)

        post = Post(
            id=id,
            title=post_data['title'],
            content=post_data['content'],
            community_id=post_data['community'],
            author=post_data['author']
        )

        if DataService.update(post):
            return post
        raise PostNotFoundException

    @staticmethod
    def delete_post(post_id: str):
        if DataService.delete_by_id(Post, post_id):
            return True
        raise PostNotFoundException


def validate_post_data(post_data) -> bool:
    """
    Validate the data for creating a new post
    :param post_data: dict that should contain 'title', 'content', 'community', and 'author'
    :return: True if the data is valid (raises an exception if not)
    """
    if 'title' not in post_data:
        raise ValueError('Title is required')
    if 'content' not in post_data:
        raise ValueError('Content is required')
    if 'author' not in post_data:
        raise ValueError('Author is required')
    return True
