from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import json

from ..core.database import get_db
from ..core.config import settings
from ..models.user import User
from ..models.transaction import Transaction
from ..schemas.transaction import VoiceTransactionRequest, TransactionCreate
from .auth import get_current_user

router = APIRouter()

# OpenAI client - optional, will use mock data if not configured
try:
    from openai import OpenAI
    client = OpenAI(api_key=settings.OPENAI_API_KEY) if settings.OPENAI_API_KEY and settings.OPENAI_API_KEY != "sk-test-key" else None
except:
    client = None

@router.post("/voice-to-transaction")
async def voice_to_transaction(
    request: VoiceTransactionRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Convert voice input to structured transaction data using AI"""
    
    prompt = f"""
    Extract transaction details from this text: "{request.audio_text}"
    
    Analyze and return JSON with:
    - type: "income", "expense", "atm_withdrawal", or "atm_deposit"
    - amount: numeric value
    - category: food, transport, shopping, bills, salary, etc.
    - merchant: store/person name if mentioned
    - description: brief summary
    - notes: additional context
    
    Rules:
    - "spent", "paid", "bought" = expense
    - "received", "got", "earned" = income
    - "withdrew", "ATM" = atm_withdrawal
    - "borrowed" or "lent" context should be noted
    
    Return only valid JSON.
    """
    
    try:
        # Use OpenAI if available, otherwise use simple parsing
        if client:
            response = client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a financial transaction parser. Extract structured data from natural language."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3
            )
            transaction_data = json.loads(response.choices[0].message.content)
        else:
            # Simple fallback parsing
            text = request.audio_text.lower()
            transaction_data = {
                "type": "expense" if any(word in text for word in ["spent", "paid", "bought"]) else "income",
                "amount": float(''.join(filter(str.isdigit, text))) if any(c.isdigit() for c in text) else 0,
                "category": "food" if "food" in text else "shopping",
                "merchant": None,
                "description": request.audio_text,
                "notes": "Parsed without AI"
            }
        
        return {
            "success": True,
            "transaction_data": transaction_data,
            "original_text": request.audio_text,
            "confidence": 0.9 if client else 0.6
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI processing failed: {str(e)}")

@router.post("/chat")
async def ai_chat(
    message: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """AI assistant for financial queries"""
    
    # Get recent transactions for context
    recent_transactions = db.query(Transaction).filter(
        Transaction.user_id == current_user.id
    ).order_by(Transaction.transaction_date.desc()).limit(20).all()
    
    context = f"""
    User's current balance: ₹{current_user.current_balance}
    Recent transactions: {len(recent_transactions)}
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": f"You are CashSathi, a helpful financial assistant. User context: {context}"},
                {"role": "user", "content": message}
            ],
            temperature=0.7
        )
        
        return {
            "response": response.choices[0].message.content,
            "balance": current_user.current_balance
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI chat failed: {str(e)}")

@router.get("/insights")
async def get_insights(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate AI-powered financial insights"""
    
    from datetime import datetime, timedelta
    from sqlalchemy import func
    
    # Get last 30 days data
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    
    transactions = db.query(Transaction).filter(
        Transaction.user_id == current_user.id,
        Transaction.transaction_date >= thirty_days_ago
    ).all()
    
    # Calculate stats
    total_expense = sum(t.amount for t in transactions if t.type == "expense")
    total_income = sum(t.amount for t in transactions if t.type == "income")
    
    # Category breakdown
    category_spending = {}
    for t in transactions:
        if t.type == "expense":
            category_spending[t.category] = category_spending.get(t.category, 0) + t.amount
    
    insights_prompt = f"""
    Generate 3-5 personalized financial insights based on:
    - Total expenses: ₹{total_expense}
    - Total income: ₹{total_income}
    - Current balance: ₹{current_user.current_balance}
    - Top spending categories: {category_spending}
    
    Provide actionable advice and observations.
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a financial advisor providing brief, actionable insights."},
                {"role": "user", "content": insights_prompt}
            ],
            temperature=0.7
        )
        
        return {
            "insights": response.choices[0].message.content,
            "total_expense": total_expense,
            "total_income": total_income,
            "category_breakdown": category_spending
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Insights generation failed: {str(e)}")
