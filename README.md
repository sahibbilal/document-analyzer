# Document Analyzer

A full-stack web application that allows you to upload documents (PDF, TXT, DOCX, XLSX), ask questions about them, and get AI-powered summaries and extractions using a local LLM via Ollama.

## Features

- **Multi-format Support**: Upload and analyze PDF, text, Word (.docx), and Excel (.xlsx) files
- **Question & Answer**: Ask questions about uploaded documents and get AI-powered answers
- **Document Summarization**: Generate comprehensive summaries of documents
- **Conversation History**: Track and review past conversations about documents
- **Modern UI**: Clean, responsive interface built with React
- **Local AI**: Uses Ollama for privacy-focused, local document analysis

## Screenshots

- Upload documents via drag-and-drop or file selection
- Interactive chat interface for document Q&A
- Conversation history sidebar
- Document list with metadata

## Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - Database ORM
- **Ollama** - Local LLM integration
- **pdfplumber** - PDF text extraction
- **python-docx** - Word document processing
- **openpyxl** - Excel file processing
- **pandas** - Data processing

### Frontend
- **React** - UI framework
- **Vite** - Build tool and dev server
- **Axios** - HTTP client
- **react-dropzone** - File upload component

## Prerequisites

1. **Python 3.8+** - For the backend (Python 3.14 tested)
2. **Node.js 18+** - For the frontend (Node.js 16 works with Vite 4.x)
3. **Ollama** - Local LLM server ([Download from ollama.ai](https://ollama.ai))
4. **Ollama Model** - Download a model (e.g., `ollama pull llama3.2:1b`)

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd document-analyzer
```

### 2. Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
- **Windows**: `venv\Scripts\activate`
- **Linux/Mac**: `source venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create a `.env` file:
```bash
# Copy from example or create new
cp .env.example .env
```

6. Edit `.env` and configure:
```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:1b
DATABASE_URL=sqlite:///./document_analyzer.db
```

**Note**: Update `OLLAMA_MODEL` to match the model you have installed. Check available models with `ollama list`.

### 3. Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

## Running the Application

### 1. Start Ollama

Make sure Ollama is running on your system:
```bash
ollama serve
```

Verify a model is available:
```bash
ollama list
```

If no models are installed, pull one:
```bash
ollama pull llama3.2:1b
# or
ollama pull llama2
# or
ollama pull mistral
```

### 2. Start the Backend

From the `backend` directory:
```bash
# Activate virtual environment first
.\venv\Scripts\Activate.ps1  # Windows PowerShell
# or
source venv/bin/activate     # Linux/Mac

# Start the server
python -m uvicorn app.main:app --reload --port 8000
```

Or use the start script:
```bash
.\start.bat  # Windows
# or
./start.sh   # Linux/Mac
```

The API will be available at `http://localhost:8000`

### 3. Start the Frontend

From the `frontend` directory:
```bash
npm run dev
```

The application will be available at `http://localhost:3000`

## Usage

### Uploading Documents

1. **Upload a Document**: 
   - Drag and drop a file onto the upload area, or click to select
   - Supported formats: PDF, TXT, DOCX, XLSX
   - Wait for the upload to complete

2. **Select a Document**:
   - Click on a document from the list to start analyzing it
   - View document metadata (filename, type, upload date)

### Asking Questions

1. **Ask Questions**:
   - Type your question in the chat input field
   - Press Enter or click Send
   - Get AI-powered answers based on the document content
   - The system maintains conversation context

2. **Generate Summary**:
   - Click the "Generate Summary" button to get an overview of the document
   - The summary is saved as a conversation

### Managing Conversations

- **View History**: Past conversations are saved and displayed in the sidebar
- **Switch Conversations**: Click on a conversation to view its messages
- **New Conversation**: Each document can have multiple conversation threads

## Project Structure

```
document-analyzer/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app entry point
│   │   ├── models.py            # Database models
│   │   ├── schemas.py           # Pydantic schemas
│   │   ├── database.py          # Database configuration
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── document_service.py    # Document processing
│   │   │   ├── llm_service.py         # Ollama integration
│   │   │   └── conversation_service.py # Chat history
│   │   └── api/
│   │       ├── __init__.py
│   │       ├── documents.py     # Document endpoints
│   │       └── chat.py          # Chat endpoints
│   ├── requirements.txt
│   ├── .env.example
│   ├── start.bat                # Windows start script
│   └── start.sh                 # Linux/Mac start script
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── FileUpload.jsx
│   │   │   ├── DocumentList.jsx
│   │   │   ├── ChatInterface.jsx
│   │   │   └── ConversationHistory.jsx
│   │   ├── services/
│   │   │   └── api.js           # API client
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.jsx
│   │   └── index.css
│   ├── package.json
│   ├── vite.config.js
│   └── index.html
├── uploads/                      # Temporary document storage (gitignored)
├── .gitignore
└── README.md
```

## API Documentation

### Base URL
```
http://localhost:8000/api
```

### Document Endpoints

#### Upload Document
```http
POST /api/documents/upload
Content-Type: multipart/form-data

Body: file (PDF, TXT, DOCX, XLSX)
```

**Response:**
```json
{
  "id": 1,
  "filename": "document.pdf",
  "file_type": "pdf",
  "upload_date": "2024-01-01T12:00:00"
}
```

#### List Documents
```http
GET /api/documents/
```

**Response:**
```json
[
  {
    "id": 1,
    "filename": "document.pdf",
    "file_type": "pdf",
    "upload_date": "2024-01-01T12:00:00"
  }
]
```

#### Get Document
```http
GET /api/documents/{document_id}
```

#### Delete Document
```http
DELETE /api/documents/{document_id}
```

### Chat Endpoints

#### Ask Question
```http
POST /api/chat/ask
Content-Type: application/json

{
  "document_id": 1,
  "question": "What is the main topic?",
  "conversation_id": null  // Optional: continue existing conversation
}
```

**Response:**
```json
{
  "answer": "The main topic is...",
  "conversation_id": 1,
  "message_id": 2
}
```

#### Generate Summary
```http
POST /api/chat/summarize
Content-Type: application/json

{
  "document_id": 1
}
```

**Response:**
```json
{
  "summary": "This document discusses...",
  "conversation_id": 1
}
```

#### List Conversations
```http
GET /api/chat/conversations?document_id=1
```

#### Get Conversation
```http
GET /api/chat/conversations/{conversation_id}
```

## Configuration

### Environment Variables

Create a `.env` file in the `backend` directory:

```env
# Ollama Configuration
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:1b

# Database Configuration
DATABASE_URL=sqlite:///./document_analyzer.db
```

### Model Selection

Choose an Ollama model based on your needs:

- **llama3.2:1b** - Fast, lightweight (recommended for testing)
- **llama2** - Balanced performance
- **mistral** - High quality responses
- **llama3** - Latest Llama model

Check available models: `ollama list`  
Pull a model: `ollama pull <model-name>`

## Troubleshooting

### Backend Issues

#### ModuleNotFoundError
If you get import errors, make sure all dependencies are installed:
```bash
cd backend
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

#### Database Errors
- The SQLite database is created automatically on first run
- If issues occur, delete `document_analyzer.db` and restart the backend
- Database file location: `backend/document_analyzer.db`

#### Port Already in Use
If port 8000 is already in use:
```bash
# Change port in the command
python -m uvicorn app.main:app --reload --port 8001
```
Then update frontend `vite.config.js` proxy target.

### Frontend Issues

#### Node.js Version Issues
- **Error**: "Unsupported engine" or Vite server errors
- **Solution**: Upgrade to Node.js 18 or higher
  - Download from [nodejs.org](https://nodejs.org/)
  - Or use nvm: `nvm install 18 && nvm use 18`
  - Verify: `node --version` should show v18.x.x or higher

#### Build Errors
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Ollama Issues

#### Connection Errors
- Ensure Ollama is running: `ollama serve`
- Check the `OLLAMA_BASE_URL` in your `.env` file
- Verify the model exists: `ollama list`
- Test connection: `curl http://localhost:11434/api/tags`

#### Model Not Found
- Pull the model: `ollama pull <model-name>`
- Update `.env` with correct model name
- Restart backend server

### File Upload Issues

#### Upload Timeout
- Check backend is running: `http://localhost:8000/health`
- Verify file size isn't too large
- Check backend console for errors
- Ensure uploads directory is writable

#### Unsupported File Type
- Supported: PDF, TXT, DOCX, XLSX only
- Check file extension matches file type
- Try a different file format

#### Extraction Errors
- File may be corrupted or password-protected
- PDFs with images may have limited text
- Excel files with complex formatting may not extract perfectly

### General Issues

#### CORS Errors
- Backend CORS is configured for `localhost:3000` and `127.0.0.1:3000`
- If using a different port, update `backend/app/main.py`

#### Frontend Vulnerabilities
- **Note**: If using Node.js 16, there are 2 moderate vulnerabilities in esbuild (dev dependency only)
- These vulnerabilities only affect the development server, not production builds
- **Recommended**: Upgrade to Node.js 18+ to use Vite 6+ which has all vulnerabilities fixed
- **Workaround**: The vulnerabilities are acceptable for development. Production builds are not affected

## Development

### Running in Development Mode

Both backend and frontend support hot-reload:

- **Backend**: Uses `--reload` flag (auto-restarts on code changes)
- **Frontend**: Vite HMR (Hot Module Replacement) updates instantly

### Database Migrations

The database schema is managed by SQLAlchemy. Tables are created automatically on first run.

To reset the database:
```bash
# Delete the database file
rm backend/document_analyzer.db
# Restart backend (tables will be recreated)
```

### Adding New File Types

To add support for new file types:

1. Update `DocumentService.SUPPORTED_EXTENSIONS` in `backend/app/services/document_service.py`
2. Add extraction method `_extract_from_<type>`
3. Update `get_file_type()` method
4. Update frontend `FileUpload.jsx` accept types

## Production Deployment

### Backend

1. Set production environment variables
2. Use a production ASGI server:
```bash
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

3. Use a reverse proxy (nginx) for SSL and static files

### Frontend

1. Build for production:
```bash
cd frontend
npm run build
```

2. Serve the `dist` folder with a web server (nginx, Apache, etc.)

### Environment Setup

- Set `OLLAMA_BASE_URL` to your Ollama server URL
- Use a production database (PostgreSQL recommended)
- Configure CORS for your domain
- Set up SSL certificates

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

MIT License

Copyright (c) 2024

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Acknowledgments

- [Ollama](https://ollama.ai) - For providing local LLM capabilities
- [FastAPI](https://fastapi.tiangolo.com) - For the excellent Python web framework
- [React](https://react.dev) - For the UI framework
- [Vite](https://vitejs.dev) - For the build tool

## Support

For issues, questions, or contributions, please open an issue on GitHub.
