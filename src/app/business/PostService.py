from src.app.business.DataService import DataService
from src.app.exceptions.PostNotFoundException import PostNotFoundException
from src.app.models.Post import Post


# TODO: There has to be a validation for the author and his privileges in the community (when user model is in)
# TODO: There has to be a validation for the community existence (when community model is in)


class PostService:
    """
    Service class for managing Post objects.

    This class provides methods to create, retrieve, update, and delete posts.
    It also ensures the validation of post data before any operations are performed.
    """

    @staticmethod
    def create_post(post_data: dict) -> Post:
        """
        Creates a new post and saves it to the database.

        This method validates the provided post data, creates a new Post object,
        and saves it to the database.

        Args:
            post_data (dict): A dictionary containing the data required to create the post.
            Must include 'title', 'content', 'community', and 'author'.

        Returns:
            Post: The newly created Post object.

        Raises:
            ValueError: If required post data (like 'title', 'content', or 'author') is missing or invalid.
        """
        # Validate the post data.
        validate_post_data(post_data)

        # Create a new Post object with the provided data.
        post = Post(
            id=None,
            title=post_data["title"],
            content=post_data["content"],
            community_id=post_data["community"],
            author=post_data["author"],
        )

        # Save the post to the database.
        DataService.save(post)
        return post

    @staticmethod
    def get_post_by_id(community_id: str, post_id: str) -> Post:
        """
        Retrieves a post by its ID and the community ID it belongs to.

        This method searches for a post in the database by its unique post ID and community ID.
        If the post is found, it is returned; otherwise, an exception is raised.

        Args:
            community_id (str): The unique ID of the community the post belongs to.
            post_id (str): The unique ID of the post.

        Returns:
            Post: The Post object with the specified ID.

        Raises:
            PostNotFoundException: If no post with the given post ID and community ID is found.
        """
        # Load all posts from the database.
        posts = DataService.load(Post)

        # Find the post with the specified post ID and community ID.
        for post in posts:
            if str(post.id) == str(post_id) and str(post.community_id) == str(
                community_id
            ):
                return post
        raise PostNotFoundException

    @staticmethod
    def update_post(id: str, post_data: dict) -> Post:
        """
        Updates an existing post with new data.

        This method validates the new post data and updates the existing post in the database
        with the provided information.

        Args:
            id (str): The unique ID of the post to be updated.
            post_data (dict): A dictionary containing the new data for the post.
            Must include 'title', 'content', 'community', and 'author'.

        Returns:
            Post: The updated Post object.

        Raises:
            ValueError: If the provided post data is invalid.
            PostNotFoundException: If no post with the given ID exists.
        """
        # Validate the new post data.
        validate_post_data(post_data)

        # Create a Post object with updated data.
        post = Post(
            id=id,
            title=post_data["title"],
            content=post_data["content"],
            community_id=post_data["community"],
            author=post_data["author"],
        )

        # Update the post in the database.
        if DataService.update(post):
            return post
        raise PostNotFoundException

    @staticmethod
    def delete_post(post_id: str) -> bool:
        """
        Deletes a post by its unique ID.

        This method removes the post from the database. If the post does not exist, an
        exception is raised.

        Args:
            post_id (str): The unique ID of the post to be deleted.

        Returns:
            bool: True if the post is successfully deleted.

        Raises:
            PostNotFoundException: If no post with the given ID is found.
        """
        # Attempt to delete the post by its ID.
        if DataService.delete_by_id(Post, post_id):
            return True
        raise PostNotFoundException


def validate_post_data(post_data: dict) -> bool:
    """
    Validates the input data for creating or updating a post.

    This function ensures that the required fields ('title', 'content', 'author') are present
    in the post data and raises an exception if any of them are missing.

    Args:
        post_data (dict): A dictionary containing the post data to be validated.

    Returns:
        bool: True if the data is valid.

    Raises:
        ValueError: If required fields like 'title', 'content', or 'author' are missing.
    """
    if "title" not in post_data:
        raise ValueError("Title is required")
    if "content" not in post_data:
        raise ValueError("Content is required")
    if "author" not in post_data:
        raise ValueError("Author is required")
    return True
