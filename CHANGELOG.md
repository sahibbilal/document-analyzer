# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-01-XX

### Added
- Initial release of Document Analyzer
- Support for PDF, TXT, DOCX, and XLSX file uploads
- Document text extraction for all supported formats
- AI-powered question answering using Ollama
- Document summarization feature
- Conversation history tracking
- Modern React frontend with drag-and-drop file upload
- FastAPI backend with RESTful API
- SQLite database for document and conversation storage
- CORS configuration for frontend-backend communication
- Error handling and validation
- Comprehensive documentation

### Features
- Multi-format document support (PDF, TXT, DOCX, XLSX)
- Local LLM integration via Ollama
- Real-time chat interface
- Conversation management
- Document list with metadata
- Responsive UI design

### Technical Details
- Backend: FastAPI, SQLAlchemy, Ollama client
- Frontend: React, Vite, Axios
- Database: SQLite
- AI: Ollama with configurable models
