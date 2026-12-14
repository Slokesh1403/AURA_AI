from src.database.connection import SessionLocal
from src.database.models import Conversation, ChatMessage
from src.database.connection import SessionLocal
from src.database.models import Conversation, ChatMessage


# =====================================
# CREATE CONVERSATION
# =====================================

def create_conversation(title="New Conversation"):

    db = SessionLocal()

    try:

        conversation = Conversation(title=title)

        db.add(conversation)
        db.commit()
        db.refresh(conversation)

        return conversation.id

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


# =====================================
# SAVE MESSAGE
# =====================================


def save_message(conversation_id, role, content, sources=None):

    db = SessionLocal()

    try:

        message = ChatMessage(
            conversation_id=conversation_id,
            role=role,
            content=content,
            sources=sources or []
        )

        db.add(message)
        db.commit()
        db.refresh(message)

        return {
            "id": message.id,
            "conversation_id": message.conversation_id,
            "role": message.role,
            "content": message.content,
            "sources": message.sources or [],
            "created_at": message.created_at
        }

    except Exception:

        db.rollback()
        raise

    finally:

        db.close()



# =====================================
# GET CONVERSATION MESSAGES
# =====================================



def get_conversation_messages(conversation_id):

    db = SessionLocal()

    try:

        messages = (
            db.query(ChatMessage)
            .filter(
                ChatMessage.conversation_id == conversation_id
            )
            .order_by(
                ChatMessage.created_at.asc()
            )
            .all()
        )

        result = []

        for message in messages:

            result.append({

                "id": message.id,

                "role": message.role,

                "content": message.content,

                "sources": message.sources or [],

                "created_at": message.created_at

            })

        return result

    except Exception:

        db.rollback()
        raise

    finally:

        db.close()




# =====================================
# GET ALL CONVERSATIONS
# =====================================

def get_all_conversations():

    db = SessionLocal()

    try:

        conversations = (
            db.query(Conversation)
            .order_by(Conversation.updated_at.desc())
            .all()
        )

        return [
            {
                "id": conversation.id,
                "title": conversation.title,
                "created_at": conversation.created_at,
                "updated_at": conversation.updated_at
            }
            for conversation in conversations
        ]

    finally:
        db.close()


# =====================================
# UPDATE CONVERSATION TITLE
# =====================================

def update_conversation_title(conversation_id, title):

    db = SessionLocal()

    try:

        conversation = (
            db.query(Conversation)
            .filter(
                Conversation.id == conversation_id
            )
            .first()
        )

        if conversation:

            conversation.title = title[:255]

            db.commit()

            return True

        return False

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


# =====================================
# DELETE CONVERSATION
# =====================================

def delete_conversation(conversation_id):

    db = SessionLocal()

    try:

        conversation = (
            db.query(Conversation)
            .filter(
                Conversation.id == conversation_id
            )
            .first()
        )

        if not conversation:

            return {
                "status": "not_found",
                "message": "Conversation not found."
            }

        db.delete(conversation)
        db.commit()

        return {
            "status": "success",
            "conversation_id": conversation_id,
            "message": "Conversation deleted successfully."
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


# =====================================
# SEARCH CONVERSATIONS BY TITLE
# =====================================

def search_conversations(search_query):

    if not search_query or not search_query.strip():
        return get_all_conversations()

    db = SessionLocal()

    try:

        conversations = (
            db.query(Conversation)
            .filter(
                Conversation.title.ilike(
                    f"%{search_query.strip()}%"
                )
            )
            .order_by(Conversation.updated_at.desc())
            .all()
        )

        return [
            {
                "id": conversation.id,
                "title": conversation.title,
                "created_at": conversation.created_at,
                "updated_at": conversation.updated_at
            }
            for conversation in conversations
        ]

    finally:
        db.close()


# =====================================
# SEARCH INSIDE CONVERSATION MESSAGES
# =====================================

def search_conversation_messages(search_query):

    if not search_query or not search_query.strip():
        return []

    db = SessionLocal()

    try:

        results = (
            db.query(
                ChatMessage,
                Conversation.title
            )
            .join(
                Conversation,
                ChatMessage.conversation_id == Conversation.id
            )
            .filter(
                ChatMessage.content.ilike(
                    f"%{search_query.strip()}%"
                )
            )
            .order_by(ChatMessage.created_at.desc())
            .all()
        )

        return [
            {
                "conversation_id": message.conversation_id,
                "conversation_title": title,
                "role": message.role,
                "content": message.content,
                "created_at": message.created_at
            }
            for message, title in results
        ]

    finally:
        db.close()
# =====================================
# SEARCH INSIDE CONVERSATION MESSAGES
# =====================================

def search_conversation_messages(search_query):

    if not search_query or not search_query.strip():
        return []

    db = SessionLocal()

    try:

        results = (
            db.query(
                ChatMessage,
                Conversation.title
            )
            .join(
                Conversation,
                ChatMessage.conversation_id == Conversation.id
            )
            .filter(
                ChatMessage.content.ilike(
                    f"%{search_query.strip()}%"
                )
            )
            .order_by(
                ChatMessage.created_at.desc()
            )
            .all()
        )

        return [
            {
                "conversation_id": message.conversation_id,
                "conversation_title": title,
                "role": message.role,
                "content": message.content,
                "created_at": message.created_at
            }
            for message, title in results
        ]

    finally:
        db.close()