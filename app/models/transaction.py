"""
Transaction Model
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class TransactionBase(BaseModel):
    """Base transaction attributes"""

    transaction_type: str = Field(..., min_length=1, max_length=50)
    transaction_date: datetime
    sale_price: Optional[float] = Field(None, ge=0)
    recording_date: Optional[datetime] = None
    recording_number: Optional[str] = Field(None, max_length=100)
    notes: Optional[str] = None
    property_id: str
    buyer_id: Optional[str] = None
    seller_id: Optional[str] = None


class TransactionCreate(TransactionBase):
    """Transaction creation request"""

    pass


class Transaction(TransactionBase):
    """Transaction with ID"""

    transaction_id: str


class TransactionResponse(Transaction):
    """Transaction API response"""

    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {datetime: lambda v: v.isoformat()}
