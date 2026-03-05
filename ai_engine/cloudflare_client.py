"""Cloudflare Workers AI client for free AI inference."""
import requests
from typing import Optional


class CloudflareAIClient:
    """Client for Cloudflare Workers AI."""
    
    def __init__(self, account_id: str = None, api_token: str = None):
        """
        Initialize Cloudflare AI client.
        
        Get credentials from: https://dash.cloudflare.com/
        - Account ID: In dashboard URL
        - API Token: My Profile → API Tokens → Create Token
        """
        self.account_id = account_id
        self.api_token = api_token
        self.base_url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run"
        self.model = "@cf/meta/llama-3-8b-instruct"  # Free model
        
    def generate(self, prompt: str) -> Optional[str]:
        """Generate text using Cloudflare AI."""
        if not self.account_id or not self.api_token:
            return "Cloudflare AI not configured. Set CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN"
        
        try:
            headers = {
                "Authorization": f"Bearer {self.api_token}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "messages": [
                    {"role": "user", "content": prompt}
                ]
            }
            
            response = requests.post(
                f"{self.base_url}/{self.model}",
                headers=headers,
                json=payload,
                timeout=60
            )
            
            if response.status_code == 200:
                data = response.json()
                return data.get("result", {}).get("response", "")
            else:
                return f"Cloudflare AI error: {response.status_code}"
                
        except Exception as e:
            return f"Cloudflare AI error: {str(e)}"
    
    def check_connection(self) -> bool:
        """Check if Cloudflare AI is configured."""
        return bool(self.account_id and self.api_token)
