"""
Ingestion Service
Handles data ingestion and ownership transfers
"""

from typing import Dict, Any, Optional
from datetime import datetime
from app.db.neo4j_driver import Neo4jDriver
from app.models.person import PersonCreate
from app.models.property import PropertyCreate
from app.models.transaction import TransactionCreate
from app.models.document import DocumentCreate
import logging
import uuid

logger = logging.getLogger(__name__)


class IngestionService:
    """Service for data ingestion operations"""

    def __init__(self, db: Neo4jDriver):
        self.db = db

    def generate_id(self, prefix: str) -> str:
        """Generate unique ID with prefix"""
        return f"{prefix}-{str(uuid.uuid4())[:8].upper()}"

    async def ingest_person(self, person: PersonCreate) -> Dict[str, Any]:
        """
        Ingest a new person

        Args:
            person: PersonCreate object

        Returns:
            Created person data
        """
        person_id = self.generate_id("PER")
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
        RETURN p
        """

        try:
            records = await self.db.execute_write(
                query,
                {
                    "person_id": person_id,
                    "first_name": person.first_name,
                    "last_name": person.last_name,
                    "email": person.email,
                    "phone": person.phone,
                    "date_of_birth": person.date_of_birth,
                    "tax_id": person.tax_id,
                    "created_at": now,
                    "updated_at": now,
                },
            )

            if records and len(records) > 0:
                return dict(records[0]["p"])
            else:
                raise Exception("Failed to create person")

        except Exception as e:
            logger.error(f"Error ingesting person: {e}")
            raise

    async def ingest_property(self, property_data: PropertyCreate) -> Dict[str, Any]:
        """
        Ingest a new property

        Args:
            property_data: PropertyCreate object

        Returns:
            Created property data
        """
        property_id = self.generate_id("PROP")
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
        RETURN p
        """

        try:
            records = await self.db.execute_write(
                query,
                {
                    "property_id": property_id,
                    "address_line1": property_data.address_line1,
                    "address_line2": property_data.address_line2,
                    "city": property_data.city,
                    "state": property_data.state,
                    "zip_code": property_data.zip_code,
                    "parcel_id": property_data.parcel_id,
                    "property_type": property_data.property_type,
                    "square_feet": property_data.square_feet,
                    "year_built": property_data.year_built,
                    "assessed_value": property_data.assessed_value,
                    "created_at": now,
                    "updated_at": now,
                },
            )

            if records and len(records) > 0:
                return dict(records[0]["p"])
            else:
                raise Exception("Failed to create property")

        except Exception as e:
            logger.error(f"Error ingesting property: {e}")
            raise

    async def ingest_transaction(
        self, transaction: TransactionCreate
    ) -> Dict[str, Any]:
        """
        Ingest a new transaction with ownership transfer

        This handles:
        1. Create transaction node
        2. Close previous ownership (if exists)
        3. Create new ownership
        4. Link transaction to property
        5. Create PREVIOUS_OWNER chain
        6. Create event

        Args:
            transaction: TransactionCreate object

        Returns:
            Created transaction data
        """
        transaction_id = self.generate_id("TXN")
        ownership_id = self.generate_id("OWN")
        event_id = self.generate_id("EVT")
        now = datetime.utcnow()

        # Build transaction in Neo4j using multiple queries
        queries = []

        # 1. Create transaction node
        create_txn_query = """
        CREATE (txn:Transaction {
            transaction_id: $transaction_id,
            transaction_type: $transaction_type,
            transaction_date: $transaction_date,
            sale_price: $sale_price,
            recording_date: $recording_date,
            recording_number: $recording_number,
            notes: $notes,
            created_at: $created_at,
            updated_at: $updated_at
        })
        RETURN txn
        """
        queries.append(
            (
                create_txn_query,
                {
                    "transaction_id": transaction_id,
                    "transaction_type": transaction.transaction_type,
                    "transaction_date": transaction.transaction_date,
                    "sale_price": transaction.sale_price,
                    "recording_date": transaction.recording_date,
                    "recording_number": transaction.recording_number,
                    "notes": transaction.notes,
                    "created_at": now,
                    "updated_at": now,
                },
            )
        )

        # 2. Link transaction to property
        link_property_query = """
        MATCH (txn:Transaction {transaction_id: $transaction_id})
        MATCH (prop:Property {property_id: $property_id})
        CREATE (txn)-[:AFFECTS {
            impact_type: 'OWNERSHIP_CHANGE',
            created_at: $created_at
        }]->(prop)
        """
        queries.append(
            (
                link_property_query,
                {
                    "transaction_id": transaction_id,
                    "property_id": transaction.property_id,
                    "created_at": now,
                },
            )
        )

        # 3. Close previous ownership if buyer_id is provided
        if transaction.buyer_id:
            close_ownership_query = """
            MATCH (prop:Property {property_id: $property_id})
            MATCH (prev_owner:Person)-[old_owns:OWNS {is_active: true}]->(prop)
            SET old_owns.effective_end = $transaction_date,
                old_owns.is_active = false,
                old_owns.updated_at = $updated_at
            RETURN prev_owner.person_id as seller_id
            """
            queries.append(
                (
                    close_ownership_query,
                    {
                        "property_id": transaction.property_id,
                        "transaction_date": transaction.transaction_date,
                        "updated_at": now,
                    },
                )
            )

            # 4. Create new ownership
            create_ownership_query = """
            MATCH (buyer:Person {person_id: $buyer_id})
            MATCH (prop:Property {property_id: $property_id})
            CREATE (buyer)-[:OWNS {
                ownership_id: $ownership_id,
                ownership_percentage: 100.0,
                ownership_type: 'SOLE',
                effective_start: $transaction_date,
                effective_end: null,
                is_active: true,
                created_at: $created_at,
                updated_at: $updated_at
            }]->(prop)
            """
            queries.append(
                (
                    create_ownership_query,
                    {
                        "buyer_id": transaction.buyer_id,
                        "property_id": transaction.property_id,
                        "ownership_id": ownership_id,
                        "transaction_date": transaction.transaction_date,
                        "created_at": now,
                        "updated_at": now,
                    },
                )
            )

            # 5. Create PREVIOUS_OWNER link if seller exists
            if transaction.seller_id:
                previous_owner_query = """
                MATCH (buyer:Person {person_id: $buyer_id})
                MATCH (seller:Person {person_id: $seller_id})
                CREATE (buyer)-[:PREVIOUS_OWNER {
                    property_id: $property_id,
                    transition_date: $transaction_date,
                    created_at: $created_at
                }]->(seller)
                """
                queries.append(
                    (
                        previous_owner_query,
                        {
                            "buyer_id": transaction.buyer_id,
                            "seller_id": transaction.seller_id,
                            "property_id": transaction.property_id,
                            "transaction_date": transaction.transaction_date,
                            "created_at": now,
                        },
                    )
                )

            # 6. Create event
            create_event_query = """
            CREATE (evt:Event {
                event_id: $event_id,
                event_type: 'OWNERSHIP_TRANSFER',
                event_timestamp: $transaction_date,
                description: $description,
                metadata: $metadata,
                created_at: $created_at
            })
            WITH evt
            MATCH (txn:Transaction {transaction_id: $transaction_id})
            MATCH (prop:Property {property_id: $property_id})
            CREATE (evt)-[:TRIGGERED_BY {created_at: $created_at}]->(txn)
            CREATE (evt)-[:EVENT_AFFECTS {created_at: $created_at}]->(prop)
            """
            queries.append(
                (
                    create_event_query,
                    {
                        "event_id": event_id,
                        "transaction_date": transaction.transaction_date,
                        "description": f"Ownership transfer via {transaction.transaction_type}",
                        "metadata": {
                            "buyer": transaction.buyer_id,
                            "seller": transaction.seller_id,
                            "property": transaction.property_id,
                            "transaction": transaction_id,
                        },
                        "transaction_id": transaction_id,
                        "property_id": transaction.property_id,
                        "created_at": now,
                    },
                )
            )

        try:
            # Execute all queries in a transaction
            results = await self.db.execute_write_transaction(queries)

            return {
                "transaction_id": transaction_id,
                "ownership_id": ownership_id if transaction.buyer_id else None,
                "event_id": event_id if transaction.buyer_id else None,
                "message": "Transaction ingested successfully",
            }

        except Exception as e:
            logger.error(f"Error ingesting transaction: {e}")
            raise

    async def ingest_document(
        self, document: DocumentCreate, transaction_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Ingest a new document

        Args:
            document: DocumentCreate object
            transaction_id: Optional transaction to link to

        Returns:
            Created document data
        """
        document_id = self.generate_id("DOC")
        now = datetime.utcnow()

        query = """
        CREATE (doc:Document {
            document_id: $document_id,
            document_type: $document_type,
            document_number: $document_number,
            filing_date: $filing_date,
            effective_date: $effective_date,
            expiration_date: $expiration_date,
            file_path: $file_path,
            hash: $hash,
            notes: $notes,
            created_at: $created_at,
            updated_at: $updated_at
        })
        RETURN doc
        """

        try:
            records = await self.db.execute_write(
                query,
                {
                    "document_id": document_id,
                    "document_type": document.document_type,
                    "document_number": document.document_number,
                    "filing_date": document.filing_date,
                    "effective_date": document.effective_date,
                    "expiration_date": document.expiration_date,
                    "file_path": document.file_path,
                    "hash": document.hash,
                    "notes": document.notes,
                    "created_at": now,
                    "updated_at": now,
                },
            )

            # Link to transaction if provided
            if transaction_id:
                link_query = """
                MATCH (txn:Transaction {transaction_id: $transaction_id})
                MATCH (doc:Document {document_id: $document_id})
                CREATE (txn)-[:DOCUMENTED_BY {
                    document_role: 'PRIMARY',
                    created_at: $created_at
                }]->(doc)
                """
                await self.db.execute_write(
                    link_query,
                    {
                        "transaction_id": transaction_id,
                        "document_id": document_id,
                        "created_at": now,
                    },
                )

            if records and len(records) > 0:
                return dict(records[0]["doc"])
            else:
                raise Exception("Failed to create document")

        except Exception as e:
            logger.error(f"Error ingesting document: {e}")
            raise
