"""Test Ollama connection"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ai_engine.ollama_client import OllamaClient

print("Testing Ollama connection...")
client = OllamaClient(base_url="http://localhost:11434", model="qwen3:8b")

if client.check_connection():
    print("OK Ollama is running!")
    print("Testing generation...")
    response = client.generate("Say hello in one word")
    print(f"Response: {response}")
else:
    print("ERROR Ollama is not accessible")
