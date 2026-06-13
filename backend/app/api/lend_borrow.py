from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from ..core.database import get_db
from ..models.user import User
from ..models.lend_borrow import LendBorrow, LendBorrowPayment
from .auth import get_current_user

router = APIRouter()

@router.post("/")
async def create_lend_borrow(
    type: str,
    amount: float,
    contact_name: str,
    contact_phone: str = None,
    description: str = None,
    due_date: datetime = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create new lend/borrow record"""
    
    record = LendBorrow(
        user_id=current_user.id,
        type=type,
        amount=amount,
        amount_remaining=amount,
        contact_name=contact_name,
        contact_phone=contact_phone,
        description=description,
        due_date=due_date
    )
    
    db.add(record)
    db.commit()
    db.refresh(record)
    
    return record

@router.get("/")
async def get_lend_borrow(
    type: str = None,
    settled: bool = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all lend/borrow records"""
    
    query = db.query(LendBorrow).filter(LendBorrow.user_id == current_user.id)
    
    if type:
        query = query.filter(LendBorrow.type == type)
    if settled is not None:
        query = query.filter(LendBorrow.is_settled == settled)
    
    records = query.order_by(LendBorrow.created_at.desc()).all()
    
    return records

@router.post("/{record_id}/payment")
async def add_payment(
    record_id: int,
    amount: float,
    notes: str = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Add payment to lend/borrow record"""
    
    record = db.query(LendBorrow).filter(
        LendBorrow.id == record_id,
        LendBorrow.user_id == current_user.id
    ).first()
    
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    
    if record.is_settled:
        raise HTTPException(status_code=400, detail="Record already settled")
    
    # Create payment
    payment = LendBorrowPayment(
        lend_borrow_id=record.id,
        amount=amount,
        notes=notes
    )
    
    # Update remaining amount
    record.amount_remaining -= amount
    
    # Check if settled
    if record.amount_remaining <= 0:
        record.is_settled = True
        record.settled_date = datetime.utcnow()
        record.amount_remaining = 0
    
    db.add(payment)
    db.commit()
    db.refresh(record)
    
    return {
        "message": "Payment recorded",
        "record": record,
        "payment": payment
    }

@router.get("/summary")
async def get_summary(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get lend/borrow summary"""
    
    lent_records = db.query(LendBorrow).filter(
        LendBorrow.user_id == current_user.id,
        LendBorrow.type == "lent",
        LendBorrow.is_settled == False
    ).all()
    
    borrowed_records = db.query(LendBorrow).filter(
        LendBorrow.user_id == current_user.id,
        LendBorrow.type == "borrowed",
        LendBorrow.is_settled == False
    ).all()
    
    total_lent = sum(r.amount_remaining for r in lent_records)
    total_borrowed = sum(r.amount_remaining for r in borrowed_records)
    
    return {
        "total_lent": total_lent,
        "total_borrowed": total_borrowed,
        "net_balance": total_lent - total_borrowed,
        "lent_count": len(lent_records),
        "borrowed_count": len(borrowed_records)
    }
