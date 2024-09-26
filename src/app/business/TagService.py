from src.app.models.Tag import Tag
from src.app.business.DataService import DataService
from src.app.exceptions import TagNotFoundException

class TagService:
    """
    Service class for handling tag-related operations.
    """


    @staticmethod
    def get_tag_by_id(tag_id: str):
        """
        Get a tag by its ID
        :param tag_id: string ID of the tag
        :return: Tag object or None
        """

        # Get the tag from the "database"
        tags = DataService.load(Tag)
        for tag in tags:
            if str(tag.id) == str(tag_id):
                return tag
        raise TagNotFoundException

    @staticmethod
    def create_tag(name: str) -> Tag:
        """
        Create a new tag.

        Parameters:
        -----------
        name : str
            The name of the tag.

        Returns:
        --------
        Tag
            The created tag object.
        """
        tag = Tag(name=name)
        tag.save()
        return tag

    @staticmethod
    def update_tag(tag_id: str, name: str) -> Tag:
        """
        Update a tag.

        Parameters:
        -----------
        tag_id : str
            The tag ID.
        name : str
            The new name of the tag.

        Returns:
        --------
        Tag
            The updated tag object.
        """
        from src.app.models.Tag import Tag
        tag = Tag.objects(id=tag_id).first()
        tag.name = name
        tag.save()
        return tag

    @staticmethod
    def delete_tag(tag_id: str):
        """
        Delete a tag.

        Parameters:
        -----------
        tag_id : str
            The tag ID.
        """
        from src.app.models.Tag import Tag
        tag = Tag.objects(id=tag_id).first()
        tag.delete_by_id()