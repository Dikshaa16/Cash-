# CashSathi Testing Strategy

## Overview
Comprehensive testing strategy covering unit, integration, and end-to-end tests for both backend and frontend.

## Backend Testing

### Unit Tests
Test individual functions and methods in isolation.

**Example: Test Transaction Service**
```python
import pytest
from app.services.transaction_service import TransactionService

def test_calculate_balance():
    service = TransactionService()
    balance = service.calculate_balance(1000, "expense", 200)
    assert balance == 800

def test_categorize_transaction():
    service = TransactionService()
    category = service.auto_categorize("McDonald's")
    assert category == "food"
```

### Integration Tests
Test API endpoints with database.

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_transaction():
    response = client.post(
        "/api/transactions/",
        headers={"Authorization": "Bearer test_token"},
        json={
            "type": "expense",
            "amount": 500,
            "category": "food"
        }
    )
    assert response.status_code == 200
    assert response.json()["amount"] == 500
```

### Run Backend Tests
```bash
cd backend
pytest tests/ -v --cov=app --cov-report=html
```

## Frontend Testing

### Widget Tests
```dart
testWidgets('Balance card displays correctly', (WidgetTester tester) async {
  await tester.pumpWidget(
    MaterialApp(
      home: BalanceCard(),
    ),
  );
  
  expect(find.text('Total Cash Balance'), findsOneWidget);
});
```

### Integration Tests
```dart
void main() {
  testWidgets('Complete transaction flow', (WidgetTester tester) async {
    await tester.pumpWidget(MyApp());
    
    await tester.tap(find.byIcon(Icons.add));
    await tester.pumpAndSettle();
    
    await tester.enterText(find.byType(TextField).first, '500');
    await tester.tap(find.text('Save'));
    
    expect(find.text('Transaction added'), findsOneWidget);
  });
}
```

### Run Flutter Tests
```bash
cd frontend
flutter test
flutter test --coverage
```

## E2E Testing

Use integration_test package for end-to-end tests:

```dart
void main() {
  IntegrationTestWidgetsFlutterBinding.ensureInitialized();
  
  testWidgets('User can add transaction via voice', (WidgetTester tester) async {
    app.main();
    await tester.pumpAndSettle();
    
    // Login
    await tester.enterText(find.byKey(Key('username')), 'testuser');
    await tester.tap(find.text('Login'));
    await tester.pumpAndSettle();
    
    // Navigate to voice
    await tester.tap(find.byIcon(Icons.mic_rounded));
    await tester.pumpAndSettle();
    
    // Add transaction
    // ... test voice flow
  });
}
```

## Load Testing

### Using Locust
```python
from locust import HttpUser, task, between

class CashSathiUser(HttpUser):
    wait_time = between(1, 3)
    
    @task
    def get_transactions(self):
        self.client.get("/api/transactions/",
                       headers={"Authorization": f"Bearer {self.token}"})
    
    @task
    def create_transaction(self):
        self.client.post("/api/transactions/",
                        json={"type": "expense", "amount": 100, "category": "food"},
                        headers={"Authorization": f"Bearer {self.token}"})
```

Run: `locust -f locustfile.py --host=https://api.cashsathi.com`

## Security Testing

### OWASP ZAP
```bash
docker run -t owasp/zap2docker-stable zap-baseline.py -t https://api.cashsathi.com
```

### Penetration Testing Checklist
- [ ] SQL Injection tests
- [ ] XSS vulnerability tests
- [ ] CSRF protection verification
- [ ] Authentication bypass attempts
- [ ] API rate limiting tests

## Performance Testing

### API Response Time Targets
- P50: < 100ms
- P95: < 300ms
- P99: < 500ms

### Monitoring
```python
import time
from functools import wraps

def measure_performance(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start = time.time()
        result = await func(*args, **kwargs)
        duration = time.time() - start
        print(f"{func.__name__} took {duration:.2f}s")
        return result
    return wrapper
```

## CI/CD Testing Pipeline

```yaml
test:
  stage: test
  script:
    - pytest backend/tests/ --cov
    - flutter test frontend/
    - integration_test
```
