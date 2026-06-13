from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from ..core.database import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Transaction details
    type = Column(String, nullable=False)  # income, expense, atm_withdrawal, atm_deposit
    amount = Column(Float, nullable=False)
    category = Column(String, nullable=False)
    subcategory = Column(String)
    merchant = Column(String)
    description = Column(Text)
    notes = Column(Text)
    
    # Location
    latitude = Column(Float)
    longitude = Column(Float)
    location_name = Column(String)
    
    # Receipt
    receipt_url = Column(String)
    has_receipt = Column(Boolean, default=False)
    
    # AI extracted data
    ai_confidence = Column(Float)
    ocr_data = Column(Text)  # JSON string
    
    # Payment method
    payment_method = Column(String, default="cash")  # cash, card, upi
    
    # Timestamps
    transaction_date = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Balance after transaction
    balance_after = Column(Float)
    
    # Relationships
    user = relationship("User", back_populates="transactions")

class TransactionCategory(Base):
    __tablename__ = "transaction_categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    type = Column(String, nullable=False)  # income, expense
    icon = Column(String)
    color = Column(String)
    parent_id = Column(Integer, ForeignKey("transaction_categories.id"))
    is_default = Column(Boolean, default=True)
