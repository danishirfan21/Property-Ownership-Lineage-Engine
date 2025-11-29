"""
Neo4j Database Driver Module
Manages Neo4j connections and provides query execution utilities
"""

from neo4j import GraphDatabase, AsyncGraphDatabase
from neo4j.exceptions import ServiceUnavailable, AuthError
from typing import List, Dict, Any, Optional
import logging
from app.config import settings

logger = logging.getLogger(__name__)


class Neo4jDriver:
    """Neo4j async driver wrapper with connection pooling"""

    def __init__(self):
        self.driver = None
        self.uri = settings.NEO4J_URI
        self.user = settings.NEO4J_USER
        self.password = settings.NEO4J_PASSWORD
        self.database = settings.NEO4J_DATABASE

    async def connect(self):
        """Establish connection to Neo4j"""
        try:
            self.driver = AsyncGraphDatabase.driver(
                self.uri,
                auth=(self.user, self.password),
                max_connection_lifetime=settings.NEO4J_MAX_CONNECTION_LIFETIME,
                max_connection_pool_size=settings.NEO4J_MAX_CONNECTION_POOL_SIZE,
                connection_acquisition_timeout=settings.NEO4J_CONNECTION_ACQUISITION_TIMEOUT,
                connection_timeout=settings.NEO4J_CONNECTION_TIMEOUT,
            )
            # Verify connectivity
            await self.driver.verify_connectivity()
            logger.info(f"Connected to Neo4j at {self.uri}")
        except AuthError as e:
            logger.error(f"Authentication failed: {e}")
            raise
        except ServiceUnavailable as e:
            logger.error(f"Neo4j service unavailable: {e}")
            raise
        except Exception as e:
            logger.error(f"Failed to connect to Neo4j: {e}")
            raise

    async def close(self):
        """Close Neo4j connection"""
        if self.driver:
            await self.driver.close()
            logger.info("Neo4j connection closed")

    async def execute_read(
        self, query: str, parameters: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """
        Execute read query and return results

        Args:
            query: Cypher query string
            parameters: Query parameters

        Returns:
            List of result records as dictionaries
        """
        if not self.driver:
            raise RuntimeError("Driver not connected. Call connect() first.")

        parameters = parameters or {}

        async with self.driver.session(database=self.database) as session:
            try:
                result = await session.run(query, parameters)
                records = await result.data()
                logger.debug(f"Read query returned {len(records)} records")
                return records
            except Exception as e:
                logger.error(f"Read query failed: {e}")
                logger.error(f"Query: {query}")
                logger.error(f"Parameters: {parameters}")
                raise

    async def execute_write(
        self, query: str, parameters: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """
        Execute write query and return results

        Args:
            query: Cypher query string
            parameters: Query parameters

        Returns:
            List of result records as dictionaries
        """
        if not self.driver:
            raise RuntimeError("Driver not connected. Call connect() first.")

        parameters = parameters or {}

        async with self.driver.session(database=self.database) as session:
            try:
                result = await session.run(query, parameters)
                records = await result.data()
                logger.debug(f"Write query affected {len(records)} records")
                return records
            except Exception as e:
                logger.error(f"Write query failed: {e}")
                logger.error(f"Query: {query}")
                logger.error(f"Parameters: {parameters}")
                raise

    async def execute_write_transaction(
        self, queries: List[tuple]
    ) -> List[List[Dict[str, Any]]]:
        """
        Execute multiple write queries in a single transaction

        Args:
            queries: List of (query, parameters) tuples

        Returns:
            List of results for each query
        """
        if not self.driver:
            raise RuntimeError("Driver not connected. Call connect() first.")

        async with self.driver.session(database=self.database) as session:
            try:

                async def _execute_tx(tx):
                    results = []
                    for query, params in queries:
                        result = await tx.run(query, params or {})
                        records = await result.data()
                        results.append(records)
                    return results

                results = await session.execute_write(_execute_tx)
                logger.debug(f"Transaction executed {len(queries)} queries")
                return results
            except Exception as e:
                logger.error(f"Transaction failed: {e}")
                raise

    async def health_check(self) -> bool:
        """
        Check if Neo4j connection is healthy

        Returns:
            True if healthy, False otherwise
        """
        try:
            if not self.driver:
                return False
            await self.driver.verify_connectivity()
            return True
        except Exception as e:
            logger.error(f"Health check failed: {e}")
            return False


# Global driver instance
neo4j_driver = Neo4jDriver()


async def get_db() -> Neo4jDriver:
    """Dependency function to get database driver"""
    return neo4j_driver
