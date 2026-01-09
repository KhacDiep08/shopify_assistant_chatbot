#!/bin/bash
# Start Shopify QA Backend
# Run: bash start.sh

echo ""
echo "========================================="
echo "  Shopify QA Backend"
echo "========================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 not found"
    exit 1
fi

# Check FastAPI
python3 -c "import fastapi" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi

# Start server
echo "Starting server..."
echo ""
python3 main.py
