"""
Property Model
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class PropertyBase(BaseModel):
    """Base property attributes"""

    address_line1: str = Field(..., min_length=1, max_length=200)
    address_line2: Optional[str] = Field(None, max_length=200)
    city: str = Field(..., min_length=1, max_length=100)
    state: str = Field(..., min_length=2, max_length=2)
    zip_code: str = Field(..., min_length=5, max_length=10)
    parcel_id: str = Field(..., min_length=1, max_length=50)
    property_type: Optional[str] = Field(None, max_length=50)
    square_feet: Optional[int] = Field(None, gt=0)
    year_built: Optional[int] = Field(None, ge=1800, le=2100)
    assessed_value: Optional[float] = Field(None, ge=0)


class PropertyCreate(PropertyBase):
    """Property creation request"""

    pass


class Property(PropertyBase):
    """Property with ID"""

    property_id: str


class PropertyResponse(Property):
    """Property API response"""

    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {datetime: lambda v: v.isoformat()}
