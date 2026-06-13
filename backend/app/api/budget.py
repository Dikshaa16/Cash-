from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from ..core.database import get_db
from ..models.user import User
from ..models.budget import Budget
from ..models.transaction import Transaction
from .auth import get_current_user

router = APIRouter()

@router.post("/")
async def create_budget(
    name: str,
    amount: float,
    category: str = None,
    period_type: str = "monthly",
    start_date: datetime = None,
    end_date: datetime = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new budget"""
    
    budget = Budget(
        user_id=current_user.id,
        name=name,
        amount=amount,
        category=category,
        period_type=period_type,
        start_date=start_date or datetime.utcnow(),
        end_date=end_date or datetime.utcnow()
    )
    
    db.add(budget)
    db.commit()
    db.refresh(budget)
    
    return budget

@router.get("/")
async def get_budgets(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all budgets with spending info"""
    
    budgets = db.query(Budget).filter(
        Budget.user_id == current_user.id,
        Budget.is_active == True
    ).all()
    
    budget_data = []
    for budget in budgets:
        # Calculate spent amount
        query = db.query(Transaction).filter(
            Transaction.user_id == current_user.id,
            Transaction.type == "expense",
            Transaction.transaction_date >= budget.start_date,
            Transaction.transaction_date <= budget.end_date
        )
        
        if budget.category:
            query = query.filter(Transaction.category == budget.category)
        
        transactions = query.all()
        spent = sum(t.amount for t in transactions)
        
        budget.spent = spent
        db.commit()
        
        budget_data.append({
            "id": budget.id,
            "name": budget.name,
            "amount": budget.amount,
            "spent": spent,
            "remaining": budget.amount - spent,
            "percentage": (spent / budget.amount * 100) if budget.amount > 0 else 0,
            "category": budget.category,
            "period_type": budget.period_type,
            "start_date": budget.start_date,
            "end_date": budget.end_date,
            "is_over_budget": spent > budget.amount,
            "alert_threshold": budget.alert_threshold
        })
    
    return budget_data

@router.delete("/{budget_id}")
async def delete_budget(
    budget_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a budget"""
    
    budget = db.query(Budget).filter(
        Budget.id == budget_id,
        Budget.user_id == current_user.id
    ).first()
    
    if not budget:
        raise HTTPException(status_code=404, detail="Budget not found")
    
    db.delete(budget)
    db.commit()
    
    return {"message": "Budget deleted successfully"}
