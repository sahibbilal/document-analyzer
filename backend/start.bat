@echo off
REM Start script for backend (Windows)

echo Starting Document Analyzer Backend...
echo Make sure Ollama is running: ollama serve
echo.

REM Activate virtual environment if it exists
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
    python -m uvicorn app.main:app --reload --port 8000
) else (
    echo Virtual environment not found. Using system Python...
    python -m uvicorn app.main:app --reload --port 8000
)
