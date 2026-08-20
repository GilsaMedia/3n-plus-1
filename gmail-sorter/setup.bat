@echo off
REM Gmail Email Sorter - Windows Setup Script

echo ╔════════════════════════════════════════════════════════════╗
echo ║         Gmail Email Sorter - Setup Script                 ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Check Python installation
echo [1/5] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% == 0 (
    python --version
    echo ✓ Python found
) else (
    echo ✗ Python not found. Please install Python 3.7 or higher.
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Check pip
echo.
echo [2/5] Checking pip installation...
pip --version >nul 2>&1
if %errorlevel% == 0 (
    echo ✓ pip found
) else (
    echo ✗ pip not found. Installing pip...
    python -m ensurepip --upgrade
)

REM Install dependencies
echo.
echo [3/5] Installing Python dependencies...
pip install -r requirements.txt
if %errorlevel% == 0 (
    echo ✓ Dependencies installed successfully
) else (
    echo ✗ Failed to install dependencies
    pause
    exit /b 1
)

REM Check for credentials
echo.
echo [4/5] Checking for Gmail API credentials...
if exist credentials.json (
    echo ✓ credentials.json found
) else (
    echo ⚠ credentials.json not found
    echo.
    echo You need to set up Gmail API credentials:
    echo 1. Go to https://console.cloud.google.com/
    echo 2. Create a new project
    echo 3. Enable Gmail API
    echo 4. Create OAuth 2.0 credentials (Desktop app^)
    echo 5. Download and save as 'credentials.json' in this folder
    echo.
    echo See QUICKSTART.md for detailed instructions.
)

REM Create .env file
echo.
echo [5/5] Setting up environment configuration...
if exist .env (
    echo ✓ .env file already exists
) else (
    copy .env.example .env >nul
    echo ✓ Created .env file from template
    echo   (Optional: Add your OpenAI API key to .env for AI categorization^)
)

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║                  Setup Complete!                           ║
echo ╚════════════════════════════════════════════════════════════╝
echo.
echo Next steps:
echo 1. Make sure credentials.json is in this folder
echo 2. Run: python email_sorter.py --dry-run
echo 3. Authenticate with your Gmail account
echo 4. Review the results
echo 5. Run: python email_sorter.py (to apply labels^)
echo.
echo For detailed instructions, see QUICKSTART.md
echo.
pause
