from src.app.business.DataService import DataService
from src.app.models.Match import Match
from src.app.exceptions.MatchExceptions import (
    MatchNotFoundException,
    UserAlreadyMatchedException,
    NoMoreUsersToMatchException,
)


class MatchService:
    """
    Service class for managing Match objects.

    This class provides methods to handle user matching functionality, including swiping
    right/left, finding potential matches, checking matches, and blocking or removing matches.
    """

    @staticmethod
    def find_potential_matches(user_id: str) -> list[Match]:
        """
        Finds potential matches for a user.

        This method retrieves a list of potential matches for the specified user. Potential matches
        are those that have a "Pending" status and have not yet resulted in a match or dismissal.

        Args:
            user_id (str): The unique ID of the user searching for matches.

        Returns:
            list[Match]: A list of potential matches for the user.

        Raises:
            NoMoreUsersToMatchException: If no more users are available for matching.
        """
        all_matches = DataService.load(Match)

        # Filter potential matches for the user with a "Pending" status.
        potential_matches = [
            match
            for match in all_matches
            if match.user_id == user_id and match.status == "Pending"
        ]

        if not potential_matches:
            raise NoMoreUsersToMatchException(
                f"No more users to match with for user {user_id}."
            )

        return potential_matches

    @staticmethod
    def swipe_right(user_id: str, target_id: str) -> Match:
        """
        Handles the action of swiping right (liking) on a user.

        This method checks if the user has already matched with the target user. If not, it creates a new
        match record and checks if the target user has also swiped right. If both users have swiped right,
        the status is updated to "Matched".

        Args:
            user_id (str): The unique ID of the user performing the swipe.
            target_id (str): The unique ID of the user being swiped on.

        Returns:
            Match: The newly created or updated Match object.

        Raises:
            UserAlreadyMatchedException: If the user has already matched with the target user.
        """
        all_matches = DataService.load(Match)

        # Check if there is an existing match.
        existing_match = next(
            (
                m
                for m in all_matches
                if m.user_id == user_id and m.target_id == target_id
            ),
            None,
        )

        if existing_match:
            raise UserAlreadyMatchedException(
                f"User {user_id} is already matched with {target_id}."
            )

        # Create a new match.
        match = Match(user_id=user_id, target_id=target_id, user_swiped_right=True)

        # Check if the target user has already swiped right on the current user.
        reverse_match = next(
            (
                m
                for m in all_matches
                if m.user_id == target_id
                and m.target_id == user_id
                and m.user_swiped_right
            ),
            None,
        )
        if reverse_match:
            match.target_swiped_right = True
            match.status = "Matched"

        # Save the new match.
        DataService.save(match)
        return match

    @staticmethod
    def swipe_left(user_id: str, target_id: str) -> Match:
        """
        Handles the action of swiping left (disliking) on a user.

        This method dismisses the match between the user and the target user by setting the status
        to "Dismissed".

        Args:
            user_id (str): The unique ID of the user performing the swipe.
            target_id (str): The unique ID of the user being swiped on.

        Returns:
            Match: The updated Match object.

        Raises:
            MatchNotFoundException: If no match is found between the user and the target.
        """
        all_matches = DataService.load(Match)

        # Find the match to dismiss.
        match = next(
            (
                m
                for m in all_matches
                if m.user_id == user_id and m.target_id == target_id
            ),
            None,
        )

        if not match:
            raise MatchNotFoundException(
                f"Match between {user_id} and {target_id} not found."
            )

        # Update the match status to "Dismissed".
        match.user_swiped_right = False
        match.status = "Dismissed"
        DataService.update(match)
        return match

    @staticmethod
    def check_match(user_id: str, target_id: str) -> Match:
        """
        Checks if a match exists between two users.

        This method verifies if there is an existing match between the specified user and target.
        If a match exists, it is returned.

        Args:
            user_id (str): The unique ID of the user.
            target_id (str): The unique ID of the target user.

        Returns:
            Match: The Match object if it exists.

        Raises:
            MatchNotFoundException: If no match is found between the two users.
        """
        all_matches = DataService.load(Match)

        # Find the match between the user and target.
        match = next(
            (
                m
                for m in all_matches
                if m.user_id == user_id and m.target_id == target_id
            ),
            None,
        )

        if not match:
            raise MatchNotFoundException(
                f"Match between {user_id} and {target_id} not found."
            )

        return match

    @staticmethod
    def get_match_list(user_id: str) -> list[Match]:
        """
        Retrieves the list of matches for a user.

        This method returns all matches for the specified user that have not been blocked.

        Args:
            user_id (str): The unique ID of the user.

        Returns:
            list[Match]: A list of Match objects for the user.
        """
        all_matches = DataService.load(Match)

        # Filter out blocked matches.
        user_matches = [
            match
            for match in all_matches
            if match.user_id == user_id and not match.blocked
        ]

        return user_matches

    @staticmethod
    def block_match(user_id: str, target_id: str) -> Match:
        """
        Blocks a match between two users.

        This method blocks the match between the specified user and target by setting the
        "blocked" attribute to True.

        Args:
            user_id (str): The unique ID of the user performing the block.
            target_id (str): The unique ID of the target user.

        Returns:
            Match: The updated Match object.

        Raises:
            MatchNotFoundException: If no match is found between the two users.
        """
        all_matches = DataService.load(Match)

        # Find the match to block.
        match = next(
            (
                m
                for m in all_matches
                if m.user_id == user_id and m.target_id == target_id
            ),
            None,
        )

        if not match:
            raise MatchNotFoundException(
                f"Match between {user_id} and {target_id} not found."
            )

        # Block the match.
        match.blocked = True
        DataService.update(match)
        return match

    @staticmethod
    def remove_match(user_id: str, target_id: str) -> Match:
        """
        Removes a match between two users.

        This method deletes the match between the specified user and target from the database.

        Args:
            user_id (str): The unique ID of the user performing the removal.
            target_id (str): The unique ID of the target user.

        Returns:
            Match: The deleted Match object.

        Raises:
            MatchNotFoundException: If no match is found between the two users.
        """
        all_matches = DataService.load(Match)

        # Find the match to remove.
        match = next(
            (
                m
                for m in all_matches
                if m.user_id == user_id and m.target_id == target_id
            ),
            None,
        )

        if not match:
            raise MatchNotFoundException(
                f"Match between {user_id} and {target_id} not found."
            )

        # Remove the match from the database.
        DataService.delete_by_id(Match, match.id)
        return match
