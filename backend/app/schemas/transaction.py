from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class TransactionBase(BaseModel):
    type: str
    amount: float
    category: str
    subcategory: Optional[str] = None
    merchant: Optional[str] = None
    description: Optional[str] = None
    notes: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    location_name: Optional[str] = None
    payment_method: str = "cash"

class TransactionCreate(TransactionBase):
    transaction_date: Optional[datetime] = None

class TransactionUpdate(BaseModel):
    type: Optional[str] = None
    amount: Optional[float] = None
    category: Optional[str] = None
    description: Optional[str] = None
    notes: Optional[str] = None

class TransactionResponse(TransactionBase):
    id: int
    user_id: int
    transaction_date: datetime
    created_at: datetime
    balance_after: Optional[float]
    has_receipt: bool
    receipt_url: Optional[str]

    class Config:
        from_attributes = True

class VoiceTransactionRequest(BaseModel):
    audio_text: str
    language: str = "en"
