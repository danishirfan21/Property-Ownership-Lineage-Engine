"""
Document Model
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class DocumentBase(BaseModel):
    """Base document attributes"""

    document_type: str = Field(..., min_length=1, max_length=50)
    document_number: Optional[str] = Field(None, max_length=100)
    filing_date: datetime
    effective_date: Optional[datetime] = None
    expiration_date: Optional[datetime] = None
    file_path: Optional[str] = Field(None, max_length=500)
    hash: Optional[str] = Field(None, max_length=100)
    notes: Optional[str] = None


class DocumentCreate(DocumentBase):
    """Document creation request"""

    pass


class Document(DocumentBase):
    """Document with ID"""

    document_id: str


class DocumentResponse(Document):
    """Document API response"""

    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {datetime: lambda v: v.isoformat()}
