"""
Lineage Router
Endpoints for ownership lineage queries
"""

from fastapi import APIRouter, HTTPException, Depends, Query
from typing import Optional
from datetime import datetime
from app.db.neo4j_driver import Neo4jDriver, get_db
from app.services.lineage import LineageService
from app.models.lineage import PropertyLineage, PersonPortfolio
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/lineage", tags=["Lineage"])


@router.get("/property/{property_id}", response_model=PropertyLineage)
async def get_property_lineage(
    property_id: str, db: Neo4jDriver = Depends(get_db)
):
    """
    Get complete ownership lineage for a property

    Returns:
    - Current owner
    - Complete ownership history
    - Ownership chain
    - Transaction details
    """
    try:
        service = LineageService(db)
        lineage = await service.get_property_lineage(property_id)

        if not lineage:
            raise HTTPException(
                status_code=404, detail=f"Property {property_id} not found"
            )

        return lineage

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in get_property_lineage: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/person/{person_id}", response_model=PersonPortfolio)
async def get_person_portfolio(person_id: str, db: Neo4jDriver = Depends(get_db)):
    """
    Get all properties owned by a person (current and historical)

    Returns:
    - Active properties
    - Historical properties
    - Portfolio statistics
    - Total value
    """
    try:
        service = LineageService(db)
        portfolio = await service.get_person_portfolio(person_id)

        if not portfolio:
            raise HTTPException(
                status_code=404, detail=f"Person {person_id} not found"
            )

        return portfolio

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in get_person_portfolio: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/ownership/at-date")
async def get_ownership_at_date(
    property_id: str = Query(..., description="Property ID"),
    query_date: datetime = Query(..., description="Date to query (ISO format)"),
    db: Neo4jDriver = Depends(get_db),
):
    """
    Find who owned a property at a specific date

    Query Parameters:
    - property_id: Property identifier
    - query_date: Date to query (ISO 8601 format)

    Example: /lineage/ownership/at-date?property_id=PROP-001&query_date=2023-01-15T00:00:00Z
    """
    try:
        service = LineageService(db)
        ownership = await service.get_ownership_at_date(property_id, query_date)

        if not ownership:
            raise HTTPException(
                status_code=404,
                detail=f"No ownership found for property {property_id} at {query_date}",
            )

        return {
            "property_id": property_id,
            "query_date": query_date,
            "ownership": ownership,
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in get_ownership_at_date: {e}")
        raise HTTPException(status_code=500, detail=str(e))
