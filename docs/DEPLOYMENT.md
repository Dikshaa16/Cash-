# CashSathi Deployment Guide

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Backend Deployment](#backend-deployment)
3. [Frontend Deployment](#frontend-deployment)
4. [Database Setup](#database-setup)
5. [Environment Configuration](#environment-configuration)
6. [CI/CD Pipeline](#cicd-pipeline)
7. [Monitoring & Logging](#monitoring--logging)

---

## Prerequisites

### Required Tools
- Docker & Docker Compose
- Python 3.11+
- Flutter 3.x
- PostgreSQL 14+
- Redis 7+
- AWS CLI (for cloud deployment)
- Git

### Required Accounts
- AWS Account
- OpenAI API Key
- Google Cloud Account (for Vision API)
- Firebase Project
- App Store / Play Store Developer Accounts

---

## Backend Deployment

### Local Development

1. **Clone Repository**
```bash
git clone https://github.com/your-org/cashsathi.git
cd cashsathi/backend
```

2. **Create Virtual Environment**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup Environment Variables**
```bash
cp .env.example .env
# Edit .env with your credentials
```

5. **Initialize Database**
```bash
alembic upgrade head
```

6. **Run Development Server**
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Docker Deployment

1. **Build Docker Image**
```bash
docker build -t cashsathi-backend:latest .
```

2. **Run with Docker Compose**
```bash
docker-compose up -d
```

**docker-compose.yml:**
```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:password@db:5432/cashsathi
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis
    volumes:
      - ./backend:/app

  db:
    image: postgres:14
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=password
      - POSTGRES_DB=cashsathi
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  celery:
    build: ./backend
    command: celery -A app.celery worker --loglevel=info
    depends_on:
      - redis
      - db

volumes:
  postgres_data:
```

### AWS EC2 Deployment

1. **Launch EC2 Instance**
- Instance Type: t3.medium or higher
- OS: Ubuntu 22.04 LTS
- Security Group: Open ports 80, 443, 22

2. **Connect to Instance**
```bash
ssh -i your-key.pem ubuntu@your-instance-ip
```

3. **Install Dependencies**
```bash
sudo apt update
sudo apt install -y python3.11 python3-pip postgresql nginx
```

4. **Clone and Setup**
```bash
git clone https://github.com/your-org/cashsathi.git
cd cashsathi/backend
pip3 install -r requirements.txt
```

5. **Configure Nginx**
```nginx
server {
    listen 80;
    server_name api.cashsathi.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

6. **Setup Systemd Service**
```ini
[Unit]
Description=CashSathi API
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/cashsathi/backend
ExecStart=/usr/local/bin/uvicorn main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

7. **Start Service**
```bash
sudo systemctl enable cashsathi
sudo systemctl start cashsathi
```

### AWS ECS (Docker) Deployment

1. **Create ECR Repository**
```bash
aws ecr create-repository --repository-name cashsathi-backend
```

2. **Build and Push Image**
```bash
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com

docker build -t cashsathi-backend .
docker tag cashsathi-backend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/cashsathi-backend:latest
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/cashsathi-backend:latest
```

3. **Create ECS Task Definition**
```json
{
  "family": "cashsathi-backend",
  "containerDefinitions": [
    {
      "name": "backend",
      "image": "<account-id>.dkr.ecr.us-east-1.amazonaws.com/cashsathi-backend:latest",
      "portMappings": [
        {
          "containerPort": 8000,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "DATABASE_URL",
          "value": "postgresql://..."
        }
      ],
      "memory": 512,
      "cpu": 256
    }
  ]
}
```

4. **Create ECS Service**
```bash
aws ecs create-service \
  --cluster cashsathi-cluster \
  --service-name backend \
  --task-definition cashsathi-backend \
  --desired-count 2 \
  --launch-type FARGATE
```

---

## Frontend Deployment

### Build for Production

1. **Setup Flutter**
```bash
cd frontend
flutter pub get
```

2. **Configure API Endpoint**
Edit `lib/services/api_service.dart`:
```dart
static const String baseUrl = 'https://api.cashsathi.com/api';
```

### Android Build

1. **Configure Signing**
Create `android/key.properties`:
```properties
storePassword=<your-store-password>
keyPassword=<your-key-password>
keyAlias=cashsathi
storeFile=<path-to-keystore>
```

2. **Build APK**
```bash
flutter build apk --release
```

3. **Build App Bundle**
```bash
flutter build appbundle --release
```

4. **Upload to Play Store**
- Go to Google Play Console
- Create new app
- Upload `build/app/outputs/bundle/release/app-release.aab`
- Fill out store listing
- Submit for review

### iOS Build

1. **Setup Xcode**
```bash
cd ios
pod install
```

2. **Configure Signing**
- Open `ios/Runner.xcworkspace` in Xcode
- Set Team and Bundle Identifier
- Enable automatic signing

3. **Build Archive**
```bash
flutter build ios --release
```

4. **Upload to App Store**
- Open Xcode
- Product → Archive
- Upload to App Store Connect
- Submit for review

---

## Database Setup

### PostgreSQL on AWS RDS

1. **Create RDS Instance**
```bash
aws rds create-db-instance \
  --db-instance-identifier cashsathi-db \
  --db-instance-class db.t3.micro \
  --engine postgres \
  --master-username admin \
  --master-user-password <password> \
  --allocated-storage 20
```

2. **Run Migrations**
```bash
export DATABASE_URL="postgresql://admin:<password>@<rds-endpoint>:5432/cashsathi"
alembic upgrade head
```

3. **Seed Initial Data**
```bash
python scripts/seed_data.py
```

### Database Backup

1. **Automated Backups**
RDS automatically creates daily backups (7-day retention)

2. **Manual Backup**
```bash
pg_dump -h <rds-endpoint> -U admin cashsathi > backup.sql
```

3. **Restore Backup**
```bash
psql -h <rds-endpoint> -U admin cashsathi < backup.sql
```

---

## Environment Configuration

### Backend Environment Variables

```bash
# Database
DATABASE_URL=postgresql://user:password@host:5432/cashsathi

# JWT
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# OpenAI
OPENAI_API_KEY=sk-your-openai-api-key

# Firebase
FIREBASE_CREDENTIALS_PATH=/path/to/firebase-credentials.json

# Redis
REDIS_URL=redis://localhost:6379

# Google Cloud
GOOGLE_APPLICATION_CREDENTIALS=/path/to/google-credentials.json

# App
DEBUG=False
CORS_ORIGINS=https://cashsathi.com,https://app.cashsathi.com
```

### Frontend Environment

Create `frontend/lib/config/app_config.dart`:
```dart
class AppConfig {
  static const String apiBaseUrl = 'https://api.cashsathi.com/api';
  static const String environment = 'production';
  static const bool enableLogging = false;
}
```

---

## CI/CD Pipeline

### GitHub Actions Workflow

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy CashSathi

on:
  push:
    branches: [main]

jobs:
  test-backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: |
          cd backend
          pip install -r requirements.txt
      - name: Run tests
        run: |
          cd backend
          pytest

  deploy-backend:
    needs: test-backend
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v2
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: us-east-1
      - name: Build and push Docker image
        run: |
          aws ecr get-login-password | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com
          docker build -t cashsathi-backend backend/
          docker tag cashsathi-backend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/cashsathi-backend:latest
          docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/cashsathi-backend:latest
      - name: Update ECS service
        run: |
          aws ecs update-service --cluster cashsathi-cluster --service backend --force-new-deployment

  deploy-mobile:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: subosito/flutter-action@v2
        with:
          flutter-version: '3.16.0'
      - name: Build Android
        run: |
          cd frontend
          flutter pub get
          flutter build appbundle --release
      - name: Upload to Play Store
        uses: r0adkll/upload-google-play@v1
        with:
          serviceAccountJsonPlainText: ${{ secrets.PLAY_STORE_JSON }}
          packageName: com.cashsathi.app
          releaseFiles: frontend/build/app/outputs/bundle/release/app-release.aab
          track: production
```

---

## Monitoring & Logging

### CloudWatch Setup

1. **Install CloudWatch Agent**
```bash
wget https://s3.amazonaws.com/amazoncloudwatch-agent/ubuntu/amd64/latest/amazon-cloudwatch-agent.deb
sudo dpkg -i amazon-cloudwatch-agent.deb
```

2. **Configure Logs**
```json
{
  "logs": {
    "logs_collected": {
      "files": {
        "collect_list": [
          {
            "file_path": "/var/log/cashsathi/*.log",
            "log_group_name": "/cashsathi/backend",
            "log_stream_name": "{instance_id}"
          }
        ]
      }
    }
  }
}
```

### Sentry Integration

1. **Install Sentry SDK**
```bash
pip install sentry-sdk
```

2. **Initialize in Backend**
```python
import sentry_sdk
from sentry_sdk.integrations.fastapi import FastApiIntegration

sentry_sdk.init(
    dsn="your-sentry-dsn",
    integrations=[FastApiIntegration()],
    traces_sample_rate=1.0
)
```

3. **Initialize in Flutter**
```dart
import 'package:sentry_flutter/sentry_flutter.dart';

await SentryFlutter.init(
  (options) {
    options.dsn = 'your-sentry-dsn';
  },
  appRunner: () => runApp(MyApp()),
);
```

### Health Checks

**Backend Health Endpoint:**
```python
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "database": await check_database(),
        "redis": await check_redis()
    }
```

### Performance Monitoring

1. **New Relic APM**
2. **Datadog**
3. **Prometheus + Grafana**

---

## SSL/TLS Configuration

### Let's Encrypt with Certbot

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d api.cashsathi.com
```

Auto-renewal:
```bash
sudo crontab -e
0 0 1 * * certbot renew
```

---

## Scaling Considerations

### Horizontal Scaling
- Use AWS Auto Scaling Groups
- Configure ECS service with min 2, max 10 tasks
- Enable Application Load Balancer

### Database Scaling
- Enable RDS Read Replicas
- Configure connection pooling (SQLAlchemy)
- Use Redis for caching

### CDN Setup
- Use CloudFront for API caching
- Cache static assets
- Enable gzip compression

---

## Rollback Strategy

1. **ECS Rollback**
```bash
aws ecs update-service --cluster cashsathi-cluster --service backend --task-definition cashsathi-backend:previous-version
```

2. **Database Rollback**
```bash
alembic downgrade -1
```

3. **Mobile Rollback**
- Use staged rollout in Play Store/App Store
- Monitor crash reports
- Halt rollout if issues detected

---

## Post-Deployment Checklist

- [ ] All environment variables configured
- [ ] Database migrations applied
- [ ] SSL certificates installed
- [ ] Health checks passing
- [ ] Monitoring alerts configured
- [ ] Backup strategy in place
- [ ] Load testing completed
- [ ] Security audit completed
- [ ] Documentation updated
- [ ] Team notified of deployment
