#!/bin/bash
# Setup script for AI Security Copilot advanced features

echo "🛡️ AI Security Copilot - Advanced Features Setup"
echo "=================================================="
echo ""

# Check Python
echo "✓ Checking Python..."
if command -v python3 &> /dev/null; then
    echo "  Python $(python3 --version) found"
else
    echo "  ❌ Python not found. Please install Python 3.8+"
    exit 1
fi

# Install Python dependencies
echo ""
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

# Check Go
echo ""
echo "🔷 Checking Go (for GoSec)..."
if command -v go &> /dev/null; then
    echo "  Go $(go version) found"
    echo "  Installing GoSec..."
    go install github.com/securego/gosec/v2/cmd/gosec@latest
    echo "  ✓ GoSec installed"
else
    echo "  ⚠️  Go not found. GoSec will not be available."
    echo "     Install Go from: https://golang.org/dl/"
fi

# Check Ruby
echo ""
echo "💎 Checking Ruby (for Brakeman)..."
if command -v ruby &> /dev/null; then
    echo "  Ruby $(ruby --version) found"
    echo "  Installing Brakeman..."
    gem install brakeman
    echo "  ✓ Brakeman installed"
else
    echo "  ⚠️  Ruby not found. Brakeman will not be available."
    echo "     Install Ruby from: https://www.ruby-lang.org/"
fi

# Check Gitleaks
echo ""
echo "🔐 Checking Gitleaks (for Secrets Scanning)..."
if command -v gitleaks &> /dev/null; then
    echo "  ✓ Gitleaks $(gitleaks version) found"
else
    echo "  ⚠️  Gitleaks not found. Installing..."
    
    # Detect OS
    if [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        if command -v brew &> /dev/null; then
            brew install gitleaks
            echo "  ✓ Gitleaks installed via Homebrew"
        else
            echo "  ❌ Homebrew not found. Install from: https://github.com/gitleaks/gitleaks/releases"
        fi
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # Linux
        wget https://github.com/gitleaks/gitleaks/releases/download/v8.18.0/gitleaks_8.18.0_linux_x64.tar.gz
        tar -xzf gitleaks_8.18.0_linux_x64.tar.gz
        sudo mv gitleaks /usr/local/bin/
        rm gitleaks_8.18.0_linux_x64.tar.gz
        echo "  ✓ Gitleaks installed"
    else
        echo "  ⚠️  Please install manually from: https://github.com/gitleaks/gitleaks/releases"
    fi
fi

# Check Trivy
echo ""
echo "📦 Checking Trivy..."
if command -v trivy &> /dev/null; then
    echo "  ✓ Trivy $(trivy --version) found"
else
    echo "  ⚠️  Trivy not found."
    echo "     Install from: https://aquasecurity.github.io/trivy/latest/getting-started/installation/"
fi

# AI Backend Setup
echo ""
echo "🤖 AI Backend Setup"
echo "==================="
echo ""
echo "Choose an AI backend:"
echo "1. Groq (Recommended - Free, 14,400 requests/day)"
echo "2. OpenAI (Paid)"
echo "3. Ollama (Free - Local)"
echo ""
read -p "Enter choice (1-3): " ai_choice

case $ai_choice in
    1)
        echo ""
        echo "📝 Groq Setup:"
        echo "1. Get API key from: https://console.groq.com/"
        echo "2. Set environment variable:"
        echo "   export GROQ_API_KEY='your_key_here'"
        echo ""
        read -p "Enter your Groq API key (or press Enter to skip): " groq_key
        if [ ! -z "$groq_key" ]; then
            echo "export GROQ_API_KEY='$groq_key'" >> ~/.bashrc
            echo "✓ Groq API key saved to ~/.bashrc"
        fi
        ;;
    2)
        echo ""
        echo "📝 OpenAI Setup:"
        echo "1. Get API key from: https://platform.openai.com/api-keys"
        echo "2. Set environment variable:"
        echo "   export OPENAI_API_KEY='your_key_here'"
        echo ""
        read -p "Enter your OpenAI API key (or press Enter to skip): " openai_key
        if [ ! -z "$openai_key" ]; then
            echo "export OPENAI_API_KEY='$openai_key'" >> ~/.bashrc
            echo "✓ OpenAI API key saved to ~/.bashrc"
        fi
        ;;
    3)
        echo ""
        echo "📝 Ollama Setup:"
        echo "1. Install Ollama from: https://ollama.ai/"
        echo "2. Run: ollama pull llama3"
        echo "3. Start server: ollama serve"
        ;;
esac

echo ""
echo "✅ Setup Complete!"
echo ""
echo "📚 Next Steps:"
echo "1. Review ADVANCED_FEATURES.md for detailed documentation"
echo "2. Run: streamlit run dashboard/app.py"
echo "3. Start scanning your projects!"
echo ""
echo "🔗 Quick Links:"
echo "- Documentation: ADVANCED_FEATURES.md"
echo "- AI Setup: AI_SETUP.md"
echo "- GitHub Actions: .github/workflows/security-scan.yml"
