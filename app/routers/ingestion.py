"""
Ingestion Router
Endpoints for data ingestion
"""

from fastapi import APIRouter, HTTPException, Depends
from typing import Optional
from app.db.neo4j_driver import Neo4jDriver, get_db
from app.services.ingestion import IngestionService
from app.models.person import PersonCreate, PersonResponse
from app.models.property import PropertyCreate, PropertyResponse
from app.models.transaction import TransactionCreate, TransactionResponse
from app.models.document import DocumentCreate, DocumentResponse
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/ingest", tags=["Ingestion"])


@router.post("/person", status_code=201)
async def ingest_person(person: PersonCreate, db: Neo4jDriver = Depends(get_db)):
    """
    Ingest a new person

    Request Body:
    - first_name: First name (required)
    - last_name: Last name (required)
    - email: Email address (optional)
    - phone: Phone number (optional)
    - date_of_birth: Date of birth (optional)
    - tax_id: Tax ID (optional)
    """
    try:
        service = IngestionService(db)
        result = await service.ingest_person(person)
        return {
            "success": True,
            "message": "Person ingested successfully",
            "data": result,
        }

    except Exception as e:
        logger.error(f"Error ingesting person: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/property", status_code=201)
async def ingest_property(
    property_data: PropertyCreate, db: Neo4jDriver = Depends(get_db)
):
    """
    Ingest a new property

    Request Body:
    - address_line1: Street address (required)
    - address_line2: Address line 2 (optional)
    - city: City (required)
    - state: State (2-letter code, required)
    - zip_code: ZIP code (required)
    - parcel_id: Parcel ID (required, unique)
    - property_type: Type (RESIDENTIAL, COMMERCIAL, LAND, optional)
    - square_feet: Square footage (optional)
    - year_built: Year built (optional)
    - assessed_value: Assessed value (optional)
    """
    try:
        service = IngestionService(db)
        result = await service.ingest_property(property_data)
        return {
            "success": True,
            "message": "Property ingested successfully",
            "data": result,
        }

    except Exception as e:
        logger.error(f"Error ingesting property: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/transaction", status_code=201)
async def ingest_transaction(
    transaction: TransactionCreate, db: Neo4jDriver = Depends(get_db)
):
    """
    Ingest a new transaction with ownership transfer

    This endpoint handles the complete ownership transfer process:
    1. Creates transaction record
    2. Closes previous ownership (if exists)
    3. Creates new ownership record
    4. Links previous and new owners
    5. Creates event record

    Request Body:
    - transaction_type: Type (SALE, TRANSFER, INHERITANCE, GIFT, required)
    - transaction_date: Date of transaction (ISO format, required)
    - sale_price: Sale price (optional, null for non-sale transactions)
    - recording_date: Recording date (optional)
    - recording_number: Recording number (optional)
    - notes: Additional notes (optional)
    - property_id: Property ID (required)
    - buyer_id: Buyer person ID (required for ownership transfer)
    - seller_id: Seller person ID (optional, for tracking)
    """
    try:
        service = IngestionService(db)
        result = await service.ingest_transaction(transaction)
        return {
            "success": True,
            "message": "Transaction ingested successfully",
            "data": result,
        }

    except Exception as e:
        logger.error(f"Error ingesting transaction: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/document", status_code=201)
async def ingest_document(
    document: DocumentCreate,
    transaction_id: Optional[str] = None,
    db: Neo4jDriver = Depends(get_db),
):
    """
    Ingest a new document

    Request Body:
    - document_type: Type (DEED, TITLE, MORTGAGE, LIEN, RELEASE, required)
    - document_number: Document number (optional)
    - filing_date: Filing date (ISO format, required)
    - effective_date: Effective date (optional)
    - expiration_date: Expiration date (optional)
    - file_path: Path to file (optional)
    - hash: Document hash (optional)
    - notes: Additional notes (optional)

    Query Parameters:
    - transaction_id: Transaction to link document to (optional)
    """
    try:
        service = IngestionService(db)
        result = await service.ingest_document(document, transaction_id)
        return {
            "success": True,
            "message": "Document ingested successfully",
            "data": result,
        }

    except Exception as e:
        logger.error(f"Error ingesting document: {e}")
        raise HTTPException(status_code=500, detail=str(e))
