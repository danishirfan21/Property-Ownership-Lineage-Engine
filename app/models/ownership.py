"""
Ownership Model
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class OwnershipBase(BaseModel):
    """Base ownership attributes"""

    ownership_percentage: float = Field(default=100.0, ge=0, le=100)
    ownership_type: Optional[str] = Field(None, max_length=50)
    effective_start: datetime
    effective_end: Optional[datetime] = None
    is_active: bool = True


class Ownership(OwnershipBase):
    """Ownership with IDs"""

    ownership_id: str
    person_id: str
    property_id: str


class OwnershipResponse(Ownership):
    """Ownership API response"""

    person_name: Optional[str] = None
    property_address: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {datetime: lambda v: v.isoformat()}
