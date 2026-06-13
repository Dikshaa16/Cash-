# CashSathi - Quick Setup Guide

## Prerequisites
- Python 3.11+
- Flutter 3.x
- PostgreSQL 14+
- Node.js (optional, for development tools)

## Backend Setup (5 minutes)

### 1. Navigate to backend directory
```bash
cd backend
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment
```bash
cp .env.example .env
```
Edit `.env` and add your API keys:
- OpenAI API key
- PostgreSQL connection string
- Firebase credentials path
- Google Cloud credentials path

### 5. Setup database
```bash
# Create database
createdb cashsathi

# Run migrations
alembic upgrade head
```

### 6. Start server
```bash
uvicorn main:app --reload
```

Backend will run at: http://localhost:8000

## Frontend Setup (3 minutes)

### 1. Navigate to frontend directory
```bash
cd frontend
```

### 2. Install dependencies
```bash
flutter pub get
```

### 3. Run on device/emulator
```bash
# Check available devices
flutter devices

# Run on connected device
flutter run
```

## Quick Test

### Test Backend
```bash
curl http://localhost:8000/health
```

Should return: `{"status":"healthy"}`

### Test Frontend
1. Register a new account
2. Login
3. Add a test transaction
4. Try voice assistant

## Common Issues

### Backend won't start
- Check Python version: `python --version`
- Ensure PostgreSQL is running
- Verify .env file configuration

### Frontend won't build
- Run `flutter doctor` to check setup
- Clear cache: `flutter clean && flutter pub get`
- Check Flutter version: `flutter --version`

### Database connection error
- Verify PostgreSQL is running: `pg_isready`
- Check DATABASE_URL in .env
- Ensure database exists: `psql -l`

## Next Steps

1. Read [Architecture Documentation](docs/ARCHITECTURE.md)
2. Review [API Documentation](docs/API.md)
3. Check [Deployment Guide](docs/DEPLOYMENT.md)
4. Explore [Testing Strategy](docs/TESTING.md)

## Development Workflow

```bash
# Start backend
cd backend && uvicorn main:app --reload

# Start frontend (new terminal)
cd frontend && flutter run

# Run tests (new terminal)
cd backend && pytest
cd frontend && flutter test
```

## API Endpoints

Base URL: `http://localhost:8000/api`

- POST `/auth/register` - Register user
- POST `/auth/login` - Login
- GET `/transactions/` - Get transactions
- POST `/transactions/` - Create transaction
- POST `/ai/voice-to-transaction` - Voice to transaction
- GET `/analytics/dashboard` - Get dashboard data

## Support

For issues or questions:
- Check documentation in `/docs`
- Review code comments
- Check API documentation: http://localhost:8000/docs

## Production Deployment

See [DEPLOYMENT.md](docs/DEPLOYMENT.md) for detailed production deployment instructions.
