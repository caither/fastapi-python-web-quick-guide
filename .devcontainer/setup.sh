#!/bin/bash
set -e

echo "Building dev container for FastAPI1..."

# 確保 pip 為最新版本
pip install --upgrade pip setuptools wheel

# 安裝依賴
pip install -r requirements.txt

echo "Dev container setup completed successfully!"
echo ""
echo "Available commands:"
echo "  fastapi --help        - FastAPI CLI"
echo "  uvicorn --help        - Uvicorn ASGI server"
echo "  pytest --help         - Pytest testing framework"
echo ""
echo "To start the development server:"
echo "  fastapi run main.py"
