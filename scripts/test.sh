#!/bin/bash
set -e

echo "🧪 Running all tests..."

# Backend tests
echo ""
echo "📦 Backend tests:"
cd api
source venv/bin/activate
PYTHONPATH=$PWD/.. pytest -v --cov=api --cov-report=term-missing
cd ..

# Frontend tests
echo ""
echo "⚛️  Frontend tests:"
cd web
npm run test:ci
cd ..

echo ""
echo "✅ All tests passed!"
