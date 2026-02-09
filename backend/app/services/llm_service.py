import ollama
import os
from typing import Optional
from dotenv import load_dotenv
import requests

load_dotenv()

class LLMService:
    def __init__(self):
        self.base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.model = os.getenv("OLLAMA_MODEL", "llama3.2:1b")
        print(f"Initializing LLM Service with model: {self.model} at {self.base_url}")
        # Initialize ollama client with base URL
        try:
            self.client = ollama.Client(host=self.base_url)
            # Test connection
            self._test_connection()
            print(f"Successfully connected to Ollama. Using model: {self.model}")
        except Exception as e:
            print(f"Warning: Could not initialize Ollama client: {e}")
            self.client = None
    
    def _test_connection(self):
        """Test if Ollama is running and accessible."""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code != 200:
                raise Exception(f"Ollama server returned status {response.status_code}")
        except requests.exceptions.ConnectionError:
            raise Exception(f"Cannot connect to Ollama at {self.base_url}. Make sure Ollama is running: 'ollama serve'")
        except Exception as e:
            raise Exception(f"Error connecting to Ollama: {str(e)}")
    
    def ask_question(self, question: str, document_content: str, conversation_history: Optional[list] = None) -> str:
        """Ask a question about a document with optional conversation history."""
        # Build context from document
        context = f"Document Content:\n{document_content}\n\n"
        
        # Build conversation history if available
        history_context = ""
        if conversation_history:
            history_context = "Previous conversation:\n"
            for msg in conversation_history[-5:]:  # Last 5 messages for context
                role = "User" if msg.get("role") == "user" else "Assistant"
                history_context += f"{role}: {msg.get('content')}\n"
            history_context += "\n"
        
        # Construct prompt
        prompt = f"{context}{history_context}Question: {question}\n\nAnswer based on the document content:"
        
        if not self.client:
            raise Exception("Ollama client not initialized. Check server connection.")
        
        try:
            # Try the ollama client API
            response = self.client.generate(
                model=self.model,
                prompt=prompt,
                stream=False
            )
            # Handle different response formats
            if isinstance(response, dict):
                return response.get('response', '').strip()
            elif hasattr(response, 'response'):
                return response.response.strip()
            else:
                return str(response).strip()
        except AttributeError:
            # Fallback to direct API call if client API is different
            import requests
            try:
                api_response = requests.post(
                    f"{self.base_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "stream": False
                    },
                    timeout=120
                )
                api_response.raise_for_status()
                result = api_response.json()
                return result.get('response', '').strip()
            except requests.exceptions.RequestException as e:
                raise Exception(f"Error calling Ollama API: {str(e)}")
        except Exception as e:
            import traceback
            error_trace = traceback.format_exc()
            print(f"Error calling Ollama: {str(e)}\n{error_trace}")
            raise Exception(f"Error calling Ollama: {str(e)}")
    
    def generate_summary(self, document_content: str) -> str:
        """Generate a summary of the document."""
        # Truncate very long documents for summary
        max_chars = 10000
        content = document_content[:max_chars] if len(document_content) > max_chars else document_content
        
        prompt = f"Document Content:\n{content}\n\nPlease provide a comprehensive summary of this document. Include key points, main themes, and important details."
        
        if not self.client:
            raise Exception("Ollama client not initialized. Check server connection.")
        
        try:
            # Try the ollama client API
            response = self.client.generate(
                model=self.model,
                prompt=prompt,
                stream=False
            )
            # Handle different response formats
            if isinstance(response, dict):
                return response.get('response', '').strip()
            elif hasattr(response, 'response'):
                return response.response.strip()
            else:
                return str(response).strip()
        except AttributeError:
            # Fallback to direct API call if client API is different
            try:
                api_response = requests.post(
                    f"{self.base_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "stream": False
                    },
                    timeout=120
                )
                api_response.raise_for_status()
                result = api_response.json()
                return result.get('response', '').strip()
            except requests.exceptions.RequestException as e:
                raise Exception(f"Error calling Ollama API: {str(e)}")
        except Exception as e:
            raise Exception(f"Error generating summary: {str(e)}")
