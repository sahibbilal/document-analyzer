import os
import pdfplumber
from docx import Document as DocxDocument
import pandas as pd
from typing import Optional

class DocumentService:
    SUPPORTED_EXTENSIONS = {'.pdf', '.txt', '.docx', '.xlsx'}
    
    @staticmethod
    def extract_text(file_path: str, file_type: str) -> str:
        """Extract text content from various file types."""
        try:
            if file_type == 'pdf':
                return DocumentService._extract_from_pdf(file_path)
            elif file_type == 'txt':
                return DocumentService._extract_from_txt(file_path)
            elif file_type == 'docx':
                return DocumentService._extract_from_docx(file_path)
            elif file_type == 'xlsx':
                return DocumentService._extract_from_xlsx(file_path)
            else:
                raise ValueError(f"Unsupported file type: {file_type}")
        except Exception as e:
            raise Exception(f"Error extracting text from {file_type} file: {str(e)}")
    
    @staticmethod
    def _extract_from_pdf(file_path: str) -> str:
        """Extract text from PDF file."""
        text_content = []
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    text_content.append(text)
        return "\n\n".join(text_content)
    
    @staticmethod
    def _extract_from_txt(file_path: str) -> str:
        """Extract text from TXT file."""
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
            return file.read()
    
    @staticmethod
    def _extract_from_docx(file_path: str) -> str:
        """Extract text from Word document."""
        doc = DocxDocument(file_path)
        paragraphs = [para.text for para in doc.paragraphs if para.text.strip()]
        return "\n\n".join(paragraphs)
    
    @staticmethod
    def _extract_from_xlsx(file_path: str) -> str:
        """Extract text from Excel file."""
        try:
            # Read all sheets
            excel_file = pd.ExcelFile(file_path)
            all_sheets_text = []
            
            for sheet_name in excel_file.sheet_names:
                df = pd.read_excel(excel_file, sheet_name=sheet_name)
                # Convert DataFrame to text representation
                sheet_text = f"Sheet: {sheet_name}\n"
                sheet_text += df.to_string(index=False)
                all_sheets_text.append(sheet_text)
            
            return "\n\n".join(all_sheets_text)
        except Exception as e:
            raise Exception(f"Error reading Excel file: {str(e)}")
    
    @staticmethod
    def get_file_type(filename: str) -> Optional[str]:
        """Determine file type from filename extension."""
        ext = os.path.splitext(filename)[1].lower()
        if ext == '.pdf':
            return 'pdf'
        elif ext == '.txt':
            return 'txt'
        elif ext == '.docx':
            return 'docx'
        elif ext == '.xlsx':
            return 'xlsx'
        return None
    
    @staticmethod
    def is_supported_file(filename: str) -> bool:
        """Check if file type is supported."""
        file_type = DocumentService.get_file_type(filename)
        return file_type is not None
