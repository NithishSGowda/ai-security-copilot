@echo off
echo ========================================
echo AI Security Copilot - Quick Setup
echo ========================================
echo.

echo [1/4] Installing Python dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo [2/4] Checking Ollama installation...
where ollama >nul 2>&1
if %errorlevel% neq 0 (
    echo WARNING: Ollama not found
    echo Please install from: https://ollama.ai/
) else (
    echo Ollama found!
)
echo.

echo [3/4] Checking Trivy installation...
where trivy >nul 2>&1
if %errorlevel% neq 0 (
    echo WARNING: Trivy not found
    echo Please install from: https://aquasecurity.github.io/trivy/
) else (
    echo Trivy found!
)
echo.

echo [4/4] Creating reports directory...
if not exist reports mkdir reports
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Start Ollama: ollama serve
echo 2. Pull a model: ollama pull llama3
echo 3. Run CLI: python main.py --path ./sample_vulnerable.py
echo 4. Run Dashboard: streamlit run dashboard/app.py
echo.
pause
