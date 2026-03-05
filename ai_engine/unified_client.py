"""Unified AI client supporting multiple backends."""
from typing import Optional
import os
import sys

# Add parent directory to path for config import
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from config import (
        GROQ_API_KEY, GOOGLE_API_KEY, DEFAULT_GROQ_MODEL, DEFAULT_GOOGLE_MODEL, AUTO_FALLBACK,
        USE_LOCAL_AI, LOCAL_AI_BACKEND, OLLAMA_URL, OLLAMA_MODEL,
        LMSTUDIO_URL, LMSTUDIO_MODEL, LOCALAI_URL, LOCALAI_MODEL
    )
    print(f"Config loaded: USE_LOCAL_AI={USE_LOCAL_AI}, OLLAMA_MODEL={OLLAMA_MODEL}")
except Exception as e:
    print(f"Config import failed: {e}")
    GROQ_API_KEY = None
    GOOGLE_API_KEY = None
    DEFAULT_GROQ_MODEL = "llama-3.3-70b-versatile"
    DEFAULT_GOOGLE_MODEL = "gemini-2.5-flash"
    AUTO_FALLBACK = True
    USE_LOCAL_AI = True  # Force enable
    LOCAL_AI_BACKEND = "ollama"
    OLLAMA_URL = "http://localhost:11434"
    OLLAMA_MODEL = "qwen3:8b"
    LMSTUDIO_URL = "http://localhost:1234"
    LMSTUDIO_MODEL = "local-model"
    LOCALAI_URL = "http://localhost:8080"
    LOCALAI_MODEL = "gpt-3.5-turbo"


class UnifiedAIClient:
    """Unified client supporting Ollama, OpenAI, and local models."""
    
    def __init__(self, backend: str = "auto", model: str = None):
        """
        Initialize AI client.
        
        Args:
            backend: "ollama", "openai", or "auto" (auto-detect)
            model: Model name (optional)
        """
        self.backend = backend
        self.model = model
        self.client = None
        
        if backend == "auto":
            self._auto_detect()
        else:
            self._init_backend(backend)
    
    def _auto_detect(self):
        """Auto-detect available backend."""
        # ONLY use local AI if enabled
        if USE_LOCAL_AI and LOCAL_AI_BACKEND == "ollama":
            try:
                from .ollama_client import OllamaClient
                test_client = OllamaClient(base_url=OLLAMA_URL, model=OLLAMA_MODEL)
                if test_client.check_connection():
                    self._init_backend("ollama")
                    return
            except Exception as e:
                print(f"Ollama connection failed: {e}")
        
        # Fallback to mock
        self._init_backend("mock")
    
    def _init_backend(self, backend: str):
        """Initialize specific backend."""
        self.backend = backend
        
        if backend == "google":
            from .google_client import GoogleAIClient
            self.client = GoogleAIClient(model=self.model or "gemini-2.5-flash")
        
        elif backend == "groq":
            from .groq_client import GroqClient
            self.client = GroqClient(model=self.model or "llama-3.3-70b-versatile")
        
        elif backend == "ollama":
            from .ollama_client import OllamaClient
            self.client = OllamaClient(
                base_url=OLLAMA_URL,
                model=self.model or OLLAMA_MODEL
            )
        
        elif backend == "lmstudio":
            from .lmstudio_client import LMStudioClient
            self.client = LMStudioClient(
                base_url=LMSTUDIO_URL,
                model=self.model or LMSTUDIO_MODEL
            )
        
        elif backend == "localai":
            from .localai_client import LocalAIClient
            self.client = LocalAIClient(
                base_url=LOCALAI_URL,
                model=self.model or LOCALAI_MODEL
            )
        
        elif backend == "openai":
            from .openai_client import OpenAIClient
            self.client = OpenAIClient(model=self.model or "gpt-3.5-turbo")
        
        elif backend == "mock":
            self.client = MockAIClient()
    
    def generate(self, prompt: str) -> Optional[str]:
        """Generate text using configured backend with auto-fallback."""
        if self.client:
            response = self.client.generate(prompt)
            
            # If response contains error and we have fallback options, try switching
            if response and ("error" in response.lower() or "quota" in response.lower() or "rate limit" in response.lower()):
                # Try fallback backends
                if self.backend == "google" and GROQ_API_KEY and GROQ_API_KEY != "your_groq_api_key_here":
                    import os
                    os.environ["GROQ_API_KEY"] = GROQ_API_KEY
                    self._init_backend("groq")
                    return self.client.generate(prompt)
                elif self.backend == "groq" and GOOGLE_API_KEY and GOOGLE_API_KEY != "your_google_api_key_here":
                    import os
                    os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY
                    self._init_backend("google")
                    return self.client.generate(prompt)
            
            return response
        return "No AI backend available"
    
    def check_connection(self) -> bool:
        """Check if backend is available."""
        if self.client:
            return self.client.check_connection()
        return False
    
    def get_backend_name(self) -> str:
        """Get current backend name."""
        return self.backend


class MockAIClient:
    """Mock AI client for when no backend is available."""
    
    def generate(self, prompt: str) -> str:
        """Return basic security advice."""
        return """AI Backend Not Available

To enable AI features, choose one FREE option:

1. Google AI (RECOMMENDED - FREE):
   - Get free API key: https://aistudio.google.com/app/apikey
   - Generous free tier!
   - Set: GOOGLE_API_KEY=your-key

2. Groq (FREE & FAST):
   - Get free API key: https://console.groq.com/
   - 14,400 requests/day FREE!
   - Set: GROQ_API_KEY=your-key

3. Ollama (Free - Local):
   - Install from: https://ollama.ai/
   - Run: ollama pull llama3
   - Start: ollama serve

For now, review the vulnerability description from the scanner."""
    
    def check_connection(self) -> bool:
        return False
