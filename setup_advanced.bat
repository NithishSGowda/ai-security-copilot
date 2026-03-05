@echo off
REM Setup script for AI Security Copilot advanced features (Windows)

echo ========================================
echo AI Security Copilot - Advanced Features Setup
echo ========================================
echo.

REM Check Python
echo Checking Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found. Please install Python 3.8+
    exit /b 1
)
echo [OK] Python found
echo.

REM Install Python dependencies
echo Installing Python dependencies...
pip install -r requirements.txt
echo.

REM Check Go
echo Checking Go (for GoSec)...
go version >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Go found
    echo Installing GoSec...
    go install github.com/securego/gosec/v2/cmd/gosec@latest
    echo [OK] GoSec installed
) else (
    echo [WARNING] Go not found. GoSec will not be available.
    echo Install Go from: https://golang.org/dl/
)
echo.

REM Check Ruby
echo Checking Ruby (for Brakeman)...
ruby --version >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Ruby found
    echo Installing Brakeman...
    gem install brakeman
    echo [OK] Brakeman installed
) else (
    echo [WARNING] Ruby not found. Brakeman will not be available.
    echo Install Ruby from: https://www.ruby-lang.org/
)
echo.

REM Check Gitleaks
echo Checking Gitleaks (for Secrets Scanning)...
gitleaks version >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Gitleaks found
) else (
    echo [WARNING] Gitleaks not found.
    echo Download from: https://github.com/gitleaks/gitleaks/releases
    echo Extract gitleaks.exe to a folder in your PATH
)
echo.

REM Check Trivy
echo Checking Trivy...
trivy --version >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Trivy found
) else (
    echo [WARNING] Trivy not found.
    echo Install from: https://aquasecurity.github.io/trivy/latest/getting-started/installation/
)
echo.

REM AI Backend Setup
echo ========================================
echo AI Backend Setup
echo ========================================
echo.
echo Choose an AI backend:
echo 1. Groq (Recommended - Free, 14,400 requests/day)
echo 2. OpenAI (Paid)
echo 3. Ollama (Free - Local)
echo.
set /p ai_choice="Enter choice (1-3): "

if "%ai_choice%"=="1" (
    echo.
    echo Groq Setup:
    echo 1. Get API key from: https://console.groq.com/
    echo 2. Set environment variable:
    echo    setx GROQ_API_KEY "your_key_here"
    echo.
    set /p groq_key="Enter your Groq API key (or press Enter to skip): "
    if not "%groq_key%"=="" (
        setx GROQ_API_KEY "%groq_key%"
        echo [OK] Groq API key saved
    )
)

if "%ai_choice%"=="2" (
    echo.
    echo OpenAI Setup:
    echo 1. Get API key from: https://platform.openai.com/api-keys
    echo 2. Set environment variable:
    echo    setx OPENAI_API_KEY "your_key_here"
    echo.
    set /p openai_key="Enter your OpenAI API key (or press Enter to skip): "
    if not "%openai_key%"=="" (
        setx OPENAI_API_KEY "%openai_key%"
        echo [OK] OpenAI API key saved
    )
)

if "%ai_choice%"=="3" (
    echo.
    echo Ollama Setup:
    echo 1. Install Ollama from: https://ollama.ai/
    echo 2. Run: ollama pull llama3
    echo 3. Start server: ollama serve
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next Steps:
echo 1. Review ADVANCED_FEATURES.md for detailed documentation
echo 2. Run: streamlit run dashboard\app.py
echo 3. Start scanning your projects!
echo.
echo Quick Links:
echo - Documentation: ADVANCED_FEATURES.md
echo - AI Setup: AI_SETUP.md
echo - GitHub Actions: .github\workflows\security-scan.yml
echo.
pause
