"""Google AI (Gemini) client for vulnerability analysis."""
import os
import requests


class GoogleAIClient:
    """Client for Google AI (Gemini) API."""
    
    def __init__(self, api_key: str = None, model: str = "gemini-2.5-flash"):
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        self.model = model
        self.base_url = "https://generativelanguage.googleapis.com/v1beta/models"
    
    def generate(self, prompt: str) -> str:
        """Generate response from Google AI."""
        if not self.api_key:
            return "Error: GOOGLE_API_KEY not set"
        
        try:
            url = f"{self.base_url}/{self.model}:generateContent?key={self.api_key}"
            
            payload = {
                "contents": [{
                    "parts": [{
                        "text": prompt
                    }]
                }]
            }
            
            response = requests.post(url, json=payload, timeout=30)
            
            if response.status_code == 200:
                data = response.json()
                if 'candidates' in data and len(data['candidates']) > 0:
                    return data['candidates'][0]['content']['parts'][0]['text']
                return "No response generated"
            else:
                return f"Google AI error: {response.text}"
                
        except Exception as e:
            return f"Google AI error: {str(e)}"
    
    def check_connection(self) -> bool:
        """Check if API key is valid."""
        if not self.api_key:
            return False
        
        try:
            response = self.generate("Hello")
            return "error" not in response.lower()
        except:
            return False
