from src.app.business.DataService import DataService
from src.app.exceptions.UserIdAlreadyPartOfCommunity import UserIdAlreadyPartOfCommunity
from src.app.models.Community import Community
from src.app.exceptions.CommunityAlreadyExistsException import (
    CommunityAlreadyExistsException,
)
from src.app.exceptions.CommunityNotFoundException import CommunityNotFoundException
from src.app.exceptions.UserIdNotFoundInCommunity import UserIdNotFoundInCommunity


class CommunityService:
    """
    Service class for managing Community objects.

    This class provides methods to create, retrieve, update, and delete communities.
    It also manages user membership in communities and ensures validation and integrity.
    """

    @staticmethod
    def create_community(community_data) -> Community:
        """
        Creates a new community and saves it to the database.

        This method validates the provided community data, checks if a community with
        the same name already exists, and then creates and saves the new community.

        Args:
            community_data (dict): A dictionary containing the data needed to create
            the community. Must include 'name' and optionally 'description', 'tags',
            'admins', 'members', and 'posts'.

        Returns:
            Community: The newly created Community object.

        Raises:
            CommunityAlreadyExistsException: If a community with the same name already exists.
            ValueError: If required community data (like 'name') is missing or invalid.
        """
        # Validate the community data.
        validate_community_data(community_data)

        # Check if a community with the same name already exists.
        if DataService.exists(Community, name=community_data["name"]):
            raise CommunityAlreadyExistsException

        # Create a new Community object with the provided data.
        community = Community(
            id=None,
            name=community_data["name"],
            description=community_data.get("description"),
            tags=community_data.get("tags"),
            admins=community_data.get("admins"),
            members=community_data.get("members"),
            posts=community_data.get("posts"),
        )

        # Save the new community to the database.
        DataService.save(community)
        return community

    @staticmethod
    def get_community_by_id(community_id: str) -> Community:
        """
        Retrieves a community by its unique ID.

        This method searches for a community in the database by its ID. If the community
        is found, it returns the community object; otherwise, it raises an exception.

        Args:
            community_id (str): The unique ID of the community.

        Returns:
            Community: The Community object with the specified ID.

        Raises:
            CommunityNotFoundException: If no community with the given ID is found.
        """
        # Load all communities from the database.
        communities = DataService.load(Community)

        # Search for the community with the specified ID.
        for community in communities:
            if str(community.id) == str(community_id):
                return community

        raise CommunityNotFoundException

    @staticmethod
    def update_community(id: str, community_data: dict) -> Community:
        """
        Updates an existing community with new data.

        This method validates the provided community data, then updates the existing
        community in the database using the new data.

        Args:
            id (str): The unique ID of the community to be updated.
            community_data (dict): A dictionary containing the updated community data.
            Must include 'name' and optionally 'description', 'tags', 'admins', and 'members'.

        Returns:
            Community: The updated Community object.

        Raises:
            CommunityNotFoundException: If no community with the given ID exists.
            ValueError: If the provided data is invalid.
        """
        # Validate the new community data.
        validate_community_data(community_data)

        # Create a Community object with the updated data.
        community = Community(
            id=id,
            name=community_data["name"],
            description=community_data.get("description"),
            tags=community_data.get("tags"),
            members=community_data.get("members"),
            admins=community_data.get("admins"),
        )

        # Attempt to update the community in the database.
        if DataService.update(community):
            return community

        raise CommunityNotFoundException

    @staticmethod
    def delete_community(community_id: str) -> None:
        """
        Deletes a community by its unique ID.

        This method removes the specified community from the database. If the community
        does not exist, an exception is raised.

        Args:
            community_id (str): The unique ID of the community to be deleted.

        Raises:
            CommunityNotFoundException: If no community with the given ID is found.
        """
        # Attempt to delete the community by its ID.
        if not DataService.delete_by_id(Community, community_id):
            raise CommunityNotFoundException

    @staticmethod
    def check_if_user_id_in_community(community_id: str, user_id: str) -> bool:
        """
        Checks whether a user is a member of a specified community.

        This method verifies if a user is part of the community by checking the
        community's member list. If the user is found, it returns True; otherwise,
        it raises an exception.

        Args:
            community_id (str): The unique ID of the community.
            user_id (str): The unique ID of the user.

        Returns:
            bool: True if the user is a member of the community.

        Raises:
            UserIdNotFoundInCommunity: If the user is not found in the community.
        """
        # Retrieve the community by its ID.
        community = CommunityService.get_community_by_id(community_id)

        # Check if the user is in the member list.
        if user_id in community.members:
            return True

        raise UserIdNotFoundInCommunity("User ID was not found in the community.")

    @staticmethod
    def user_join_community(community_id: str, user_id: str) -> None:
        """
        Adds a user to a community.

        This method allows a user to join a community by adding their ID to the
        community's member list. If the user is already part of the community,
        an exception is raised.

        Args:
            community_id (str): The unique ID of the community.
            user_id (str): The unique ID of the user.

        Raises:
            UserIdAlreadyPartOfCommunity: If the user is already a member of the community.
            CommunityNotFoundException: If the community does not exist.
        """
        # Retrieve the community by its ID.
        community: Community = CommunityService.get_community_by_id(community_id)

        # Check if the user is already a member of the community.
        if user_id in community.members:
            raise UserIdAlreadyPartOfCommunity(
                "User ID is already part of the community."
            )

        # Add the user to the community's member list.
        community.add_member(user_id)

        # Update the community in the database.
        DataService.update(community)


def validate_community_data(community_data: dict) -> bool:
    """
    Validates the data provided for creating or updating a community.

    This function ensures that the required fields (like 'name') are present in the
    community data. If validation fails, an exception is raised.

    Args:
        community_data (dict): A dictionary containing community data to validate.

    Returns:
        bool: True if the data is valid.

    Raises:
        ValueError: If required fields like 'name' are missing.
    """
    if "name" not in community_data:
        raise ValueError('Community data must include "name".')
    return True
