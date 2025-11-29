"""
Lineage Service
Handles property ownership lineage queries
"""

from typing import Optional, Dict, Any, List
from datetime import datetime
from app.db.neo4j_driver import Neo4jDriver
from app.models.lineage import (
    PropertyLineage,
    PersonPortfolio,
    OwnershipHistory,
    PropertySummary,
)
import logging

logger = logging.getLogger(__name__)


class LineageService:
    """Service for ownership lineage operations"""

    def __init__(self, db: Neo4jDriver):
        self.db = db

    async def get_property_lineage(self, property_id: str) -> Optional[PropertyLineage]:
        """
        Get complete ownership lineage for a property

        Args:
            property_id: Property identifier

        Returns:
            PropertyLineage object or None
        """
        query = """
        MATCH (prop:Property {property_id: $property_id})
        OPTIONAL MATCH (person:Person)-[owns:OWNS]->(prop)
        OPTIONAL MATCH (txn:Transaction)-[:AFFECTS]->(prop)
        WHERE txn.transaction_date = owns.effective_start
        WITH prop, person, owns, txn
        ORDER BY owns.effective_start DESC
        RETURN
            prop.property_id as property_id,
            prop.address_line1 as address,
            prop.city as city,
            prop.state as state,
            prop.property_type as property_type,
            prop.assessed_value as assessed_value,
            collect({
                person_id: person.person_id,
                owner_name: person.first_name + ' ' + person.last_name,
                email: person.email,
                ownership_id: owns.ownership_id,
                effective_start: owns.effective_start,
                effective_end: owns.effective_end,
                is_active: owns.is_active,
                ownership_percentage: owns.ownership_percentage,
                ownership_type: owns.ownership_type,
                transaction_type: txn.transaction_type,
                sale_price: txn.sale_price,
                days_owned: CASE
                    WHEN owns.is_active THEN duration.between(owns.effective_start, datetime()).days
                    ELSE duration.between(owns.effective_start, owns.effective_end).days
                END
            }) as ownership_records
        """

        try:
            records = await self.db.execute_read(query, {"property_id": property_id})

            if not records or len(records) == 0:
                return None

            record = records[0]

            # Filter out null ownership records
            ownership_records = [
                rec for rec in record["ownership_records"] if rec["person_id"] is not None
            ]

            if not ownership_records:
                # Property exists but has no ownership records
                return PropertyLineage(
                    property_id=record["property_id"],
                    address=record["address"],
                    city=record["city"],
                    state=record["state"],
                    property_type=record["property_type"],
                    assessed_value=record["assessed_value"],
                    current_owner=None,
                    ownership_history=[],
                    total_owners=0,
                    ownership_chain=[],
                )

            # Parse ownership records
            ownership_history = [
                OwnershipHistory(
                    person_id=rec["person_id"],
                    owner_name=rec["owner_name"],
                    email=rec["email"],
                    ownership_id=rec["ownership_id"],
                    effective_start=rec["effective_start"],
                    effective_end=rec["effective_end"],
                    is_active=rec["is_active"],
                    ownership_percentage=rec["ownership_percentage"],
                    ownership_type=rec["ownership_type"],
                    days_owned=rec["days_owned"],
                    transaction_type=rec["transaction_type"],
                    sale_price=rec["sale_price"],
                )
                for rec in ownership_records
            ]

            # Find current owner
            current_owner = next((o for o in ownership_history if o.is_active), None)

            # Build ownership chain
            ownership_chain = [o.owner_name for o in ownership_history]

            return PropertyLineage(
                property_id=record["property_id"],
                address=record["address"],
                city=record["city"],
                state=record["state"],
                property_type=record["property_type"],
                assessed_value=record["assessed_value"],
                current_owner=current_owner,
                ownership_history=ownership_history,
                total_owners=len(ownership_history),
                ownership_chain=ownership_chain,
            )

        except Exception as e:
            logger.error(f"Error getting property lineage: {e}")
            raise

    async def get_person_portfolio(self, person_id: str) -> Optional[PersonPortfolio]:
        """
        Get all properties owned by a person (current and historical)

        Args:
            person_id: Person identifier

        Returns:
            PersonPortfolio object or None
        """
        query = """
        MATCH (person:Person {person_id: $person_id})
        OPTIONAL MATCH (person)-[owns:OWNS]->(prop:Property)
        WITH person,
             collect({
                 property_id: prop.property_id,
                 address: prop.address_line1,
                 city: prop.city,
                 state: prop.state,
                 property_type: prop.property_type,
                 assessed_value: prop.assessed_value,
                 ownership_percentage: owns.ownership_percentage,
                 owned_since: owns.effective_start,
                 is_active: owns.is_active
             }) as properties,
             collect(DISTINCT prop.state) as states
        RETURN
            person.person_id as person_id,
            person.first_name + ' ' + person.last_name as owner_name,
            person.email as email,
            properties,
            states
        """

        try:
            records = await self.db.execute_read(query, {"person_id": person_id})

            if not records or len(records) == 0:
                return None

            record = records[0]

            # Filter out null properties
            all_properties = [p for p in record["properties"] if p["property_id"] is not None]

            # Separate active and historical
            active_props = [
                PropertySummary(**p) for p in all_properties if p["is_active"]
            ]
            historical_props = [
                PropertySummary(**p) for p in all_properties if not p["is_active"]
            ]

            # Calculate total value (only active properties)
            total_value = sum(
                (p.assessed_value or 0) * p.ownership_percentage / 100
                for p in active_props
            )

            # Filter out null states
            states = [s for s in record["states"] if s is not None]

            return PersonPortfolio(
                person_id=record["person_id"],
                owner_name=record["owner_name"],
                email=record["email"],
                active_properties=active_props,
                historical_properties=historical_props,
                total_properties=len(all_properties),
                active_count=len(active_props),
                historical_count=len(historical_props),
                total_value=total_value,
                states_invested=states,
            )

        except Exception as e:
            logger.error(f"Error getting person portfolio: {e}")
            raise

    async def get_ownership_at_date(
        self, property_id: str, query_date: datetime
    ) -> Optional[Dict[str, Any]]:
        """
        Find who owned a property at a specific date

        Args:
            property_id: Property identifier
            query_date: Date to query

        Returns:
            Ownership information or None
        """
        query = """
        MATCH (prop:Property {property_id: $property_id})
        MATCH (person:Person)-[owns:OWNS]->(prop)
        WHERE owns.effective_start <= $query_date
          AND (owns.effective_end IS NULL OR owns.effective_end > $query_date)
        RETURN
            person.person_id as person_id,
            person.first_name + ' ' + person.last_name as owner_name,
            person.email as email,
            owns.effective_start as owned_since,
            owns.ownership_percentage as percentage,
            owns.ownership_type as type
        """

        try:
            records = await self.db.execute_read(
                query, {"property_id": property_id, "query_date": query_date}
            )

            if not records or len(records) == 0:
                return None

            return records[0]

        except Exception as e:
            logger.error(f"Error querying ownership at date: {e}")
            raise
