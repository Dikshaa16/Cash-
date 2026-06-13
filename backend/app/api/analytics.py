from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta
from typing import Dict, List

from ..core.database import get_db
from ..models.user import User
from ..models.transaction import Transaction
from .auth import get_current_user

router = APIRouter()

@router.get("/dashboard")
async def get_dashboard(
    period: str = "month",
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get dashboard analytics"""
    
    # Calculate date range
    now = datetime.utcnow()
    if period == "day":
        start_date = now - timedelta(days=1)
    elif period == "week":
        start_date = now - timedelta(days=7)
    elif period == "month":
        start_date = now - timedelta(days=30)
    else:
        start_date = now - timedelta(days=365)
    
    # Get transactions
    transactions = db.query(Transaction).filter(
        Transaction.user_id == current_user.id,
        Transaction.transaction_date >= start_date
    ).all()
    
    # Calculate totals
    total_income = sum(t.amount for t in transactions if t.type in ["income", "atm_deposit"])
    total_expense = sum(t.amount for t in transactions if t.type in ["expense", "atm_withdrawal"])
    
    # Category breakdown
    category_data = {}
    for t in transactions:
        if t.type == "expense":
            category_data[t.category] = category_data.get(t.category, 0) + t.amount
    
    # Daily trend
    daily_data = {}
    for t in transactions:
        date_key = t.transaction_date.strftime("%Y-%m-%d")
        if date_key not in daily_data:
            daily_data[date_key] = {"income": 0, "expense": 0}
        
        if t.type in ["income", "atm_deposit"]:
            daily_data[date_key]["income"] += t.amount
        else:
            daily_data[date_key]["expense"] += t.amount
    
    return {
        "current_balance": current_user.current_balance,
        "total_income": total_income,
        "total_expense": total_expense,
        "net_savings": total_income - total_expense,
        "transaction_count": len(transactions),
        "category_breakdown": category_data,
        "daily_trend": daily_data,
        "period": period
    }

@router.get("/spending-by-category")
async def spending_by_category(
    days: int = 30,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get spending breakdown by category"""
    
    start_date = datetime.utcnow() - timedelta(days=days)
    
    results = db.query(
        Transaction.category,
        func.sum(Transaction.amount).label("total"),
        func.count(Transaction.id).label("count")
    ).filter(
        Transaction.user_id == current_user.id,
        Transaction.type == "expense",
        Transaction.transaction_date >= start_date
    ).group_by(Transaction.category).all()
    
    return [
        {
            "category": r.category,
            "total": float(r.total),
            "count": r.count
        }
        for r in results
    ]

@router.get("/monthly-comparison")
async def monthly_comparison(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Compare spending across months"""
    
    results = db.query(
        func.date_trunc('month', Transaction.transaction_date).label('month'),
        func.sum(Transaction.amount).label('total')
    ).filter(
        Transaction.user_id == current_user.id,
        Transaction.type == "expense"
    ).group_by('month').order_by('month').all()
    
    return [
        {
            "month": r.month.strftime("%Y-%m"),
            "total": float(r.total)
        }
        for r in results
    ]
