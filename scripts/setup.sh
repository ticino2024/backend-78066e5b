#!/bin/bash

# Setup script for Social Media Analytics Dashboard Backend

set -e

echo "========================================="
echo "Social Media Analytics Dashboard Setup"
echo "========================================="
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "Creating .env file from .env.example..."
    cp .env.example .env
    echo "✓ .env file created"
    echo "⚠️  Please update .env with your configuration!"
else
    echo "✓ .env file already exists"
fi

echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python version: $python_version"

echo ""

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"

echo ""

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo "✓ Dependencies installed"

echo ""

# Check if PostgreSQL is running
echo "Checking PostgreSQL connection..."
if command -v psql &> /dev/null; then
    if psql -h localhost -U postgres -c "SELECT 1;" &> /dev/null; then
        echo "✓ PostgreSQL is running"
        
        # Create database if it doesn't exist
        echo "Creating database if it doesn't exist..."
        psql -h localhost -U postgres -tc "SELECT 1 FROM pg_database WHERE datname = 'social_analytics'" | grep -q 1 || \
        psql -h localhost -U postgres -c "CREATE DATABASE social_analytics;"
        echo "✓ Database setup complete"
    else
        echo "⚠️  PostgreSQL is not running or not accessible"
        echo "   You can use Docker instead: docker-compose up -d postgres"
    fi
else
    echo "⚠️  PostgreSQL client not found"
    echo "   You can use Docker instead: docker-compose up -d"
fi

echo ""

# Run migrations
echo "Running database migrations..."
if alembic current &> /dev/null; then
    alembic upgrade head
    echo "✓ Database migrations applied"
else
    echo "⚠️  Could not run migrations. Please ensure database is accessible."
fi

echo ""

echo "========================================="
echo "Setup Complete!"
echo "========================================="
echo ""
echo "To start the application:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Update .env with your configuration"
echo "  3. Run: uvicorn app.main:app --reload"
echo ""
echo "Or use Docker:"
echo "  docker-compose up -d"
echo ""
echo "API Documentation: http://localhost:8000/docs"
echo ""
