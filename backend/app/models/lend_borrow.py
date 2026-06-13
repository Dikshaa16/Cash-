from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from ..core.database import Base

class LendBorrow(Base):
    __tablename__ = "lend_borrow"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    type = Column(String, nullable=False)  # lent, borrowed
    amount = Column(Float, nullable=False)
    amount_remaining = Column(Float, nullable=False)
    
    # Contact info
    contact_name = Column(String, nullable=False)
    contact_phone = Column(String)
    contact_id = Column(String)  # From phone contacts
    
    # Details
    description = Column(Text)
    due_date = Column(DateTime)
    
    # Status
    is_settled = Column(Boolean, default=False)
    settled_date = Column(DateTime)
    
    # Reminders
    reminder_enabled = Column(Boolean, default=True)
    last_reminder_sent = Column(DateTime)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="lend_borrows")
    payments = relationship("LendBorrowPayment", back_populates="lend_borrow", cascade="all, delete-orphan")

class LendBorrowPayment(Base):
    __tablename__ = "lend_borrow_payments"

    id = Column(Integer, primary_key=True, index=True)
    lend_borrow_id = Column(Integer, ForeignKey("lend_borrow.id"), nullable=False)
    
    amount = Column(Float, nullable=False)
    payment_date = Column(DateTime, default=datetime.utcnow)
    notes = Column(Text)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    lend_borrow = relationship("LendBorrow", back_populates="payments")
