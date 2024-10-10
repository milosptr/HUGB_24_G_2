from src.app.models.Message import Message, uuid
from src.app.models.Chat import Chat, List
from src.app.business.DataService import DataService
from src.app.business.MatchService import MatchService
from src.app.business.CommunityService import CommunityService
## Exceptions
from src.app.exceptions.UserIdNotFoundInMessage import UserIdNotFoundInMessage
from src.app.exceptions.MessageNotFoundException import MessageNotFoundException
from src.app.exceptions.ChatAlreadyExistsException import ChatAlreadyExistsException
from src.app.exceptions.ChatNotFoundException import ChatNotFoundException
from src.app.exceptions.SameUserIdException import SameUserIdException

class ChatService:
    """A service component that gets or creates a chat between two users
        Also works with all of the messages inside the chat, connected by the chat id"""

    @staticmethod
    def create_chat(user_id1: str, user_id2: str) -> Chat:
        """Creates a chat between two users and returns the chat when done
            users must be matched for them to create a chat"""
        # Validate the user IDs
        ChatService.__validate_uuid(user_id1, 'user_id1')
        ChatService.__validate_uuid(user_id2, 'user_id2')
        if user_id1 == user_id2:
            raise SameUserIdException('Same user Id was entered twice, must be unique.')
        # Check if both users are matched
        MatchService.check_match(user_id1, user_id2)
        # Create a set from the input user IDs
        user_set = {user_id1, user_id2}
        # check if these two users already have a chat
        ChatService.__check_if_chat_exists(user_set)
        # if not, then we can safely proceed to chat creation
        new_chat = Chat(
            user_id1,
            user_id2
        )
        # Save the newly created chat
        DataService.save(new_chat)
        return new_chat

    @staticmethod
    def __check_if_chat_exists(user_set: set) -> None:  # pragma: no cover.
        """Private method to check if a set of user id's exists already 
            in a chat between each other, 
            raises an error on failure, otherwise we proceed"""
        chats = DataService.load(Chat)

        for chat in chats:
            chat_user_set = {chat.user_id1, chat.user_id2}  # Set of chat user IDs
            if user_set == chat_user_set:
                raise ChatAlreadyExistsException('A chat between these two users already exists.')

    @staticmethod
    def create_community_chat(user_id1: str, user_id2: str, community_id: str) -> Chat:
        """Create a chat between two community members, no match required"""
         # Validate the user IDs and the community id
        ChatService.__validate_uuid(user_id1, 'user_id1')
        ChatService.__validate_uuid(user_id2, 'user_id2')
        ChatService.__validate_uuid(community_id, 'community_id')

        if user_id1 == user_id2:
            raise SameUserIdException('Same user Id was entered twice, must be unique.')

        # Check if the users are part of the community and also checking if the community id exists
        CommunityService.check_if_user_id_in_community(community_id, user_id1)
        CommunityService.check_if_user_id_in_community(community_id, user_id2)

        user_set = {user_id1, user_id2}
        # check if these two users already have a chat
        ChatService.__check_if_chat_exists(user_set)
        # if not, then we can safely proceed to chat creation
        new_chat = Chat(
            user_id1,
            user_id2
        )
        # Save the newly created chat
        DataService.save(new_chat)
        return new_chat

    @staticmethod
    def get_chat(chat_id: str) -> Chat:
        """Get a chat between the two users, connects them through a chat with their Id's
            returns a chat Id for the chat instance.
            If a chat does not exist already, we create one"""
        chat = ChatService.__get_chat_by_id(chat_id)
        if chat is None:
            raise ChatNotFoundException(f'A chat by id {chat_id} was not found.')
        return chat

    @staticmethod
    def __get_chat_by_id(chat_id: str) -> dict:  # pragma: no cover.
        """Get all the chat data, and try to see if we have a chat that 
            exists already between the two user
            returns a chat if it exists otherwise None"""
        ChatService.__validate_uuid(chat_id, 'chat_id')
        chats = DataService.load(Chat)
        for chat in chats:
            if str(chat.id) == chat_id:
                return chat
        return None

    @staticmethod
    def get_messages_by_chat_id_seen(chat_id: str, user_id: str) -> List[Message]:
        """Get all of the messages from the chat 
        and set the messages received by the user_id to seen"""
        messages = ChatService.get_messages_by_chat_id(chat_id)
        ChatService.__validate_uuid(user_id, 'user_id')
        ChatService.__validate_user_id_in_messages(messages, user_id)
        for message in messages:
            if str(message.receiver_id) == user_id:
                message.seen()
        return messages

    @staticmethod
    def __validate_user_id_in_messages(
        messages: List[Message],
        user_id: str) -> None:  # pragma: no cover.
        """Check if the user id is in the messages, if not raise a 404 UserIdNotFoundInMessage"""
        for message in messages:
            if str(message.receiver_id) != user_id:
                raise UserIdNotFoundInMessage('User id was not found in the message.')

    @staticmethod
    def get_messages_by_chat_id(chat_id: str) -> List[Message]:
        """Get all of the messages by the chat id"""
        ChatService.__validate_uuid(chat_id, 'chat_id')
        messages = DataService.load(Message)
        chat_messages: List[Message] = []

        for message in messages:
            if str(message.chat_id) == chat_id:
                chat_messages.append(message)

        if len(chat_messages) > 0:
            return chat_messages

        raise MessageNotFoundException("No messages found in the chat")

    @staticmethod
    def send_message(
        chat_id: str,
        sender_id: str,
        receiver_id: str,
        content: str,
        id: str = None) -> Message:
        """Send a message from the sender id to the reciever id, where id (msg id) is optional"""
        # Start by validating the chat data
        ChatService.__validate_message_data({
            'content': content,
            'sender_id': sender_id,
            'receiver_id': receiver_id,
            'chat_id': chat_id,
        })
        ChatService.get_chat(chat_id) # Ensure that the chat actually exists before sending to it
        new_message = Message(
            content,
            sender_id,
            receiver_id,
            chat_id,
            id if id is not None else None
        )
        DataService.save(new_message)
        return new_message

    @staticmethod
    def edit_message(chat_id: str, message_id: str, content: str) -> Message:
        """Edit a messages content body and save it to the 'database'"""
        message = ChatService.__get_message_by_message_id(chat_id, message_id)
        if content is None:
            raise ValueError('The message content body is missing')
        if len(content) == 0:
            raise ValueError('The content body is empty.')
        if not isinstance(content, str):
            raise ValueError('The content is not of type string.')
        message.update(content)
        if DataService.update(message):
            return message
        raise MessageNotFoundException('Message not found for editing.')

    @staticmethod
    def delete_message(chat_id: str, message_id: str) -> Message:
        """Delete a message and update the 'database'"""
        message = ChatService.__get_message_by_message_id(chat_id, message_id)
        if DataService.delete_by_id(Message, message.id):
            return message
        raise MessageNotFoundException('Message not found for deleting.')

    @staticmethod
    def __get_message_by_message_id(chat_id: str, message_id: str) -> Message:  # pragma: no cover.
        """Get a specific message from the chat by it's id"""
        # Validate the UUIDs
        ChatService.__validate_uuid(chat_id, 'chat_id')
        ChatService.__validate_uuid(message_id, 'message_id')
        messages = ChatService.get_messages_by_chat_id(chat_id)
        for message in messages:
            if message.id == message_id:
                return message
        raise MessageNotFoundException("Message not found.")

    @staticmethod
    def __validate_message_data(message_data: dict) -> None:  # pragma: no cover.
        """Private method to check if the message data is valid
            and contains all of the correct attributes"""
        if message_data.get('content') is None:
            raise ValueError('The content body of the message is missing.')
        if not isinstance(message_data.get('content'), str):
            raise ValueError(
                'Wrong data type, the content body of the message is not of type string.'
            )
        if len(message_data.get('content')) == 0:
            raise ValueError('The content body of the message is empty.')
        # Validate the UUIDs
        ChatService.__validate_uuid(message_data.get('sender_id'), 'sender_id')
        ChatService.__validate_uuid(message_data.get('receiver_id'), 'receiver_id')
        ChatService.__validate_uuid(message_data.get('chat_id'), 'chat_id')

    @staticmethod
    def __validate_uuid(
        uuid_to_test: str,
        id_to_check: str,
        version=4) -> None:  # pragma: no cover.
        """Validates if we have a correct uuid as an id
            uuid_to_test is the uuid we want to check
            id_to_check is the type of id we want to check (for exception message)
            conditionallity we can supply different versions, but we use version 4"""
        try:
            uuid.UUID(uuid_to_test, version=version)
        except ValueError as exc:
            raise ValueError(f"Invalid UUID for {id_to_check}") from exc
