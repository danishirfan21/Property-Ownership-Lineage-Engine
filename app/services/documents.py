"""
Document Service
Handles document queries
"""

from typing import List, Optional
from app.db.neo4j_driver import Neo4jDriver
from app.models.lineage import DocumentDetail
import logging

logger = logging.getLogger(__name__)


class DocumentService:
    """Service for document operations"""

    def __init__(self, db: Neo4jDriver):
        self.db = db

    async def get_documents_by_property(
        self, property_id: str
    ) -> List[DocumentDetail]:
        """
        Get all documents related to a property

        Args:
            property_id: Property identifier

        Returns:
            List of DocumentDetail objects
        """
        query = """
        MATCH (prop:Property {property_id: $property_id})
        MATCH (txn:Transaction)-[:AFFECTS]->(prop)
        MATCH (txn)-[db:DOCUMENTED_BY]->(doc:Document)
        ORDER BY doc.filing_date DESC
        RETURN
            doc.document_id as document_id,
            doc.document_type as document_type,
            doc.document_number as document_number,
            doc.filing_date as filing_date,
            doc.effective_date as effective_date,
            doc.file_path as file_path,
            txn.transaction_id as transaction_id,
            txn.transaction_type as transaction_type
        """

        try:
            records = await self.db.execute_read(query, {"property_id": property_id})

            return [
                DocumentDetail(
                    document_id=rec["document_id"],
                    document_type=rec["document_type"],
                    document_number=rec["document_number"],
                    filing_date=rec["filing_date"],
                    effective_date=rec["effective_date"],
                    file_path=rec["file_path"],
                    transaction_id=rec["transaction_id"],
                    transaction_type=rec["transaction_type"],
                )
                for rec in records
            ]

        except Exception as e:
            logger.error(f"Error getting documents by property: {e}")
            raise

    async def get_document_by_id(self, document_id: str) -> Optional[DocumentDetail]:
        """
        Get document by ID

        Args:
            document_id: Document identifier

        Returns:
            DocumentDetail or None
        """
        query = """
        MATCH (doc:Document {document_id: $document_id})
        OPTIONAL MATCH (txn:Transaction)-[:DOCUMENTED_BY]->(doc)
        RETURN
            doc.document_id as document_id,
            doc.document_type as document_type,
            doc.document_number as document_number,
            doc.filing_date as filing_date,
            doc.effective_date as effective_date,
            doc.file_path as file_path,
            txn.transaction_id as transaction_id,
            txn.transaction_type as transaction_type
        LIMIT 1
        """

        try:
            records = await self.db.execute_read(query, {"document_id": document_id})

            if not records or len(records) == 0:
                return None

            rec = records[0]
            return DocumentDetail(
                document_id=rec["document_id"],
                document_type=rec["document_type"],
                document_number=rec["document_number"],
                filing_date=rec["filing_date"],
                effective_date=rec["effective_date"],
                file_path=rec["file_path"],
                transaction_id=rec["transaction_id"],
                transaction_type=rec["transaction_type"],
            )

        except Exception as e:
            logger.error(f"Error getting document by ID: {e}")
            raise
