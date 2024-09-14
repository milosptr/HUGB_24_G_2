from src.app.business.DataService import DataService
from src.app.models.Community import Community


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

        # Create a new community object
        community = Community(
            id=None,
            title=community_data['title'],
            content=community_data['content'],
            community_id=community_data['community'],
            author=community_data['author']
        )

        # Save the community object to the "database"
        DataService.save(community)
        return community

    @staticmethod
    def get_community_by_id(community_id: str, community_id: str) -> Community or None:
        """
        Get a community by its ID and community ID
        :param community_id: string ID of the community
        :param community_id: str ID of the community
        :return: Community object or None
        """
        # Get the community from the "database"
        communitys = DataService.load(Community)
        for community in communitys:
            if str(community.id) == str(community_id) and str(community.community_id) == str(community_id):
                return community
        return None


    @staticmethod
    def update_community(community: Community):
        pass

    @staticmethod
    def delete_community(community_id: str):
        pass


def validate_community_data(community_data) -> bool:
    """
    Validate the data for creating a new community
    :param community_data: dict that should contain 'title', 'content', 'community', and 'author'
    :return: True if the data is valid (raises an exception if not)
    """
    if 'title' not in community_data:
        raise ValueError('Title is required')
    if 'content' not in community_data:
        raise ValueError('Content is required')
    if 'community' not in community_data:
        raise ValueError('Community is required')
    if 'author' not in community_data:
        raise ValueError('Author is required')
    return True
