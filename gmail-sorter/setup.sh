#!/bin/bash

# Gmail Email Sorter - Setup Script
# This script helps you set up the Gmail Email Sorter

echo "╔════════════════════════════════════════════════════════════╗"
echo "║         Gmail Email Sorter - Setup Script                 ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Check Python version
echo "[1/5] Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_CMD=python3
    PYTHON_VERSION=$(python3 --version)
    echo "✓ Found: $PYTHON_VERSION"
elif command -v python &> /dev/null; then
    PYTHON_CMD=python
    PYTHON_VERSION=$(python --version)
    echo "✓ Found: $PYTHON_VERSION"
else
    echo "✗ Python not found. Please install Python 3.7 or higher."
    exit 1
fi

# Check pip
echo ""
echo "[2/5] Checking pip installation..."
if command -v pip3 &> /dev/null; then
    PIP_CMD=pip3
    echo "✓ pip3 found"
elif command -v pip &> /dev/null; then
    PIP_CMD=pip
    echo "✓ pip found"
else
    echo "✗ pip not found. Installing pip..."
    $PYTHON_CMD -m ensurepip --upgrade
    PIP_CMD=pip
fi

# Install dependencies
echo ""
echo "[3/5] Installing Python dependencies..."
$PIP_CMD install -r requirements.txt
if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully"
else
    echo "✗ Failed to install dependencies"
    exit 1
fi

# Check for credentials
echo ""
echo "[4/5] Checking for Gmail API credentials..."
if [ -f "credentials.json" ]; then
    echo "✓ credentials.json found"
else
    echo "⚠ credentials.json not found"
    echo ""
    echo "You need to set up Gmail API credentials:"
    echo "1. Go to https://console.cloud.google.com/"
    echo "2. Create a new project"
    echo "3. Enable Gmail API"
    echo "4. Create OAuth 2.0 credentials (Desktop app)"
    echo "5. Download and save as 'credentials.json' in this folder"
    echo ""
    echo "See QUICKSTART.md for detailed instructions."
fi

# Create .env file
echo ""
echo "[5/5] Setting up environment configuration..."
if [ -f ".env" ]; then
    echo "✓ .env file already exists"
else
    cp .env.example .env
    echo "✓ Created .env file from template"
    echo "  (Optional: Add your OpenAI API key to .env for AI categorization)"
fi

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║                  Setup Complete!                           ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "Next steps:"
echo "1. Make sure credentials.json is in this folder"
echo "2. Run: $PYTHON_CMD email_sorter.py --dry-run"
echo "3. Authenticate with your Gmail account"
echo "4. Review the results"
echo "5. Run: $PYTHON_CMD email_sorter.py (to apply labels)"
echo ""
echo "For detailed instructions, see QUICKSTART.md"
echo ""
