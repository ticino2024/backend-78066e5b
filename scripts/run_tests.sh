#!/bin/bash

# Test runner script

set -e

echo "========================================="
echo "Running Tests"
echo "========================================="
echo ""

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Run tests with coverage
echo "Running tests with coverage..."
pytest -v --cov=app --cov-report=term-missing --cov-report=html

echo ""
echo "========================================="
echo "Tests Complete!"
echo "========================================="
echo ""
echo "Coverage report generated in htmlcov/index.html"
echo ""
