"""Unified AI client supporting multiple backends."""
from typing import Optional
import os
import sys

# Add parent directory to path for config import
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from config import (
        USE_LOCAL_AI, LOCAL_AI_BACKEND, OLLAMA_URL, OLLAMA_MODEL,
        LMSTUDIO_URL, LMSTUDIO_MODEL, LOCALAI_URL, LOCALAI_MODEL
    )
    print(f"Config loaded: USE_LOCAL_AI={USE_LOCAL_AI}, BACKEND={LOCAL_AI_BACKEND}")
except Exception as e:
    print(f"Config import failed: {e}")
    USE_LOCAL_AI = True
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
        # Only try Ollama
        if USE_LOCAL_AI and LOCAL_AI_BACKEND == "ollama":
            try:
                from .ollama_client import OllamaClient
                test_client = OllamaClient(base_url=OLLAMA_URL, model=OLLAMA_MODEL)
                if test_client.check_connection():
                    print(f"[Auto-detect] Using Ollama")
                    self._init_backend("ollama")
                    return
            except Exception as e:
                print(f"Ollama connection failed: {e}")
        
        # Fallback to mock
        print(f"[Auto-detect] No AI backend available")
        self._init_backend("mock")
    
    def _init_backend(self, backend: str):
        """Initialize specific backend."""
        self.backend = backend
        
        if backend == "ollama":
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
        
        elif backend == "mock":
            self.client = MockAIClient()
    
    def generate(self, prompt: str) -> Optional[str]:
        """Generate text using configured backend."""
        if self.client:
            return self.client.generate(prompt)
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

Ollama is not running or not configured.

Setup:
1. Install Ollama: https://ollama.ai/
2. Run: ollama pull qwen3:8b
3. Start Ollama app (it runs in background)
4. Restart this application

For now, review the vulnerability description from the scanner."""
    
    def check_connection(self) -> bool:
        return False
