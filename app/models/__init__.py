"""
Pydantic Models for API Request/Response validation
"""

from .person import Person, PersonCreate, PersonResponse
from .property import Property, PropertyCreate, PropertyResponse
from .transaction import Transaction, TransactionCreate, TransactionResponse
from .document import Document, DocumentCreate, DocumentResponse
from .ownership import Ownership, OwnershipResponse
from .lineage import LineageResponse, OwnershipHistory, PropertyLineage, PersonPortfolio

__all__ = [
    "Person",
    "PersonCreate",
    "PersonResponse",
    "Property",
    "PropertyCreate",
    "PropertyResponse",
    "Transaction",
    "TransactionCreate",
    "TransactionResponse",
    "Document",
    "DocumentCreate",
    "DocumentResponse",
    "Ownership",
    "OwnershipResponse",
    "LineageResponse",
    "OwnershipHistory",
    "PropertyLineage",
    "PersonPortfolio",
]
