"""
Transaction Service
Handles transaction and event queries
"""

from typing import List, Optional, Dict, Any
from datetime import datetime
from app.db.neo4j_driver import Neo4jDriver
from app.models.lineage import TransactionDetail, EventDetail
import logging

logger = logging.getLogger(__name__)


class TransactionService:
    """Service for transaction operations"""

    def __init__(self, db: Neo4jDriver):
        self.db = db

    async def get_transactions_by_date_range(
        self, start_date: datetime, end_date: datetime, limit: int = 100
    ) -> List[TransactionDetail]:
        """
        Get transactions within date range

        Args:
            start_date: Start of date range
            end_date: End of date range
            limit: Maximum number of results

        Returns:
            List of TransactionDetail objects
        """
        query = """
        MATCH (txn:Transaction)
        WHERE txn.transaction_date >= $start_date
          AND txn.transaction_date <= $end_date
        OPTIONAL MATCH (txn)-[:AFFECTS]->(prop:Property)
        OPTIONAL MATCH (txn)-[:DOCUMENTED_BY]->(doc:Document)
        OPTIONAL MATCH (buyer:Person)-[buyer_owns:OWNS]->(prop)
        WHERE buyer_owns.effective_start = txn.transaction_date
        OPTIONAL MATCH (seller:Person)-[seller_owns:OWNS]->(prop)
        WHERE seller_owns.effective_end = txn.transaction_date
        WITH txn, prop, buyer, seller,
             collect(DISTINCT doc.document_type) as doc_types
        ORDER BY txn.transaction_date DESC
        LIMIT $limit
        RETURN
            txn.transaction_id as transaction_id,
            txn.transaction_type as transaction_type,
            txn.transaction_date as transaction_date,
            txn.sale_price as sale_price,
            txn.recording_number as recording_number,
            prop.address_line1 + ', ' + prop.city + ', ' + prop.state as property_address,
            buyer.first_name + ' ' + buyer.last_name as buyer_name,
            seller.first_name + ' ' + seller.last_name as seller_name,
            doc_types as documents
        """

        try:
            records = await self.db.execute_read(
                query,
                {
                    "start_date": start_date,
                    "end_date": end_date,
                    "limit": limit,
                },
            )

            return [
                TransactionDetail(
                    transaction_id=rec["transaction_id"],
                    transaction_type=rec["transaction_type"],
                    transaction_date=rec["transaction_date"],
                    sale_price=rec["sale_price"],
                    recording_number=rec["recording_number"],
                    property_address=rec["property_address"],
                    buyer_name=rec["buyer_name"],
                    seller_name=rec["seller_name"],
                    documents=rec["documents"] or [],
                )
                for rec in records
            ]

        except Exception as e:
            logger.error(f"Error getting transactions by date range: {e}")
            raise

    async def get_transactions_by_property(
        self, property_id: str
    ) -> List[TransactionDetail]:
        """
        Get all transactions for a property

        Args:
            property_id: Property identifier

        Returns:
            List of TransactionDetail objects
        """
        query = """
        MATCH (prop:Property {property_id: $property_id})
        MATCH (txn:Transaction)-[:AFFECTS]->(prop)
        OPTIONAL MATCH (txn)-[:DOCUMENTED_BY]->(doc:Document)
        OPTIONAL MATCH (buyer:Person)-[buyer_owns:OWNS]->(prop)
        WHERE buyer_owns.effective_start = txn.transaction_date
        OPTIONAL MATCH (seller:Person)-[seller_owns:OWNS]->(prop)
        WHERE seller_owns.effective_end = txn.transaction_date
        WITH txn, prop, buyer, seller,
             collect(DISTINCT doc.document_type) as doc_types
        ORDER BY txn.transaction_date DESC
        RETURN
            txn.transaction_id as transaction_id,
            txn.transaction_type as transaction_type,
            txn.transaction_date as transaction_date,
            txn.sale_price as sale_price,
            txn.recording_number as recording_number,
            prop.address_line1 + ', ' + prop.city + ', ' + prop.state as property_address,
            buyer.first_name + ' ' + buyer.last_name as buyer_name,
            seller.first_name + ' ' + seller.last_name as seller_name,
            doc_types as documents
        """

        try:
            records = await self.db.execute_read(query, {"property_id": property_id})

            return [
                TransactionDetail(
                    transaction_id=rec["transaction_id"],
                    transaction_type=rec["transaction_type"],
                    transaction_date=rec["transaction_date"],
                    sale_price=rec["sale_price"],
                    recording_number=rec["recording_number"],
                    property_address=rec["property_address"],
                    buyer_name=rec["buyer_name"],
                    seller_name=rec["seller_name"],
                    documents=rec["documents"] or [],
                )
                for rec in records
            ]

        except Exception as e:
            logger.error(f"Error getting transactions by property: {e}")
            raise

    async def get_events_by_property(self, property_id: str) -> List[EventDetail]:
        """
        Get event timeline for a property

        Args:
            property_id: Property identifier

        Returns:
            List of EventDetail objects
        """
        query = """
        MATCH (prop:Property {property_id: $property_id})
        MATCH (evt:Event)-[:EVENT_AFFECTS]->(prop)
        OPTIONAL MATCH (evt)-[:TRIGGERED_BY]->(txn:Transaction)
        ORDER BY evt.event_timestamp DESC
        RETURN
            evt.event_id as event_id,
            evt.event_type as event_type,
            evt.event_timestamp as event_timestamp,
            evt.description as description,
            evt.metadata as metadata,
            prop.property_id as property_id,
            txn.transaction_id as transaction_id
        """

        try:
            records = await self.db.execute_read(query, {"property_id": property_id})

            return [
                EventDetail(
                    event_id=rec["event_id"],
                    event_type=rec["event_type"],
                    event_timestamp=rec["event_timestamp"],
                    description=rec["description"],
                    metadata=rec["metadata"],
                    property_id=rec["property_id"],
                    transaction_id=rec["transaction_id"],
                )
                for rec in records
            ]

        except Exception as e:
            logger.error(f"Error getting events by property: {e}")
            raise

    async def get_events_by_date_range(
        self, start_date: datetime, end_date: datetime, limit: int = 100
    ) -> List[EventDetail]:
        """
        Get events within date range

        Args:
            start_date: Start of date range
            end_date: End of date range
            limit: Maximum number of results

        Returns:
            List of EventDetail objects
        """
        query = """
        MATCH (evt:Event)
        WHERE evt.event_timestamp >= $start_date
          AND evt.event_timestamp <= $end_date
        OPTIONAL MATCH (evt)-[:EVENT_AFFECTS]->(prop:Property)
        OPTIONAL MATCH (evt)-[:TRIGGERED_BY]->(txn:Transaction)
        ORDER BY evt.event_timestamp DESC
        LIMIT $limit
        RETURN
            evt.event_id as event_id,
            evt.event_type as event_type,
            evt.event_timestamp as event_timestamp,
            evt.description as description,
            evt.metadata as metadata,
            prop.property_id as property_id,
            txn.transaction_id as transaction_id
        """

        try:
            records = await self.db.execute_read(
                query,
                {
                    "start_date": start_date,
                    "end_date": end_date,
                    "limit": limit,
                },
            )

            return [
                EventDetail(
                    event_id=rec["event_id"],
                    event_type=rec["event_type"],
                    event_timestamp=rec["event_timestamp"],
                    description=rec["description"],
                    metadata=rec["metadata"],
                    property_id=rec["property_id"],
                    transaction_id=rec["transaction_id"],
                )
                for rec in records
            ]

        except Exception as e:
            logger.error(f"Error getting events by date range: {e}")
            raise
