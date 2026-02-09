#!/bin/bash
# Start script for backend

echo "Starting Document Analyzer Backend..."
echo "Make sure Ollama is running: ollama serve"
echo ""

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Start the server
uvicorn app.main:app --reload --port 8000
