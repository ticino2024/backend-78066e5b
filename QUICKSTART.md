# Quick Start Guide

Get the Social Media Analytics Dashboard Backend up and running in minutes!

## Option 1: Docker (Recommended)

The fastest way to get started is using Docker:

```bash
# Start all services (PostgreSQL, Redis, API)
docker-compose up -d

# Run database migrations
docker-compose exec api alembic upgrade head

# View logs
docker-compose logs -f api
```

Access the API at: http://localhost:8000

Access the documentation at: http://localhost:8000/docs

## Option 2: Local Development

### Prerequisites

- Python 3.9+
- PostgreSQL 12+
- Redis 6+ (optional)

### Setup Steps

1. **Run the setup script**:
```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

2. **Configure environment**:
Edit `.env` file with your settings (the script creates this from `.env.example`)

3. **Start the application**:
```bash
# Activate virtual environment
source venv/bin/activate

# Run the API
uvicorn app.main:app --reload
```

## Testing the API

### 1. Register a User

```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "name": "John Doe",
    "password": "SecurePass123!"
  }'
```

### 2. Login

```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "SecurePass123!"
  }'
```

Save the `access_token` from the response.

### 3. Get User Info

```bash
curl -X GET http://localhost:8000/api/v1/users/me \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 4. Link a Social Account

```bash
curl -X POST http://localhost:8000/api/v1/social-accounts \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "platform": "twitter",
    "account_name": "@johndoe",
    "account_url": "https://twitter.com/johndoe"
  }'
```

### 5. Create a Post

```bash
curl -X POST http://localhost:8000/api/v1/posts \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "social_account_id": "SOCIAL_ACCOUNT_ID",
    "content": "My first post!",
    "post_type": "text",
    "published_at": "2024-01-01T12:00:00Z"
  }'
```

### 6. Add Engagement Metrics

```bash
curl -X POST http://localhost:8000/api/v1/posts/POST_ID/metrics \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "likes": 100,
    "comments": 20,
    "shares": 15,
    "views": 1000,
    "reach": 5000,
    "impressions": 8000
  }'
```

### 7. Get Analytics

```bash
# Overview
curl -X GET http://localhost:8000/api/v1/analytics/overview \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Engagement Analytics
curl -X GET http://localhost:8000/api/v1/analytics/engagement \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Performance Analytics
curl -X GET http://localhost:8000/api/v1/analytics/performance \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Interactive API Documentation

Open your browser and navigate to:

- **Swagger UI**: http://localhost:8000/docs
  - Interactive API documentation
  - Test endpoints directly from the browser
  - Automatic request/response examples

- **ReDoc**: http://localhost:8000/redoc
  - Beautiful, responsive API documentation
  - Alternative view of the same OpenAPI spec

## Common Commands

### Using Makefile

```bash
# Install dependencies
make install

# Run application
make run

# Run tests
make test

# Start Docker containers
make docker-up

# Stop Docker containers
make docker-down

# Run migrations
make migrate

# Create new migration
make migrate-create message="Description"
```

### Database Migrations

```bash
# Create a new migration
alembic revision --autogenerate -m "Add new field"

# Apply migrations
alembic upgrade head

# Rollback one migration
alembic downgrade -1

# Show current version
alembic current

# Show history
alembic history
```

### Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_auth.py

# Run specific test
pytest tests/test_auth.py::test_register_user
```

## Troubleshooting

### Database Connection Issues

If you see database connection errors:

1. **Check PostgreSQL is running**:
```bash
# Using Docker
docker-compose ps postgres

# Local PostgreSQL
pg_isready -h localhost -p 5432
```

2. **Verify credentials in .env**:
```bash
cat .env | grep DATABASE_URL
```

3. **Create database manually**:
```bash
createdb social_analytics
```

### Migration Issues

If migrations fail:

1. **Check database connection**
2. **Drop and recreate database** (development only):
```bash
dropdb social_analytics
createdb social_analytics
alembic upgrade head
```

### Port Already in Use

If port 8000 is already in use:

1. **Change port in docker-compose.yml** or when running uvicorn:
```bash
uvicorn app.main:app --reload --port 8080
```

### Permission Issues

If you get permission denied errors:

```bash
# Make scripts executable
chmod +x scripts/*.sh

# Fix file ownership (Docker)
sudo chown -R $USER:$USER .
```

## Next Steps

1. Explore the API documentation at http://localhost:8000/docs
2. Read the full README.md for detailed information
3. Check out the test suite in `tests/` for usage examples
4. Customize the application for your specific needs

## Getting Help

- Check the README.md for detailed documentation
- Review the API documentation at /docs
- Look at test files for usage examples
- Check logs: `docker-compose logs -f api` (Docker) or console output (local)

## Security Note

⚠️ **Important**: Before deploying to production:

1. Change the `SECRET_KEY` in .env to a strong random value
2. Set `DEBUG=false`
3. Use strong database credentials
4. Configure proper CORS origins
5. Enable HTTPS/TLS
6. Review all security settings in the README

Happy coding! 🚀
