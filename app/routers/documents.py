"""
Documents Router
Endpoints for document queries
"""

from fastapi import APIRouter, HTTPException, Depends
from typing import List
from app.db.neo4j_driver import Neo4jDriver, get_db
from app.services.documents import DocumentService
from app.models.lineage import DocumentDetail
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/documents", tags=["Documents"])


@router.get("/property/{property_id}", response_model=List[DocumentDetail])
async def get_documents_by_property(
    property_id: str, db: Neo4jDriver = Depends(get_db)
):
    """
    Get all documents related to a property

    Returns:
    - Deeds
    - Titles
    - Mortgages
    - Liens
    - Other legal documents

    Each document includes:
    - Document details
    - Filing information
    - Linked transaction
    """
    try:
        service = DocumentService(db)
        documents = await service.get_documents_by_property(property_id)
        return documents

    except Exception as e:
        logger.error(f"Error in get_documents_by_property: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{document_id}", response_model=DocumentDetail)
async def get_document_by_id(document_id: str, db: Neo4jDriver = Depends(get_db)):
    """
    Get a specific document by ID

    Returns complete document information including:
    - Document metadata
    - File path
    - Linked transaction
    """
    try:
        service = DocumentService(db)
        document = await service.get_document_by_id(document_id)

        if not document:
            raise HTTPException(
                status_code=404, detail=f"Document {document_id} not found"
            )

        return document

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in get_document_by_id: {e}")
        raise HTTPException(status_code=500, detail=str(e))
