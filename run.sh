#!/bin/bash

# Healthcare Security System - Run Script
# This script sets up and runs the Streamlit dashboard

echo "🏥 Healthcare Security System"
echo "=============================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip."
    exit 1
fi

echo "✓ pip3 found"
echo ""

# Check if requirements are installed
echo "📦 Checking dependencies..."
if ! python3 -c "import streamlit" &> /dev/null; then
    echo "⚠️  Dependencies not found. Installing..."
    pip3 install -r requirements.txt
    echo "✓ Dependencies installed"
else
    echo "✓ Dependencies already installed"
fi

echo ""
echo "🚀 Starting Healthcare Security Dashboard..."
echo "   Dashboard will open automatically in your browser"
echo "   Press Ctrl+C to stop the server"
echo ""

# Run Streamlit (using python3 -m to avoid PATH issues)
python3 -m streamlit run app.py

