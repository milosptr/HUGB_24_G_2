# Relative path: ..\app\business\CommunityService.py
from src.app.business.DataService import DataService
from src.app.exceptions.UserIdAlreadyPartOfCommunity import UserIdAlreadyPartOfCommunity
from src.app.models.Community import Community
from src.app.exceptions.CommunityAlreadyExistsException import CommunityAlreadyExistsException
from src.app.exceptions.CommunityNotFoundException import CommunityNotFoundException
from src.app.exceptions.UserIdNotFoundInCommunity import UserIdNotFoundInCommunity
class CommunityService:
    """
    Service class for handling Community objects
    This class contains methods for creating, updating, and deleting Communitys
    """

    @staticmethod
    def create_community(community_data) -> Community:
        """
        Create a new community and save it to the "database"
        :param community_data: dict containing the community data
        :return: Community object
        """
        # Validate the community data
        validate_community_data(community_data)
        
        if DataService.exists(Community, name=community_data['name']):
            raise CommunityAlreadyExistsException
    # Create a new community object
        community = Community(
            id=None,
            name=community_data['name'],
            description=community_data.get('description'),
            tags=community_data.get('tags'),
            admins=community_data.get('admins'),
            members=community_data.get('members'),
            posts=community_data.get('posts')
        )
        # Save the community object to the "database"
        DataService.save(community)
        return community

    @staticmethod
    def get_community_by_id(community_id: str):
        """
        Get a community by its ID
        :param community_id: string ID of the community
        :return: Community object or None
        """

        # Get the community from the "database"
        communities = DataService.load(Community)
        for community in communities:
            if str(community.id) == str(community_id):
                return community
        raise CommunityNotFoundException


    @staticmethod
    def update_community(id:str, community_data):
        validate_community_data(community_data)
        community = Community(
            id=id,
            name=community_data['name'],
            description=community_data['description'],
            tags=community_data['tags'],
            members=community_data['members'],
            admins=community_data['admins']
            

        )
        if DataService.update(community):
            return community
        raise CommunityNotFoundException


        pass

    @staticmethod
    def delete_community(community_id: str):
        pass

    @staticmethod
    def check_if_user_id_in_community(community_id: str, user_id: str) -> bool:
        """Check whether a user id is part of a community 
            returns True if user_id exists in community else raise an error"""
        community = CommunityService.get_community_by_id(community_id)
        members = community.members
        for member in members:
            if member == user_id:
                return True
        raise UserIdNotFoundInCommunity("User id was not found in the community.")

    @staticmethod
    def user_join_community(community_id: str, user_id: str) -> None:
        """User id joins a community by it's community id raises an error on failure, 
            otherwise nothing special is returned"""

        # Start by getting the community by the community id param
        community: Community = CommunityService.get_community_by_id(community_id)
        # Check if the user exists already within the community, raise an error if he doesn't
        if len(community.members) > 0:
            for member in community.members:
                if user_id == member:
                    raise UserIdAlreadyPartOfCommunity("User id is already part of the community.")

        community.add_member(user_id)
        DataService.update(community)


def validate_community_data(community_data) -> bool:
    """
    Validate the data for creating a new community
    :param community_data: dict that should contain 'name'
    :return: True if the data is valid (raises an exception if not)
    """
    if 'name' not in community_data:
        raise ValueError('Name is required')
    return True
