"""
Ingestion service tests
"""

import pytest
from datetime import datetime
from app.services.ingestion import IngestionService
from app.models.person import PersonCreate
from app.models.property import PropertyCreate
from app.db.neo4j_driver import Neo4jDriver


@pytest.mark.asyncio
async def test_ingest_person(db: Neo4jDriver):
    """Test person ingestion"""
    service = IngestionService(db)

    person = PersonCreate(
        first_name="Unit",
        last_name="Test",
        email="unit.test@example.com",
        phone="555-1111",
    )

    result = await service.ingest_person(person)

    assert result is not None
    assert "person_id" in result
    assert result["first_name"] == "Unit"
    assert result["last_name"] == "Test"

    # Cleanup
    await db.execute_write(
        "MATCH (p:Person {person_id: $person_id}) DETACH DELETE p",
        {"person_id": result["person_id"]},
    )


@pytest.mark.asyncio
async def test_ingest_property(db: Neo4jDriver):
    """Test property ingestion"""
    service = IngestionService(db)

    property_data = PropertyCreate(
        address_line1="999 Unit Test Lane",
        city="Test City",
        state="TC",
        zip_code="11111",
        parcel_id="UNIT-TEST-PARCEL-999",
        property_type="RESIDENTIAL",
        square_feet=2500,
        year_built=2020,
        assessed_value=550000,
    )

    result = await service.ingest_property(property_data)

    assert result is not None
    assert "property_id" in result
    assert result["address_line1"] == "999 Unit Test Lane"
    assert result["parcel_id"] == "UNIT-TEST-PARCEL-999"

    # Cleanup
    await db.execute_write(
        "MATCH (p:Property {property_id: $property_id}) DETACH DELETE p",
        {"property_id": result["property_id"]},
    )


@pytest.mark.asyncio
async def test_generate_id(db: Neo4jDriver):
    """Test ID generation"""
    service = IngestionService(db)

    person_id = service.generate_id("PER")
    assert person_id.startswith("PER-")
    assert len(person_id) > 4

    property_id = service.generate_id("PROP")
    assert property_id.startswith("PROP-")
    assert len(property_id) > 5

    # IDs should be unique
    assert person_id != property_id
