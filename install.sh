#!/bin/bash
# Exit on error
set -e

echo "Updating system packages..."
# apt-get update && apt-get install -y python3-pip

echo "Installing dependencies from PyPI..."
pip install pandas pandas-ta flask requests telethon pyinstaller pytest pytest-asyncio numpy

echo "Building the executable with PyInstaller..."
# Using --onefile to create a single executable
# We need to include the templates directory
pyinstaller --onefile --add-data "src/templates:src/templates" main.py --name binance_bot

echo "Setup complete."
echo "You can now run the bot using './dist/binance_bot' or 'python3 main.py'."
echo "The web interface will be available at http://localhost:5000"
