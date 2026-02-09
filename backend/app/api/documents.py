from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Document
from app.schemas import DocumentResponse
from app.services.document_service import DocumentService
import os
import shutil
from typing import List
from pathlib import Path

router = APIRouter()

# Create uploads directory if it doesn't exist (relative to backend directory)
BASE_DIR = Path(__file__).resolve().parent.parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

@router.post("/upload", response_model=DocumentResponse)
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Upload and process a document (PDF, TXT, DOCX, XLSX)."""
    import time
    start_time = time.time()
    
    # Validate file exists
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    
    print(f"Received upload request for file: {file.filename}")
    
    # Validate file type
    if not DocumentService.is_supported_file(file.filename):
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type. Supported types: PDF, TXT, DOCX, XLSX"
        )
    
    # Save uploaded file temporarily
    file_type = DocumentService.get_file_type(file.filename)
    
    # Sanitize filename to prevent path traversal
    safe_filename = os.path.basename(file.filename)
    if not safe_filename or safe_filename != file.filename:
        raise HTTPException(status_code=400, detail="Invalid filename")
    
    file_path = UPLOAD_DIR / safe_filename
    file_path_str = str(file_path)
    
    # Ensure uploads directory exists
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    
    try:
        print(f"Saving file to: {file_path_str}")
        # Read file content in chunks to avoid memory issues
        with open(file_path_str, "wb") as buffer:
            while True:
                chunk = await file.read(8192)  # Read in 8KB chunks
                if not chunk:
                    break
                buffer.write(chunk)
        print(f"File saved successfully")
        
        # Get file size
        file_size = os.path.getsize(file_path_str)
        print(f"File size: {file_size} bytes")
        
        print(f"Extracting text from {file_type} file...")
        # Extract text content
        content = DocumentService.extract_text(file_path_str, file_type)
        print(f"Extracted {len(content)} characters from document")
        
        if not content.strip():
            raise HTTPException(
                status_code=400,
                detail="Could not extract text from the document. The file may be empty or corrupted."
            )
        
        # Save to database
        db_document = Document(
            filename=file.filename,
            file_type=file_type,
            content=content
        )
        db.add(db_document)
        db.commit()
        db.refresh(db_document)
        
        # Clean up temporary file
        if file_path.exists():
            file_path.unlink()
        
        elapsed_time = time.time() - start_time
        print(f"Upload completed successfully in {elapsed_time:.2f} seconds")
        return db_document
    
    except HTTPException:
        # Re-raise HTTP exceptions
        if file_path.exists():
            file_path.unlink()
        raise
    except Exception as e:
        # Clean up on error and log the actual error
        import traceback
        error_details = traceback.format_exc()
        print(f"Error uploading document: {error_details}")  # Log for debugging
        
        if file_path.exists():
            file_path.unlink()
        raise HTTPException(status_code=500, detail=f"Error processing document: {str(e)}")

@router.get("/", response_model=List[DocumentResponse])
async def list_documents(db: Session = Depends(get_db)):
    """List all uploaded documents."""
    documents = db.query(Document).order_by(Document.upload_date.desc()).all()
    return documents

@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(document_id: int, db: Session = Depends(get_db)):
    """Get a specific document by ID."""
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    return document

@router.delete("/{document_id}")
async def delete_document(document_id: int, db: Session = Depends(get_db)):
    """Delete a document and its conversations."""
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    db.delete(document)
    db.commit()
    return {"message": "Document deleted successfully"}
