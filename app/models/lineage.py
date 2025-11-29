"""
Lineage Response Models
"""

from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime


class OwnershipHistory(BaseModel):
    """Single ownership record in history"""

    person_id: str
    owner_name: str
    email: Optional[str] = None
    ownership_id: str
    effective_start: datetime
    effective_end: Optional[datetime] = None
    is_active: bool
    ownership_percentage: float
    ownership_type: Optional[str] = None
    days_owned: Optional[int] = None
    transaction_type: Optional[str] = None
    sale_price: Optional[float] = None

    class Config:
        json_encoders = {datetime: lambda v: v.isoformat()}


class PropertyLineage(BaseModel):
    """Complete lineage for a property"""

    property_id: str
    address: str
    city: str
    state: str
    property_type: Optional[str] = None
    assessed_value: Optional[float] = None
    current_owner: Optional[OwnershipHistory] = None
    ownership_history: List[OwnershipHistory]
    total_owners: int
    ownership_chain: List[str]

    class Config:
        json_encoders = {datetime: lambda v: v.isoformat()}


class PropertySummary(BaseModel):
    """Summary of a property"""

    property_id: str
    address: str
    city: str
    state: str
    property_type: Optional[str] = None
    assessed_value: Optional[float] = None
    ownership_percentage: float
    owned_since: datetime
    is_active: bool

    class Config:
        json_encoders = {datetime: lambda v: v.isoformat()}


class PersonPortfolio(BaseModel):
    """Person's property portfolio"""

    person_id: str
    owner_name: str
    email: Optional[str] = None
    active_properties: List[PropertySummary]
    historical_properties: List[PropertySummary]
    total_properties: int
    active_count: int
    historical_count: int
    total_value: float
    states_invested: List[str]

    class Config:
        json_encoders = {datetime: lambda v: v.isoformat()}


class TransactionDetail(BaseModel):
    """Transaction details"""

    transaction_id: str
    transaction_type: str
    transaction_date: datetime
    sale_price: Optional[float] = None
    recording_number: Optional[str] = None
    property_address: Optional[str] = None
    buyer_name: Optional[str] = None
    seller_name: Optional[str] = None
    documents: List[str]

    class Config:
        json_encoders = {datetime: lambda v: v.isoformat()}


class DocumentDetail(BaseModel):
    """Document details"""

    document_id: str
    document_type: str
    document_number: Optional[str] = None
    filing_date: datetime
    effective_date: Optional[datetime] = None
    file_path: Optional[str] = None
    transaction_id: Optional[str] = None
    transaction_type: Optional[str] = None

    class Config:
        json_encoders = {datetime: lambda v: v.isoformat()}


class EventDetail(BaseModel):
    """Event details"""

    event_id: str
    event_type: str
    event_timestamp: datetime
    description: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None
    property_id: Optional[str] = None
    transaction_id: Optional[str] = None

    class Config:
        json_encoders = {datetime: lambda v: v.isoformat()}


class LineageResponse(BaseModel):
    """Generic lineage response wrapper"""

    success: bool
    data: Optional[Any] = None
    message: Optional[str] = None
    error: Optional[str] = None
