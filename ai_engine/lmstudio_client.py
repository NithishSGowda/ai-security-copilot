"""LM Studio client for local LLM integration."""
import requests
from typing import Optional


class LMStudioClient:
    """Client for LM Studio local server (OpenAI-compatible API)."""
    
    def __init__(self, base_url: str = "http://localhost:1234", model: str = "local-model"):
        self.base_url = base_url
        self.model = model
        self.api_url = f"{base_url}/v1/chat/completions"
        
    def generate(self, prompt: str) -> Optional[str]:
        """Generate text using LM Studio API."""
        try:
            payload = {
                "model": self.model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.7,
                "max_tokens": 2000
            }
            
            response = requests.post(self.api_url, json=payload, timeout=120)
            
            if response.status_code == 200:
                data = response.json()
                return data["choices"][0]["message"]["content"]
            return None
                
        except Exception as e:
            print(f"LM Studio error: {e}")
            return None
    
    def check_connection(self) -> bool:
        """Check if LM Studio is running."""
        try:
            response = requests.get(f"{self.base_url}/v1/models", timeout=5)
            return response.status_code == 200
        except:
            return False
