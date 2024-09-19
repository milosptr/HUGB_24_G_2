# Relative path: ..\app\business\CommunityService.py
from src.app.business.DataService import DataService
from src.app.models.Community import Community
from src.app.exceptions.CommunityAlreadyExistsException import CommunityAlreadyExistsException
from src.app.exceptions.CommunityNotFoundException import CommunityNotFoundException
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


def validate_community_data(community_data) -> bool:
    """
    Validate the data for creating a new community
    :param community_data: dict that should contain 'name'
    :return: True if the data is valid (raises an exception if not)
    """
    if 'name' not in community_data:
        raise ValueError('Name is required')
    return True
    
