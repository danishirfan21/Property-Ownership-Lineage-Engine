"""
Transactions Router
Endpoints for transaction and event queries
"""

from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List
from datetime import datetime
from app.db.neo4j_driver import Neo4jDriver, get_db
from app.services.transactions import TransactionService
from app.models.lineage import TransactionDetail, EventDetail
from app.config import settings
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.get("/range", response_model=List[TransactionDetail])
async def get_transactions_by_date_range(
    start: datetime = Query(..., description="Start date (ISO format)"),
    end: datetime = Query(..., description="End date (ISO format)"),
    limit: int = Query(
        default=settings.DEFAULT_QUERY_LIMIT,
        le=settings.MAX_QUERY_LIMIT,
        description="Maximum number of results",
    ),
    db: Neo4jDriver = Depends(get_db),
):
    """
    Get transactions within a date range

    Query Parameters:
    - start: Start date (ISO 8601 format)
    - end: End date (ISO 8601 format)
    - limit: Maximum results (default: 100, max: 1000)

    Example: /transactions/range?start=2024-01-01T00:00:00Z&end=2024-12-31T23:59:59Z
    """
    try:
        service = TransactionService(db)
        transactions = await service.get_transactions_by_date_range(start, end, limit)
        return transactions

    except Exception as e:
        logger.error(f"Error in get_transactions_by_date_range: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/property/{property_id}", response_model=List[TransactionDetail])
async def get_transactions_by_property(
    property_id: str, db: Neo4jDriver = Depends(get_db)
):
    """
    Get all transactions for a specific property

    Returns transaction history including:
    - Transaction details
    - Buyer and seller information
    - Linked documents
    """
    try:
        service = TransactionService(db)
        transactions = await service.get_transactions_by_property(property_id)
        return transactions

    except Exception as e:
        logger.error(f"Error in get_transactions_by_property: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/events/property/{property_id}", response_model=List[EventDetail])
async def get_events_by_property(property_id: str, db: Neo4jDriver = Depends(get_db)):
    """
    Get event timeline for a specific property

    Returns chronological list of events:
    - Ownership transfers
    - Lien filings
    - Lien releases
    - Other property events
    """
    try:
        service = TransactionService(db)
        events = await service.get_events_by_property(property_id)
        return events

    except Exception as e:
        logger.error(f"Error in get_events_by_property: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/events/range", response_model=List[EventDetail])
async def get_events_by_date_range(
    start: datetime = Query(..., description="Start date (ISO format)"),
    end: datetime = Query(..., description="End date (ISO format)"),
    limit: int = Query(
        default=settings.DEFAULT_QUERY_LIMIT,
        le=settings.MAX_QUERY_LIMIT,
        description="Maximum number of results",
    ),
    db: Neo4jDriver = Depends(get_db),
):
    """
    Get events within a date range

    Query Parameters:
    - start: Start date (ISO 8601 format)
    - end: End date (ISO 8601 format)
    - limit: Maximum results (default: 100, max: 1000)

    Example: /transactions/events/range?start=2024-01-01T00:00:00Z&end=2024-12-31T23:59:59Z
    """
    try:
        service = TransactionService(db)
        events = await service.get_events_by_date_range(start, end, limit)
        return events

    except Exception as e:
        logger.error(f"Error in get_events_by_date_range: {e}")
        raise HTTPException(status_code=500, detail=str(e))
