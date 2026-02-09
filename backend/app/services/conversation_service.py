from sqlalchemy.orm import Session
from app.models import Conversation, Message, Document
from app.schemas import ConversationCreate, MessageCreate
from typing import List, Optional

class ConversationService:
    @staticmethod
    def create_conversation(db: Session, document_id: int) -> Conversation:
        """Create a new conversation for a document."""
        conversation = Conversation(document_id=document_id)
        db.add(conversation)
        db.commit()
        db.refresh(conversation)
        return conversation
    
    @staticmethod
    def get_conversation(db: Session, conversation_id: int) -> Optional[Conversation]:
        """Get a conversation by ID."""
        return db.query(Conversation).filter(Conversation.id == conversation_id).first()
    
    @staticmethod
    def get_conversations_by_document(db: Session, document_id: int) -> List[Conversation]:
        """Get all conversations for a document."""
        return db.query(Conversation).filter(Conversation.document_id == document_id).all()
    
    @staticmethod
    def add_message(db: Session, conversation_id: int, role: str, content: str) -> Message:
        """Add a message to a conversation."""
        message = Message(
            conversation_id=conversation_id,
            role=role,
            content=content
        )
        db.add(message)
        db.commit()
        db.refresh(message)
        return message
    
    @staticmethod
    def get_conversation_history(db: Session, conversation_id: int) -> List[dict]:
        """Get conversation history as a list of messages."""
        conversation = ConversationService.get_conversation(db, conversation_id)
        if not conversation:
            return []
        
        return [
            {"role": msg.role, "content": msg.content}
            for msg in conversation.messages
        ]
