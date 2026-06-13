# CashSathi - Smart Cash Management Application

A production-ready mobile application that helps users manage physical cash with AI-powered features, voice assistance, and intelligent transaction tracking.

## Features

- 💰 Cash Balance Management
- 🎤 Multilingual Voice Assistant (10+ languages)
- 🤖 AI Transaction Understanding
- 📸 OCR Bill Scanner
- 📊 Advanced Analytics & Dashboards
- 💳 Budget Planning
- 👥 Borrow/Lend Tracker
- 🔒 Biometric Security
- 💬 AI Chat Assistant
- 📱 Offline-First Architecture
- 👨‍👩‍👧 Family Mode

## Tech Stack

### Frontend
- Flutter 3.x
- Provider/Riverpod (State Management)
- Hive (Local Database)
- fl_chart (Charts)
- speech_to_text (Voice Recognition)
- google_ml_kit (OCR)

### Backend
- FastAPI
- PostgreSQL
- SQLAlchemy
- OpenAI API
- Firebase Auth
- JWT Authentication

## Project Structure

```
cashsathi/
├── frontend/          # Flutter mobile app
├── backend/           # FastAPI server
├── docs/             # Documentation
└── tests/            # Test suites
```

## Quick Start

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend Setup
```bash
cd frontend
flutter pub get
flutter run
```

## Environment Variables

Create `.env` files in both frontend and backend directories (see `.env.example`).

## Documentation

- [Architecture Guide](docs/ARCHITECTURE.md)
- [API Documentation](docs/API.md)
- [Deployment Guide](docs/DEPLOYMENT.md)
- [Testing Strategy](docs/TESTING.md)

## License

MIT License
