"""
CSV/JSON Ingestion Pipeline
Batch ingestion of property ownership data from CSV or JSON files
"""

import asyncio
import pandas as pd
import json
import logging
import sys
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any
import uuid

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from app.db.neo4j_driver import Neo4jDriver
from app.config import settings

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


class DataIngestionPipeline:
    """Pipeline for ingesting data from CSV/JSON files"""

    def __init__(self, db: Neo4jDriver):
        self.db = db
        self.stats = {
            "persons": 0,
            "properties": 0,
            "transactions": 0,
            "documents": 0,
            "ownerships": 0,
            "errors": 0,
        }

    def generate_id(self, prefix: str) -> str:
        """Generate unique ID"""
        return f"{prefix}-{str(uuid.uuid4())[:8].upper()}"

    async def validate_person(self, person: Dict[str, Any]) -> bool:
        """Validate person data"""
        required = ["first_name", "last_name"]
        for field in required:
            if not person.get(field):
                logger.error(f"Missing required field: {field}")
                return False
        return True

    async def validate_property(self, property_data: Dict[str, Any]) -> bool:
        """Validate property data"""
        required = ["address_line1", "city", "state", "zip_code", "parcel_id"]
        for field in required:
            if not property_data.get(field):
                logger.error(f"Missing required field: {field}")
                return False
        return True

    async def deduplicate_person(self, person: Dict[str, Any]) -> str:
        """Check if person exists, return ID if found"""
        query = """
        MATCH (p:Person)
        WHERE p.first_name = $first_name
          AND p.last_name = $last_name
          AND p.email = $email
        RETURN p.person_id as person_id
        LIMIT 1
        """

        try:
            records = await self.db.execute_read(
                query,
                {
                    "first_name": person["first_name"],
                    "last_name": person["last_name"],
                    "email": person.get("email"),
                },
            )

            if records and len(records) > 0:
                return records[0]["person_id"]
            return None

        except Exception as e:
            logger.error(f"Error checking person duplication: {e}")
            return None

    async def deduplicate_property(self, property_data: Dict[str, Any]) -> str:
        """Check if property exists by parcel_id"""
        query = """
        MATCH (p:Property {parcel_id: $parcel_id})
        RETURN p.property_id as property_id
        LIMIT 1
        """

        try:
            records = await self.db.execute_read(
                query, {"parcel_id": property_data["parcel_id"]}
            )

            if records and len(records) > 0:
                return records[0]["property_id"]
            return None

        except Exception as e:
            logger.error(f"Error checking property duplication: {e}")
            return None

    async def ingest_person(self, person: Dict[str, Any]) -> str:
        """Ingest person, return person_id"""
        if not await self.validate_person(person):
            self.stats["errors"] += 1
            return None

        # Check for duplicates
        existing_id = await self.deduplicate_person(person)
        if existing_id:
            logger.info(
                f"Person already exists: {person['first_name']} {person['last_name']}"
            )
            return existing_id

        person_id = person.get("person_id") or self.generate_id("PER")
        now = datetime.utcnow()

        query = """
        CREATE (p:Person {
            person_id: $person_id,
            first_name: $first_name,
            last_name: $last_name,
            email: $email,
            phone: $phone,
            date_of_birth: $date_of_birth,
            tax_id: $tax_id,
            created_at: $created_at,
            updated_at: $updated_at
        })
        RETURN p.person_id as person_id
        """

        try:
            # Convert date_of_birth string to date if needed
            dob = person.get("date_of_birth")
            if dob and isinstance(dob, str):
                dob = datetime.fromisoformat(dob).date()

            records = await self.db.execute_write(
                query,
                {
                    "person_id": person_id,
                    "first_name": person["first_name"],
                    "last_name": person["last_name"],
                    "email": person.get("email"),
                    "phone": person.get("phone"),
                    "date_of_birth": dob,
                    "tax_id": person.get("tax_id"),
                    "created_at": now,
                    "updated_at": now,
                },
            )

            self.stats["persons"] += 1
            logger.info(f"Created person: {person_id}")
            return person_id

        except Exception as e:
            logger.error(f"Error ingesting person: {e}")
            self.stats["errors"] += 1
            return None

    async def ingest_property(self, property_data: Dict[str, Any]) -> str:
        """Ingest property, return property_id"""
        if not await self.validate_property(property_data):
            self.stats["errors"] += 1
            return None

        # Check for duplicates
        existing_id = await self.deduplicate_property(property_data)
        if existing_id:
            logger.info(f"Property already exists: {property_data['parcel_id']}")
            return existing_id

        property_id = property_data.get("property_id") or self.generate_id("PROP")
        now = datetime.utcnow()

        query = """
        CREATE (p:Property {
            property_id: $property_id,
            address_line1: $address_line1,
            address_line2: $address_line2,
            city: $city,
            state: $state,
            zip_code: $zip_code,
            parcel_id: $parcel_id,
            property_type: $property_type,
            square_feet: $square_feet,
            year_built: $year_built,
            assessed_value: $assessed_value,
            created_at: $created_at,
            updated_at: $updated_at
        })
        RETURN p.property_id as property_id
        """

        try:
            records = await self.db.execute_write(
                query,
                {
                    "property_id": property_id,
                    "address_line1": property_data["address_line1"],
                    "address_line2": property_data.get("address_line2"),
                    "city": property_data["city"],
                    "state": property_data["state"],
                    "zip_code": property_data["zip_code"],
                    "parcel_id": property_data["parcel_id"],
                    "property_type": property_data.get("property_type"),
                    "square_feet": property_data.get("square_feet"),
                    "year_built": property_data.get("year_built"),
                    "assessed_value": property_data.get("assessed_value"),
                    "created_at": now,
                    "updated_at": now,
                },
            )

            self.stats["properties"] += 1
            logger.info(f"Created property: {property_id}")
            return property_id

        except Exception as e:
            logger.error(f"Error ingesting property: {e}")
            self.stats["errors"] += 1
            return None

    async def ingest_from_csv(
        self, persons_file: str, properties_file: str, transactions_file: str = None
    ):
        """
        Ingest data from CSV files

        Args:
            persons_file: Path to persons CSV
            properties_file: Path to properties CSV
            transactions_file: Path to transactions CSV (optional)
        """
        logger.info("Starting CSV ingestion...")

        # Ingest persons
        logger.info(f"Reading persons from {persons_file}")
        persons_df = pd.read_csv(persons_file)

        for _, row in persons_df.iterrows():
            person_data = row.to_dict()
            # Remove NaN values
            person_data = {k: v for k, v in person_data.items() if pd.notna(v)}
            await self.ingest_person(person_data)

        # Ingest properties
        logger.info(f"Reading properties from {properties_file}")
        properties_df = pd.read_csv(properties_file)

        for _, row in properties_df.iterrows():
            property_data = row.to_dict()
            property_data = {k: v for k, v in property_data.items() if pd.notna(v)}
            await self.ingest_property(property_data)

        # Ingest transactions if provided
        if transactions_file:
            logger.info(f"Reading transactions from {transactions_file}")
            # Transaction ingestion would go here
            pass

        logger.info("CSV ingestion complete")
        self.print_stats()

    async def ingest_from_json(self, json_file: str):
        """
        Ingest data from JSON file

        Expected JSON format:
        {
            "persons": [...],
            "properties": [...],
            "transactions": [...]
        }
        """
        logger.info(f"Reading JSON from {json_file}")

        with open(json_file, "r") as f:
            data = json.load(f)

        # Ingest persons
        if "persons" in data:
            logger.info(f"Ingesting {len(data['persons'])} persons")
            for person in data["persons"]:
                await self.ingest_person(person)

        # Ingest properties
        if "properties" in data:
            logger.info(f"Ingesting {len(data['properties'])} properties")
            for property_data in data["properties"]:
                await self.ingest_property(property_data)

        # Ingest transactions
        if "transactions" in data:
            logger.info(f"Ingesting {len(data['transactions'])} transactions")
            # Transaction ingestion would go here
            pass

        logger.info("JSON ingestion complete")
        self.print_stats()

    def print_stats(self):
        """Print ingestion statistics"""
        logger.info("=" * 50)
        logger.info("INGESTION STATISTICS")
        logger.info("=" * 50)
        logger.info(f"Persons created:      {self.stats['persons']}")
        logger.info(f"Properties created:   {self.stats['properties']}")
        logger.info(f"Transactions created: {self.stats['transactions']}")
        logger.info(f"Documents created:    {self.stats['documents']}")
        logger.info(f"Ownerships created:   {self.stats['ownerships']}")
        logger.info(f"Errors:               {self.stats['errors']}")
        logger.info("=" * 50)


async def main():
    """Main ingestion entry point"""
    db = Neo4jDriver()

    try:
        await db.connect()
        logger.info("Connected to Neo4j")

        pipeline = DataIngestionPipeline(db)

        # Example: Ingest from CSV files
        # await pipeline.ingest_from_csv(
        #     persons_file="data/persons.csv",
        #     properties_file="data/properties.csv",
        #     transactions_file="data/transactions.csv"
        # )

        # Example: Ingest from JSON file
        # await pipeline.ingest_from_json("data/sample_data.json")

        logger.info(
            "Pipeline ready. Call ingest_from_csv() or ingest_from_json() with your data files."
        )

    except Exception as e:
        logger.error(f"Ingestion failed: {e}")
    finally:
        await db.close()


if __name__ == "__main__":
    asyncio.run(main())
