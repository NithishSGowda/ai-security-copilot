@echo off
echo ========================================
echo   AI Security Copilot - Local AI Setup
echo ========================================
echo.

echo Checking if Ollama is installed...
where ollama >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Ollama not found!
    echo.
    echo Please install Ollama first:
    echo 1. Download from: https://ollama.ai/download
    echo 2. Run the installer
    echo 3. Run this script again
    echo.
    pause
    exit /b 1
)

echo [OK] Ollama is installed!
echo.

echo Available models:
echo 1. deepseek-r1:7b (Best for code - 7GB)
echo 2. llama3.2:3b (Fastest - 2GB)
echo 3. mistral:7b (Balanced - 4GB)
echo 4. codellama:7b (Code-specific - 4GB)
echo.

set /p choice="Select model (1-4): "

if "%choice%"=="1" (
    set MODEL=deepseek-r1:7b
) else if "%choice%"=="2" (
    set MODEL=llama3.2:3b
) else if "%choice%"=="3" (
    set MODEL=mistral:7b
) else if "%choice%"=="4" (
    set MODEL=codellama:7b
) else (
    echo Invalid choice. Using deepseek-r1:7b
    set MODEL=deepseek-r1:7b
)

echo.
echo Downloading %MODEL%...
echo This may take a few minutes...
ollama pull %MODEL%

if %errorlevel% equ 0 (
    echo.
    echo [SUCCESS] Model downloaded!
    echo.
    echo Testing connection...
    ollama run %MODEL% "Hello"
    
    echo.
    echo ========================================
    echo   Setup Complete!
    echo ========================================
    echo.
    echo Next steps:
    echo 1. Edit config/api_keys.py
    echo 2. Set USE_LOCAL_AI = True
    echo 3. Set OLLAMA_MODEL = "%MODEL%"
    echo 4. Run: streamlit run dashboard/app.py
    echo.
    echo No API keys needed! Everything runs locally.
    echo.
) else (
    echo.
    echo [ERROR] Failed to download model
    echo Please check your internet connection and try again
    echo.
)

pause
