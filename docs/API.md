# CashSathi API Documentation

## Base URL
```
Production: https://api.cashsathi.com
Development: http://localhost:8000
```

## Authentication

All authenticated endpoints require a Bearer token in the Authorization header:
```
Authorization: Bearer <your_jwt_token>
```

---

## Authentication Endpoints

### Register User
**POST** `/api/auth/register`

Create a new user account.

**Request Body:**
```json
{
  "email": "user@example.com",
  "username": "username",
  "password": "password123",
  "full_name": "John Doe",
  "phone": "+91-9876543210"
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "username",
  "full_name": "John Doe",
  "is_active": true,
  "current_balance": 0.0,
  "currency": "INR",
  "language": "en",
  "theme": "dark",
  "created_at": "2024-01-01T00:00:00"
}
```

### Login
**POST** `/api/auth/login`

Authenticate and receive JWT token.

**Request Body:** (form-urlencoded)
```
username=username
password=password123
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Get Current User
**GET** `/api/auth/me`

Get authenticated user's profile.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "username",
  "full_name": "John Doe",
  "current_balance": 5000.0,
  "currency": "INR",
  "language": "en"
}
```

---

## Transaction Endpoints

### Create Transaction
**POST** `/api/transactions/`

Add a new transaction.

**Request Body:**
```json
{
  "type": "expense",
  "amount": 500.0,
  "category": "food",
  "subcategory": "restaurant",
  "merchant": "McDonald's",
  "description": "Lunch",
  "notes": "With friends",
  "payment_method": "cash",
  "latitude": 28.6139,
  "longitude": 77.2090,
  "location_name": "Connaught Place"
}
```

**Response:** `200 OK`
```json
{
  "id": 123,
  "user_id": 1,
  "type": "expense",
  "amount": 500.0,
  "category": "food",
  "merchant": "McDonald's",
  "description": "Lunch",
  "balance_after": 4500.0,
  "transaction_date": "2024-01-01T12:00:00",
  "created_at": "2024-01-01T12:00:00"
}
```

### Get Transactions
**GET** `/api/transactions/`

Retrieve user's transactions with optional filters.

**Query Parameters:**
- `skip` (int): Pagination offset (default: 0)
- `limit` (int): Number of results (default: 100, max: 1000)
- `type` (string): Filter by type (income, expense, atm_withdrawal, atm_deposit)
- `category` (string): Filter by category
- `start_date` (datetime): Filter from date
- `end_date` (datetime): Filter to date

**Example:**
```
GET /api/transactions/?type=expense&limit=20
```

**Response:** `200 OK`
```json
[
  {
    "id": 123,
    "type": "expense",
    "amount": 500.0,
    "category": "food",
    "merchant": "McDonald's",
    "description": "Lunch",
    "balance_after": 4500.0,
    "transaction_date": "2024-01-01T12:00:00"
  }
]
```

### Get Single Transaction
**GET** `/api/transactions/{transaction_id}`

Get details of a specific transaction.

**Response:** `200 OK`
```json
{
  "id": 123,
  "type": "expense",
  "amount": 500.0,
  "category": "food",
  "merchant": "McDonald's",
  "description": "Lunch",
  "notes": "With friends",
  "latitude": 28.6139,
  "longitude": 77.2090,
  "location_name": "Connaught Place",
  "balance_after": 4500.0,
  "has_receipt": false,
  "transaction_date": "2024-01-01T12:00:00"
}
```

### Update Transaction
**PUT** `/api/transactions/{transaction_id}`

Update an existing transaction.

**Request Body:**
```json
{
  "amount": 550.0,
  "description": "Lunch with team"
}
```

**Response:** `200 OK`

### Delete Transaction
**DELETE** `/api/transactions/{transaction_id}`

Delete a transaction.

**Response:** `200 OK`
```json
{
  "message": "Transaction deleted successfully"
}
```

---

## Analytics Endpoints

### Get Dashboard
**GET** `/api/analytics/dashboard`

Get comprehensive dashboard analytics.

**Query Parameters:**
- `period` (string): day, week, month, year (default: month)

**Response:** `200 OK`
```json
{
  "current_balance": 5000.0,
  "total_income": 25000.0,
  "total_expense": 20000.0,
  "net_savings": 5000.0,
  "transaction_count": 45,
  "category_breakdown": {
    "food": 5000.0,
    "transport": 3000.0,
    "shopping": 8000.0
  },
  "daily_trend": {
    "2024-01-01": {"income": 1000, "expense": 500},
    "2024-01-02": {"income": 0, "expense": 300}
  },
  "period": "month"
}
```

### Spending by Category
**GET** `/api/analytics/spending-by-category`

Get spending breakdown by category.

**Query Parameters:**
- `days` (int): Number of days to analyze (default: 30)

**Response:** `200 OK`
```json
[
  {
    "category": "food",
    "total": 5000.0,
    "count": 15
  },
  {
    "category": "transport",
    "total": 3000.0,
    "count": 20
  }
]
```

### Monthly Comparison
**GET** `/api/analytics/monthly-comparison`

Compare spending across months.

**Response:** `200 OK`
```json
[
  {
    "month": "2024-01",
    "total": 20000.0
  },
  {
    "month": "2024-02",
    "total": 18000.0
  }
]
```

---

## AI Endpoints

### Voice to Transaction
**POST** `/api/ai/voice-to-transaction`

Convert voice input to structured transaction data.

**Request Body:**
```json
{
  "audio_text": "I spent 200 rupees on food at McDonald's",
  "language": "en"
}
```

**Response:** `200 OK`
```json
{
  "success": true,
  "transaction_data": {
    "type": "expense",
    "amount": 200.0,
    "category": "food",
    "merchant": "McDonald's",
    "description": "Food expense",
    "notes": ""
  },
  "original_text": "I spent 200 rupees on food at McDonald's",
  "confidence": 0.9
}
```

### AI Chat
**POST** `/api/ai/chat`

Chat with AI financial assistant.

**Query Parameters:**
- `message` (string): User's question

**Response:** `200 OK`
```json
{
  "response": "Based on your spending pattern, you spent most on shopping this month (₹8,000). Consider setting a budget to control expenses.",
  "balance": 5000.0
}
```

### Get AI Insights
**GET** `/api/ai/insights`

Get AI-powered financial insights.

**Response:** `200 OK`
```json
{
  "insights": "This month you've saved 20% of your income. Your biggest expense is shopping. Consider reducing shopping expenses by 15% to increase savings.",
  "total_expense": 20000.0,
  "total_income": 25000.0,
  "category_breakdown": {
    "food": 5000.0,
    "shopping": 8000.0
  }
}
```

---

## OCR Endpoints

### Scan Receipt
**POST** `/api/ocr/scan-receipt`

Upload and scan receipt image.

**Request:** multipart/form-data
```
file: <image_file>
```

**Response:** `200 OK`
```json
{
  "success": true,
  "extracted_data": {
    "raw_text": "Full OCR text...",
    "amount": 450.0,
    "merchant": "Big Bazaar",
    "date": "2024-01-01",
    "items": []
  },
  "suggested_transaction": {
    "type": "expense",
    "amount": 450.0,
    "category": "shopping",
    "merchant": "Big Bazaar",
    "description": "Receipt from Big Bazaar"
  }
}
```

---

## Budget Endpoints

### Create Budget
**POST** `/api/budget/`

Create a new budget.

**Request Body:**
```json
{
  "name": "Monthly Food Budget",
  "amount": 10000.0,
  "category": "food",
  "period_type": "monthly",
  "start_date": "2024-01-01T00:00:00",
  "end_date": "2024-01-31T23:59:59"
}
```

**Response:** `200 OK`

### Get Budgets
**GET** `/api/budget/`

Get all active budgets with spending information.

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "Monthly Food Budget",
    "amount": 10000.0,
    "spent": 5000.0,
    "remaining": 5000.0,
    "percentage": 50.0,
    "category": "food",
    "period_type": "monthly",
    "is_over_budget": false,
    "alert_threshold": 80.0
  }
]
```

### Delete Budget
**DELETE** `/api/budget/{budget_id}`

Delete a budget.

**Response:** `200 OK`

---

## Lend/Borrow Endpoints

### Create Lend/Borrow Record
**POST** `/api/lend-borrow/`

Create a new lend or borrow record.

**Request Body:**
```json
{
  "type": "lent",
  "amount": 5000.0,
  "contact_name": "Rahul Kumar",
  "contact_phone": "+91-9876543210",
  "description": "Birthday party expenses",
  "due_date": "2024-02-01T00:00:00"
}
```

**Response:** `200 OK`

### Get Lend/Borrow Records
**GET** `/api/lend-borrow/`

Get all lend/borrow records.

**Query Parameters:**
- `type` (string): lent or borrowed
- `settled` (boolean): Filter by settlement status

**Response:** `200 OK`

### Add Payment
**POST** `/api/lend-borrow/{record_id}/payment`

Add a payment to lend/borrow record.

**Request Body:**
```json
{
  "amount": 2000.0,
  "notes": "Partial payment received"
}
```

**Response:** `200 OK`

### Get Summary
**GET** `/api/lend-borrow/summary`

Get summary of all lend/borrow records.

**Response:** `200 OK`
```json
{
  "total_lent": 10000.0,
  "total_borrowed": 5000.0,
  "net_balance": 5000.0,
  "lent_count": 3,
  "borrowed_count": 2
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Invalid request data"
}
```

### 401 Unauthorized
```json
{
  "detail": "Could not validate credentials"
}
```

### 404 Not Found
```json
{
  "detail": "Resource not found"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

---

## Rate Limiting

- 100 requests per minute per user
- 1000 requests per hour per user
- Exceeding limits returns `429 Too Many Requests`

## Pagination

List endpoints support pagination:
- `skip`: Offset (default: 0)
- `limit`: Results per page (default: 100, max: 1000)

## Date Format

All dates use ISO 8601 format:
```
2024-01-01T12:00:00
```
