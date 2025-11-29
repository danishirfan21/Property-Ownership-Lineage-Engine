"""
Pytest configuration and fixtures
"""

import pytest
import asyncio
from httpx import AsyncClient
from app.main import app
from app.db.neo4j_driver import neo4j_driver


@pytest.fixture(scope="session")
def event_loop():
    """Create event loop for async tests"""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session")
async def db():
    """Database fixture"""
    await neo4j_driver.connect()
    yield neo4j_driver
    await neo4j_driver.close()


@pytest.fixture
async def client():
    """HTTP client fixture"""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture
async def sample_person_id(db):
    """Create a sample person for testing"""
    query = """
    CREATE (p:Person {
        person_id: 'TEST-PER-001',
        first_name: 'Test',
        last_name: 'Person',
        email: 'test@example.com',
        phone: '555-0000',
        date_of_birth: date('1990-01-01'),
        tax_id: 'XXX-XX-TEST',
        created_at: datetime(),
        updated_at: datetime()
    })
    RETURN p.person_id as person_id
    """
    records = await db.execute_write(query, {})
    person_id = records[0]["person_id"]

    yield person_id

    # Cleanup
    cleanup = "MATCH (p:Person {person_id: 'TEST-PER-001'}) DETACH DELETE p"
    await db.execute_write(cleanup, {})


@pytest.fixture
async def sample_property_id(db):
    """Create a sample property for testing"""
    query = """
    CREATE (p:Property {
        property_id: 'TEST-PROP-001',
        address_line1: '123 Test Street',
        city: 'Test City',
        state: 'TS',
        zip_code: '12345',
        parcel_id: 'TEST-PARCEL-001',
        property_type: 'RESIDENTIAL',
        square_feet: 2000,
        year_built: 2000,
        assessed_value: 500000.0,
        created_at: datetime(),
        updated_at: datetime()
    })
    RETURN p.property_id as property_id
    """
    records = await db.execute_write(query, {})
    property_id = records[0]["property_id"]

    yield property_id

    # Cleanup
    cleanup = "MATCH (p:Property {property_id: 'TEST-PROP-001'}) DETACH DELETE p"
    await db.execute_write(cleanup, {})
