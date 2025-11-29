"""
Person Model
"""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import date, datetime


class PersonBase(BaseModel):
    """Base person attributes"""

    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, max_length=20)
    date_of_birth: Optional[date] = None
    tax_id: Optional[str] = Field(None, max_length=20)


class PersonCreate(PersonBase):
    """Person creation request"""

    pass


class Person(PersonBase):
    """Person with ID"""

    person_id: str


class PersonResponse(Person):
    """Person API response"""

    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {datetime: lambda v: v.isoformat(), date: lambda v: v.isoformat()}
