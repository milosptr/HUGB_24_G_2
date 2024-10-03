# MatchService.py
from src.app.business.DataService import DataService
from src.app.models.Match import Match
from src.app.exceptions.MatchExceptions import MatchNotFoundException, UserAlreadyMatchedException, NoMoreUsersToMatchException

class MatchService:

    @staticmethod
    def find_potential_matches(user_id: str):
        """
        Find potential matches for a user.
        """
        all_matches = DataService.load(Match)
        potential_matches = [match for match in all_matches if match.user_id == user_id and match.status == "Pending"]

        if not potential_matches:
            raise NoMoreUsersToMatchException(f"No more users to match with for user {user_id}.")

        return potential_matches

    @staticmethod
    def swipe_right(user_id: str, target_id: str):
        """
        Handle swiping right.
        """
        all_matches = DataService.load(Match)
        existing_match = next((m for m in all_matches if m.user_id == user_id and m.target_id == target_id), None)

        if existing_match:
            raise UserAlreadyMatchedException(f"User {user_id} is already matched with {target_id}.")

        match = Match(user_id=user_id, target_id=target_id, user_swiped_right=True)

        # Check if the target has already swiped right on the user
        reverse_match = next((m for m in all_matches if m.user_id == target_id and m.target_id == user_id and m.user_swiped_right), None)
        if reverse_match:
            match.target_swiped_right = True
            match.status = "Matched"

        DataService.save(match)
        return match

    @staticmethod
    def swipe_left(user_id: str, target_id: str):
        """
        Handle swiping left.
        """
        all_matches = DataService.load(Match)
        match = next((m for m in all_matches if m.user_id == user_id and m.target_id == target_id), None)

        if not match:
            raise MatchNotFoundException(f"Match between {user_id} and {target_id} not found.")

        match.user_swiped_right = False
        match.status = "Dismissed"
        DataService.update(match)
        return match

    @staticmethod
    def check_match(user_id: str, target_id: str):
        """
        Check if a match exists.
        """
        all_matches = DataService.load(Match)
        match = next((m for m in all_matches if m.user_id == user_id and m.target_id == target_id), None)

        if not match:
            raise MatchNotFoundException(f"Match between {user_id} and {target_id} not found.")

        return match
    
    @staticmethod
    def get_match_list(user_id: str):
        """
        Retrieve the match list for a user.
        """
        all_matches = DataService.load(Match)
        user_matches = [match for match in all_matches if match.user_id == user_id and not match.blocked]

        return user_matches

    @staticmethod
    def block_match(user_id: str, target_id: str):
        """
        Block a match.
        """
        all_matches = DataService.load(Match)
        match = next((m for m in all_matches if m.user_id == user_id and m.target_id == target_id), None)

        if not match:
            raise MatchNotFoundException(f"Match between {user_id} and {target_id} not found.")

        match.blocked = True
        DataService.update(match)
        return match

    @staticmethod
    def remove_match(user_id: str, target_id: str):
        """
        Remove a match.
        """
        all_matches = DataService.load(Match)
        match = next((m for m in all_matches if m.user_id == user_id and m.target_id == target_id), None)

        if not match:
            raise MatchNotFoundException(f"Match between {user_id} and {target_id} not found.")

        DataService.delete_by_id(Match, match.id)
        return match
