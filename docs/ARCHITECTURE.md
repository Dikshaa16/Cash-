# CashSathi Architecture Documentation

## Overview

CashSathi is built using a modern, scalable architecture following clean code principles and best practices.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                     Flutter Mobile App                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  Presentation │  │   Business   │  │     Data     │      │
│  │     Layer     │  │    Logic     │  │    Layer     │      │
│  │   (Screens)   │  │  (Providers) │  │ (Repository) │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
                             │
                             │ HTTP/REST
                             ▼
┌─────────────────────────────────────────────────────────────┐
│                      FastAPI Backend                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │     API      │  │   Services   │  │   Database   │      │
│  │   Endpoints  │  │    Layer     │  │    Models    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
                             │
                    ┌────────┴────────┐
                    ▼                 ▼
         ┌──────────────────┐  ┌──────────────┐
         │   PostgreSQL     │  │  External    │
         │    Database      │  │   Services   │
         └──────────────────┘  └──────────────┘
                                     │
                        ┌────────────┼────────────┐
                        ▼            ▼            ▼
                   ┌─────────┐ ┌─────────┐ ┌─────────┐
                   │ OpenAI  │ │ Firebase│ │ Google  │
                   │   API   │ │  Auth   │ │ Vision  │
                   └─────────┘ └─────────┘ └─────────┘
```

## Frontend Architecture (Flutter)

### Layer Structure

#### 1. Presentation Layer
- **Screens**: UI components organized by feature
- **Widgets**: Reusable UI components
- **Theme**: Centralized styling and theming

#### 2. Business Logic Layer
- **Providers**: State management using Provider pattern
  - `AuthProvider`: Authentication state
  - `TransactionProvider`: Transaction management
  - `ThemeProvider`: Theme switching
- Handles business rules and data transformation

#### 3. Data Layer
- **Models**: Data structures and entities
- **Services**: API communication
  - `ApiService`: REST API client
- **Local Storage**: Hive for offline-first capability

### State Management

Using Provider pattern for:
- Simplicity and testability
- Reactive UI updates
- Dependency injection
- State isolation

### Offline-First Strategy

```
User Action
    ↓
Save to Local DB (Hive)
    ↓
Update UI Immediately
    ↓
Queue for Sync
    ↓
Background Sync when Online
    ↓
Update with Server Response
```

## Backend Architecture (FastAPI)

### Layer Structure

#### 1. API Layer (`app/api/`)
- Route handlers
- Request validation
- Response formatting
- Authentication middleware

#### 2. Service Layer
- Business logic
- AI processing
- Transaction calculations
- Budget management

#### 3. Data Access Layer (`app/models/`)
- SQLAlchemy ORM models
- Database queries
- Relationships

#### 4. Core Layer (`app/core/`)
- Configuration
- Security utilities
- Database connection
- Common utilities

### Database Schema

```sql
Users
├── id (PK)
├── email
├── username
├── hashed_password
├── current_balance
└── timestamps

Transactions
├── id (PK)
├── user_id (FK)
├── type
├── amount
├── category
├── merchant
├── description
├── location (lat/lng)
├── receipt_url
├── balance_after
└── timestamps

Budgets
├── id (PK)
├── user_id (FK)
├── name
├── amount
├── spent
├── category
├── period_type
└── timestamps

LendBorrow
├── id (PK)
├── user_id (FK)
├── type (lent/borrowed)
├── amount
├── contact_name
├── due_date
├── is_settled
└── timestamps

FamilyMembers
├── id (PK)
├── user_id (FK)
├── member_email
├── role
├── permissions
└── timestamps
```

## Security Architecture

### Authentication Flow

```
1. User Login
   ↓
2. FastAPI validates credentials
   ↓
3. Generate JWT token
   ↓
4. Return token to client
   ↓
5. Client stores in secure storage
   ↓
6. All subsequent requests include token
   ↓
7. Backend validates token
```

### Security Measures

1. **Password Security**
   - Bcrypt hashing
   - Salt per user
   - Minimum complexity requirements

2. **API Security**
   - JWT authentication
   - Token expiration
   - HTTPS only
   - CORS configuration

3. **Mobile Security**
   - Biometric authentication
   - PIN lock
   - Encrypted local storage
   - Secure key storage

## AI Integration Architecture

### Voice to Transaction Pipeline

```
User Speech
    ↓
Speech-to-Text (Flutter)
    ↓
Send to Backend
    ↓
OpenAI GPT-4 Processing
    ↓
Extract Transaction Data
    ↓
Return Structured Data
    ↓
User Confirms
    ↓
Create Transaction
```

### OCR Processing Pipeline

```
Receipt Image
    ↓
Upload to Backend
    ↓
Google Cloud Vision API
    ↓
Extract Text
    ↓
AI Parse Transaction Details
    ↓
Suggest Transaction
    ↓
User Confirms
    ↓
Save Transaction
```

## Scalability Considerations

### Horizontal Scaling
- Stateless API design
- Load balancer ready
- Database connection pooling
- Cached responses

### Vertical Scaling
- Efficient queries
- Database indexes
- Lazy loading
- Pagination

### Performance Optimization
- Redis caching layer
- Background job processing (Celery)
- CDN for static assets
- Image compression

## Deployment Architecture

```
Mobile App
    ↓
    │
    ├─→ App Store (iOS)
    └─→ Play Store (Android)

Backend API
    ↓
    │
    ├─→ AWS EC2/ECS (Docker)
    ├─→ Load Balancer (ALB)
    ├─→ RDS (PostgreSQL)
    ├─→ S3 (File Storage)
    └─→ CloudWatch (Monitoring)
```

## Technology Stack

### Frontend
- **Framework**: Flutter 3.x
- **State Management**: Provider
- **Local DB**: Hive
- **Charts**: FL Chart
- **HTTP**: Dio/HTTP
- **Voice**: speech_to_text
- **OCR**: google_ml_kit

### Backend
- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Authentication**: JWT
- **AI**: OpenAI GPT-4
- **OCR**: Google Cloud Vision
- **Task Queue**: Celery
- **Cache**: Redis

### Infrastructure
- **Cloud**: AWS
- **Container**: Docker
- **CI/CD**: GitHub Actions
- **Monitoring**: CloudWatch, Sentry

## Design Patterns Used

1. **Repository Pattern**: Data access abstraction
2. **Provider Pattern**: State management
3. **Factory Pattern**: Object creation
4. **Singleton Pattern**: Service instances
5. **Observer Pattern**: Reactive updates
6. **Strategy Pattern**: Payment methods

## Testing Strategy

### Frontend Testing
- **Unit Tests**: Business logic, utilities
- **Widget Tests**: UI components
- **Integration Tests**: User flows

### Backend Testing
- **Unit Tests**: Service functions
- **Integration Tests**: API endpoints
- **E2E Tests**: Complete workflows

## Monitoring & Logging

### Application Monitoring
- Performance metrics
- Error tracking (Sentry)
- User analytics
- API response times

### Infrastructure Monitoring
- Server health
- Database performance
- Network latency
- Resource utilization
