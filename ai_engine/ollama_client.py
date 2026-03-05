"""Ollama client for local LLM integration."""
import requests
import json
from typing import Dict, Optional


class OllamaClient:
    """Client for interacting with local Ollama LLM."""
    
    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3"):
        self.base_url = base_url
        self.model = model
        self.generate_url = f"{base_url}/api/generate"
        
    def generate(self, prompt: str, stream: bool = False) -> Optional[str]:
        """
        Generate text using Ollama API.
        
        Args:
            prompt: Input prompt for the model
            stream: Whether to stream the response
            
        Returns:
            Generated text or None if error
        """
        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": stream
            }
            
            print(f"[Ollama] Sending request to {self.generate_url} with model {self.model}")
            
            response = requests.post(
                self.generate_url,
                json=payload,
                timeout=180
            )
            
            print(f"[Ollama] Response status: {response.status_code}")
            
            if response.status_code == 200:
                if stream:
                    result = self._handle_stream(response)
                else:
                    data = response.json()
                    result = data.get("response", "")
                
                print(f"[Ollama] Generated {len(result)} characters")
                return result
            else:
                error_msg = f"Ollama API error: {response.status_code} - {response.text}"
                print(error_msg)
                return error_msg
                
        except requests.exceptions.ConnectionError as e:
            error_msg = f"Cannot connect to Ollama at {self.base_url}. Ensure Ollama is running: `ollama serve`"
            print(error_msg)
            return error_msg
        except requests.exceptions.Timeout:
            error_msg = "Ollama request timed out after 180 seconds"
            print(error_msg)
            return error_msg
        except Exception as e:
            error_msg = f"Ollama error: {str(e)}"
            print(error_msg)
            return error_msg
    
    def _handle_stream(self, response) -> str:
        """Handle streaming response from Ollama."""
        full_response = ""
        for line in response.iter_lines():
            if line:
                data = json.loads(line)
                if "response" in data:
                    full_response += data["response"]
        return full_response
    
    def check_connection(self) -> bool:
        """Check if Ollama is running and accessible."""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except:
            return False
