"""OpenAI client for AI integration."""
import os
from typing import Optional


class OpenAIClient:
    """Client for OpenAI API."""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-3.5-turbo"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model = model
        
    def generate(self, prompt: str) -> Optional[str]:
        """Generate text using OpenAI API."""
        if not self.api_key:
            return "OpenAI API key not set. Set OPENAI_API_KEY environment variable."
        
        try:
            from openai import OpenAI
            
            client = OpenAI(api_key=self.api_key)
            
            response = client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1000
            )
            
            return response.choices[0].message.content
            
        except ImportError:
            return "OpenAI package not installed. Run: pip install openai"
        except Exception as e:
            return f"OpenAI error: {str(e)}"
    
    def check_connection(self) -> bool:
        """Check if API key is set."""
        return self.api_key is not None
