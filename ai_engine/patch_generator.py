"""Secure patch generator using AI."""
from typing import Dict, Optional
from .unified_client import UnifiedAIClient


class PatchGenerator:
    """Generates secure code patches using AI."""
    
    def __init__(self, backend: str = "auto", model: str = None):
        self.client = UnifiedAIClient(backend=backend, model=model)
        
    def generate_patch(self, vulnerability: Dict) -> Optional[str]:
        """
        Generate secure code patch for a vulnerability.
        
        Args:
            vulnerability: Vulnerability dictionary with code
            
        Returns:
            Secure code patch as string
        """
        prompt = self._build_patch_prompt(vulnerability)
        response = self.client.generate(prompt)
        
        return response if response else "Unable to generate patch"
    
    def _build_patch_prompt(self, vuln: Dict) -> str:
        """Build prompt for patch generation."""
        code = vuln.get("code", "")
        
        prompt = f"""You are a security engineer. Fix this vulnerable code:

Vulnerability: {vuln.get('vulnerability', 'Unknown')}
Issue: {vuln.get('description', 'Security issue')}

Vulnerable code:
{code}

Provide ONLY the corrected secure code without explanations. Make minimal changes to fix the security issue."""
        
        return prompt
