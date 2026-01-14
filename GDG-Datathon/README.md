# Agri-Nexa Agricultural Intelligence Platform

AI-driven agricultural intelligence platform that bridges satellite science and smallholder farmers in Kenya. The system combines climate risk monitoring with market intelligence, delivering actionable insights via SMS/USSD.

## Features

- **Climate Shield**: Parametric insurance with automated drought detection and payouts
- **Market Prophet**: Price forecasting and optimal selling recommendations
- **Multi-language Support**: SMS/USSD delivery in Swahili, English, Kikuyu, and Kalenjin
- **Geospatial Analytics**: Satellite data processing for environmental monitoring
- **Real-time Alerts**: Immediate notifications for climate risks and market opportunities

## Technology Stack

- **Backend**: FastAPI, Python 3.11+
- **Database**: PostgreSQL with PostGIS extension
- **Cache/Queue**: Redis
- **ML Framework**: LightGBM, SHAP, scikit-learn
- **Geospatial**: GeoPandas, Rasterio, Shapely
- **Deployment**: Docker, Docker Compose

## Quick Start

### Prerequisites

- Docker and Docker Compose
- Python 3.9+ (for local development)

### Using Docker (Recommended)

1. Clone the repository:
```bash
git clone <repository-url>
cd agri-nexa
```

2. Copy environment configuration:
```bash
make setup-env
# or manually: cp .env.example .env
```

3. Start the services:
```bash
make docker-up
# or manually: docker-compose up -d
```

4. Verify the setup:
```bash
make verify-setup
```

5. The API will be available at `http://localhost:8000`

### Local Development

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
make install
# or manually: pip install -r requirements.txt
```

3. Set up environment variables:
```bash
make setup-env
# Edit .env with your configuration
```

4. Start PostgreSQL and Redis (using Docker):
```bash
docker-compose up postgres redis -d
```

5. Verify the setup:
```bash
make verify-setup
```

6. Run the development server:
```bash
make run-dev
# or manually: uvicorn app.main:app --reload
```

## Available Make Commands

```bash
make help              # Show all available commands
make install           # Install dependencies
make verify-setup      # Verify project setup
make run-dev          # Run development server
make test             # Run tests
make lint             # Run linting
make format           # Format code
make docker-up        # Start Docker services
make docker-down      # Stop Docker services
make db-shell         # Open database shell
make redis-shell      # Open Redis shell
```

## API Documentation

Once the application is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- Health Check: `http://localhost:8000/health`

## Project Structure

```
agri-nexa/
├── app/
│   ├── api/v1/          # API endpoints
│   │   └── api.py       # Main API router
│   ├── core/            # Core configuration
│   │   ├── config.py    # Application settings
│   │   ├── database.py  # Database configuration
│   │   └── redis.py     # Redis configuration
│   ├── models/          # Database models (SQLAlchemy)
│   ├── services/        # Business logic services
│   └── main.py          # FastAPI application entry point
├── tests/               # Test suite
├── .kiro/specs/         # Feature specifications
├── docker-compose.yml   # Docker services configuration
├── Dockerfile          # Application container
├── requirements.txt    # Python dependencies
├── Makefile            # Development commands
└── test_setup.py       # Setup verification script
```

## Development Workflow

### 1. Setup Verification

After initial setup, always run:
```bash
make verify-setup
```

This will test:
- ✓ All package imports
- ✓ PostgreSQL connection and PostGIS extension
- ✓ Redis connection and operations
- ✓ FastAPI application endpoints
- ✓ Machine learning functionality

### 2. Code Quality

```bash
# Format code
make format

# Lint code
make lint

# Run tests
make test
```

### 3. Database Operations

```bash
# Open database shell
make db-shell

# Initialize database (if needed)
make db-init
```

### 4. Docker Operations

```bash
# Start all services
make docker-up

# View logs
make docker-logs

# Stop services
make docker-down
```

## Environment Configuration

Key environment variables in `.env`:

```bash
# Database
POSTGRES_SERVER=localhost
POSTGRES_USER=agri_nexa
POSTGRES_PASSWORD=password
POSTGRES_DB=agri_nexa_db

# Redis
REDIS_HOST=localhost
REDIS_PORT=6379

# External APIs (configure as needed)
AFRICAS_TALKING_API_KEY=your-key
MPESA_CONSUMER_KEY=your-key
GEMINI_API_KEY=your-key
```

## Next Steps

The project structure and core dependencies are now set up. The next tasks in the implementation plan include:

1. **Data Ingestion Pipeline** - Satellite data retrieval and processing
2. **Climate Shield Engine** - Drought detection and risk assessment
3. **Market Prophet Engine** - Price forecasting and recommendations
4. **Communication System** - SMS/USSD integration
5. **Web Dashboard** - User interface for cooperative leaders

See `.kiro/specs/agri-nexa/tasks.md` for the complete implementation roadmap.

## License

MIT License - see LICENSE file for details.