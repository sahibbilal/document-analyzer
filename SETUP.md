# Setup Guide

This guide provides step-by-step instructions for setting up the Document Analyzer project from scratch.

## Quick Start

```bash
# 1. Clone the repository
git clone <repository-url>
cd document-analyzer

# 2. Backend setup
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your settings

# 3. Frontend setup
cd ../frontend
npm install

# 4. Start Ollama
ollama serve
ollama pull llama3.2:1b

# 5. Start backend (in backend directory)
python -m uvicorn app.main:app --reload --port 8000

# 6. Start frontend (in frontend directory, new terminal)
npm run dev
```

## Detailed Setup

### Step 1: Prerequisites Check

Verify you have the required software:

```bash
# Check Python version (need 3.8+)
python --version

# Check Node.js version (need 18+)
node --version

# Check npm
npm --version

# Check if Ollama is installed
ollama --version
```

### Step 2: Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment:**
   - **Windows (PowerShell):**
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **Windows (CMD):**
     ```cmd
     venv\Scripts\activate.bat
     ```
   - **Linux/Mac:**
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Create environment file:**
   ```bash
   # Copy from example
   cp .env.example .env
   
   # Or create manually
   ```

6. **Edit `.env` file:**
   ```env
   OLLAMA_BASE_URL=http://localhost:11434
   OLLAMA_MODEL=llama3.2:1b
   DATABASE_URL=sqlite:///./document_analyzer.db
   ```

### Step 3: Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

### Step 4: Ollama Setup

1. **Install Ollama:**
   - Download from [ollama.ai](https://ollama.ai)
   - Follow installation instructions for your OS

2. **Start Ollama server:**
   ```bash
   ollama serve
   ```

3. **Download a model:**
   ```bash
   # List available models
   ollama list
   
   # Pull a model (choose one)
   ollama pull llama3.2:1b  # Small, fast
   ollama pull llama2       # Balanced
   ollama pull mistral      # High quality
   ```

4. **Update `.env` file** with the model name you downloaded

### Step 5: Running the Application

1. **Start Ollama** (if not already running):
   ```bash
   ollama serve
   ```

2. **Start Backend** (Terminal 1):
   ```bash
   cd backend
   .\venv\Scripts\Activate.ps1  # Activate venv
   python -m uvicorn app.main:app --reload --port 8000
   ```

3. **Start Frontend** (Terminal 2):
   ```bash
   cd frontend
   npm run dev
   ```

4. **Access the application:**
   - Open browser: `http://localhost:3000`
   - API docs: `http://localhost:8000/docs`

## Verification

### Test Backend

```bash
# Health check
curl http://localhost:8000/health

# Should return: {"status":"healthy"}
```

### Test Frontend

- Open `http://localhost:3000` in browser
- You should see the Document Analyzer interface

### Test File Upload

1. Upload a test file (PDF, TXT, DOCX, or XLSX)
2. Check backend console for upload logs
3. File should appear in document list

### Test Chat

1. Select an uploaded document
2. Ask a question
3. Check backend console for Ollama connection logs
4. Should receive an AI response

## Common Setup Issues

### Python Virtual Environment

**Issue**: `venv\Scripts\Activate.ps1` not found
**Solution**: Make sure you're in the `backend` directory and venv was created successfully

### Module Not Found

**Issue**: `ModuleNotFoundError: No module named 'requests'`
**Solution**: 
```bash
cd backend
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Ollama Connection Failed

**Issue**: Cannot connect to Ollama
**Solution**:
1. Ensure Ollama is running: `ollama serve`
2. Check model is downloaded: `ollama list`
3. Verify `.env` file has correct `OLLAMA_BASE_URL`

### Port Already in Use

**Issue**: Port 8000 or 3000 already in use
**Solution**:
- Backend: Change port in uvicorn command: `--port 8001`
- Frontend: Change port in `vite.config.js`
- Update proxy in `vite.config.js` if backend port changed

## Next Steps

After setup is complete:
1. Read the main [README.md](README.md) for usage instructions
2. Check [CONTRIBUTING.md](CONTRIBUTING.md) if you want to contribute
3. Review API documentation at `http://localhost:8000/docs`

## Getting Help

If you encounter issues:
1. Check the [Troubleshooting section](README.md#troubleshooting) in README
2. Review backend/frontend console logs
3. Open an issue on GitHub with error details
