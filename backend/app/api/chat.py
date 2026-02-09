from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Document, Conversation
from app.schemas import ChatRequest, ChatResponse, SummaryRequest, SummaryResponse, ConversationResponse
from app.services.llm_service import LLMService
from app.services.conversation_service import ConversationService
from typing import List

router = APIRouter()
llm_service = LLMService()

@router.post("/ask", response_model=ChatResponse)
async def ask_question(
    request: ChatRequest,
    db: Session = Depends(get_db)
):
    """Ask a question about a document."""
    # Get document
    document = db.query(Document).filter(Document.id == request.document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    # Get or create conversation
    if request.conversation_id:
        conversation = ConversationService.get_conversation(db, request.conversation_id)
        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found")
        if conversation.document_id != request.document_id:
            raise HTTPException(status_code=400, detail="Conversation does not belong to this document")
    else:
        conversation = ConversationService.create_conversation(db, request.document_id)
    
    # Get conversation history
    history = ConversationService.get_conversation_history(db, conversation.id)
    
    # Add user message
    user_message = ConversationService.add_message(
        db, conversation.id, "user", request.question
    )
    
    # Get answer from LLM
    try:
        answer = llm_service.ask_question(
            request.question,
            document.content,
            history
        )
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"Error in ask_question: {error_details}")  # Log for debugging
        raise HTTPException(status_code=500, detail=f"Error generating answer: {str(e)}")
    
    # Add assistant message
    assistant_message = ConversationService.add_message(
        db, conversation.id, "assistant", answer
    )
    
    return ChatResponse(
        answer=answer,
        conversation_id=conversation.id,
        message_id=assistant_message.id
    )

@router.post("/summarize", response_model=SummaryResponse)
async def summarize_document(
    request: SummaryRequest,
    db: Session = Depends(get_db)
):
    """Generate a summary of a document."""
    # Get document
    document = db.query(Document).filter(Document.id == request.document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    # Generate summary
    try:
        summary = llm_service.generate_summary(document.content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating summary: {str(e)}")
    
    # Create conversation for summary
    conversation = ConversationService.create_conversation(db, request.document_id)
    
    # Add summary as assistant message
    ConversationService.add_message(
        db, conversation.id, "assistant", f"Summary:\n\n{summary}"
    )
    
    return SummaryResponse(
        summary=summary,
        conversation_id=conversation.id
    )

@router.get("/conversations", response_model=List[ConversationResponse])
async def list_conversations(
    document_id: int = None,
    db: Session = Depends(get_db)
):
    """List conversations, optionally filtered by document."""
    if document_id:
        conversations = ConversationService.get_conversations_by_document(db, document_id)
    else:
        conversations = db.query(Conversation).order_by(Conversation.created_at.desc()).all()
    return conversations

@router.get("/conversations/{conversation_id}", response_model=ConversationResponse)
async def get_conversation(
    conversation_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific conversation with all messages."""
    conversation = ConversationService.get_conversation(db, conversation_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return conversation
