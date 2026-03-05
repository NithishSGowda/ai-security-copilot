#!/bin/bash

echo "========================================"
echo "  AI Security Copilot - Local AI Setup"
echo "========================================"
echo ""

# Check if Ollama is installed
if ! command -v ollama &> /dev/null; then
    echo "[ERROR] Ollama not found!"
    echo ""
    echo "Installing Ollama..."
    curl -fsSL https://ollama.ai/install.sh | sh
    
    if [ $? -ne 0 ]; then
        echo ""
        echo "[ERROR] Failed to install Ollama"
        echo "Please install manually from: https://ollama.ai/download"
        exit 1
    fi
fi

echo "[OK] Ollama is installed!"
echo ""

echo "Available models:"
echo "1. deepseek-r1:7b (Best for code - 7GB)"
echo "2. llama3.2:3b (Fastest - 2GB)"
echo "3. mistral:7b (Balanced - 4GB)"
echo "4. codellama:7b (Code-specific - 4GB)"
echo ""

read -p "Select model (1-4): " choice

case $choice in
    1) MODEL="deepseek-r1:7b" ;;
    2) MODEL="llama3.2:3b" ;;
    3) MODEL="mistral:7b" ;;
    4) MODEL="codellama:7b" ;;
    *) 
        echo "Invalid choice. Using deepseek-r1:7b"
        MODEL="deepseek-r1:7b"
        ;;
esac

echo ""
echo "Downloading $MODEL..."
echo "This may take a few minutes..."
ollama pull $MODEL

if [ $? -eq 0 ]; then
    echo ""
    echo "[SUCCESS] Model downloaded!"
    echo ""
    echo "Testing connection..."
    ollama run $MODEL "Hello"
    
    echo ""
    echo "========================================"
    echo "  Setup Complete!"
    echo "========================================"
    echo ""
    echo "Next steps:"
    echo "1. Edit config/api_keys.py"
    echo "2. Set USE_LOCAL_AI = True"
    echo "3. Set OLLAMA_MODEL = \"$MODEL\""
    echo "4. Run: streamlit run dashboard/app.py"
    echo ""
    echo "No API keys needed! Everything runs locally."
    echo ""
else
    echo ""
    echo "[ERROR] Failed to download model"
    echo "Please check your internet connection and try again"
    echo ""
    exit 1
fi
