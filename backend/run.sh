#!/bin/bash
echo "🚀 Iniciando FastAPI Server..."
echo "📌 Puerto: 8000"
echo "📌 Documentación: http://localhost:8000/docs"
echo ""
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
