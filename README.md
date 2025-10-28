# Social Media Analytics Dashboard Backend

A comprehensive FastAPI backend application for social media analytics with real-time data visualization, user engagement metrics, and content performance tracking.

## Features

- **Authentication & Authorization**: JWT-based authentication with secure password hashing
- **Social Account Management**: Link and manage multiple social media accounts
- **Post Management**: Track and manage social media posts across platforms
- **Engagement Metrics**: Real-time tracking of likes, comments, shares, views, and more
- **Analytics Dashboard**: Comprehensive analytics including:
  - Overview metrics
  - Engagement trends over time
  - Platform performance comparison
  - Content type performance analysis
  - Top performing posts
- **RESTful API**: Well-structured API following REST principles
- **Database**: PostgreSQL with SQLAlchemy ORM and Alembic migrations
- **Caching**: Redis integration for improved performance
- **Testing**: Comprehensive test suite with pytest
- **Documentation**: Auto-generated OpenAPI/Swagger documentation
- **Docker**: Full containerization support

## Tech Stack

- **Framework**: FastAPI 0.104+
- **Database**: PostgreSQL with asyncpg
- **ORM**: SQLAlchemy 2.0 (async)
- **Migrations**: Alembic
- **Cache**: Redis
- **Authentication**: JWT (python-jose)
- **Password Hashing**: bcrypt (passlib)
- **Validation**: Pydantic v2
- **Testing**: pytest with pytest-asyncio
- **Server**: Uvicorn

## Project Structure

```
.
├── app/
│   ├── api/
│   │   ├── routes/
│   │   │   └── v1/
│   │   │       ├── auth.py           # Authentication endpoints
│   │   │       ├── users.py          # User management endpoints
│   │   │       ├── social_accounts.py # Social account endpoints
│   │   │       ├── posts.py          # Post management endpoints
│   │   │       ├── analytics.py      # Analytics endpoints
│   │   │       └── health.py         # Health check endpoints
│   │   └── deps.py                   # Shared dependencies
│   ├── core/
│   │   ├── config.py                 # Configuration management
│   │   └── security.py               # Security utilities
│   ├── db/
│   │   ├── models/
│   │   │   ├── user.py              # User model
│   │   │   ├── social_account.py    # Social account model
│   │   │   ├── post.py              # Post model
│   │   │   └── engagement_metric.py # Engagement metric model
│   │   ├── base.py                   # Database base class
│   │   └── session.py                # Database session management
│   ├── schemas/
│   │   ├── user.py                   # User schemas
│   │   ├── social_account.py        # Social account schemas
│   │   ├── post.py                  # Post schemas
│   │   ├── engagement_metric.py     # Engagement metric schemas
│   │   ├── analytics.py             # Analytics schemas
│   │   └── common.py                # Common schemas
│   ├── utils/
│   │   └── logging.py               # Logging utilities
│   └── main.py                       # Application entry point
├── alembic/                          # Database migrations
├── tests/                            # Test suite
├── .env.example                      # Environment variables example
├── requirements.txt                  # Python dependencies
├── docker-compose.yml               # Docker Compose configuration
├── Dockerfile                        # Docker image definition
└── README.md                         # This file
```

## Installation

### Prerequisites

- Python 3.9 or higher
- PostgreSQL 12 or higher
- Redis 6 or higher (optional, for caching)

### Local Development

1. **Clone the repository**:
```bash
git clone <repository-url>
cd workspace
```

2. **Create a virtual environment**:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Create the database**:
```bash
createdb social_analytics
```

6. **Run migrations**:
```bash
alembic upgrade head
```

7. **Start the application**:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### Docker Development

1. **Start all services**:
```bash
docker-compose up -d
```

2. **Run migrations**:
```bash
docker-compose exec api alembic upgrade head
```

3. **View logs**:
```bash
docker-compose logs -f api
```

4. **Stop services**:
```bash
docker-compose down
```

## API Documentation

Once the application is running, you can access:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login and get tokens
- `POST /api/v1/auth/refresh` - Refresh access token

### Users
- `GET /api/v1/users/me` - Get current user information
- `PUT /api/v1/users/me` - Update current user

### Social Accounts
- `POST /api/v1/social-accounts` - Link a new social account
- `GET /api/v1/social-accounts` - List all social accounts
- `GET /api/v1/social-accounts/{id}` - Get a specific social account
- `PUT /api/v1/social-accounts/{id}` - Update a social account
- `DELETE /api/v1/social-accounts/{id}` - Delete a social account

### Posts
- `POST /api/v1/posts` - Create a new post
- `GET /api/v1/posts` - List all posts (with pagination)
- `GET /api/v1/posts/{id}` - Get a specific post
- `PUT /api/v1/posts/{id}` - Update a post
- `DELETE /api/v1/posts/{id}` - Delete a post
- `POST /api/v1/posts/{id}/metrics` - Add engagement metrics
- `GET /api/v1/posts/{id}/metrics` - Get engagement metrics

### Analytics
- `GET /api/v1/analytics/overview` - Get analytics overview
- `GET /api/v1/analytics/engagement` - Get engagement analytics with trends
- `GET /api/v1/analytics/performance` - Get content performance analytics

### Health
- `GET /api/v1/health` - API health check
- `GET /api/v1/health/db` - Database health check

## Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_auth.py

# Run with verbose output
pytest -v
```

## Database Migrations

```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback one migration
alembic downgrade -1

# Show current revision
alembic current

# Show migration history
alembic history
```

## Configuration

The application can be configured using environment variables. See `.env.example` for all available options:

- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: Secret key for JWT tokens (change in production!)
- `REDIS_URL`: Redis connection string
- `ALLOWED_ORIGINS`: CORS allowed origins
- `DEBUG`: Enable debug mode
- `ENVIRONMENT`: Application environment (development, production)

## Production Deployment

### Security Checklist

1. Change `SECRET_KEY` to a strong random value
2. Set `DEBUG=false`
3. Use strong database credentials
4. Configure proper CORS origins
5. Use HTTPS/TLS in production
6. Enable rate limiting
7. Set up monitoring and logging
8. Regular security updates

### Docker Production Build

```bash
# Build production image
docker build -t social-analytics-api:latest .

# Run with production settings
docker run -d \
  -p 8000:8000 \
  -e DATABASE_URL="postgresql://..." \
  -e SECRET_KEY="..." \
  -e DEBUG=false \
  social-analytics-api:latest
```

## Development

### Code Style

The project follows PEP 8 style guidelines. Use the following tools:

```bash
# Format code
black app/ tests/

# Lint code
flake8 app/ tests/

# Type checking
mypy app/
```

### Making Changes

1. Create a feature branch
2. Make your changes
3. Add tests for new functionality
4. Run the test suite
5. Update documentation
6. Submit a pull request

## License

[Your License Here]

## Support

For issues, questions, or contributions, please [create an issue](link-to-issues) or contact the development team.
