"""Groq client for free AI integration."""
import os
from typing import Optional


class GroqClient:
    """Client for Groq API (free and fast)."""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "llama-3.3-70b-versatile"):
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        self.model = model
        self.base_url = "https://api.groq.com/openai/v1/chat/completions"
        
    def generate(self, prompt: str) -> Optional[str]:
        """Generate text using Groq API."""
        if not self.api_key:
            return "Groq API key not set. Get free key from: https://console.groq.com/"
        
        try:
            import requests
            
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": self.model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.7,
                "max_tokens": 1000
            }
            
            response = requests.post(self.base_url, headers=headers, json=data, timeout=30)
            
            if response.status_code == 200:
                return response.json()["choices"][0]["message"]["content"]
            else:
                return f"Groq error: {response.text}"
            
        except Exception as e:
            return f"Groq error: {str(e)}"
    
    def check_connection(self) -> bool:
        """Check if API key is set."""
        return self.api_key is not None
