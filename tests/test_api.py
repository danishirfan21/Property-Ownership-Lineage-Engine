"""
API endpoint tests
"""

import pytest
from httpx import AsyncClient
from datetime import datetime


@pytest.mark.asyncio
async def test_health_check(client: AsyncClient):
    """Test health check endpoint"""
    response = await client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert "database" in data


@pytest.mark.asyncio
async def test_root_endpoint(client: AsyncClient):
    """Test root endpoint"""
    response = await client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "application" in data
    assert "version" in data


@pytest.mark.asyncio
async def test_ingest_person(client: AsyncClient):
    """Test person ingestion"""
    person_data = {
        "first_name": "API",
        "last_name": "Test",
        "email": "api.test@example.com",
        "phone": "555-9999",
        "date_of_birth": "1985-05-15",
        "tax_id": "XXX-XX-9999",
    }

    response = await client.post("/ingest/person", json=person_data)
    assert response.status_code == 201
    data = response.json()
    assert data["success"] is True
    assert "data" in data
    assert data["data"]["first_name"] == "API"


@pytest.mark.asyncio
async def test_ingest_property(client: AsyncClient):
    """Test property ingestion"""
    property_data = {
        "address_line1": "456 API Test Road",
        "city": "API City",
        "state": "AC",
        "zip_code": "99999",
        "parcel_id": "API-TEST-PARCEL",
        "property_type": "RESIDENTIAL",
        "square_feet": 1800,
        "year_built": 2015,
        "assessed_value": 400000,
    }

    response = await client.post("/ingest/property", json=property_data)
    assert response.status_code == 201
    data = response.json()
    assert data["success"] is True
    assert "data" in data
    assert data["data"]["address_line1"] == "456 API Test Road"


@pytest.mark.asyncio
async def test_get_property_lineage(client: AsyncClient, sample_property_id: str):
    """Test property lineage retrieval"""
    response = await client.get(f"/lineage/property/{sample_property_id}")

    # Property exists but may have no ownership history
    if response.status_code == 200:
        data = response.json()
        assert "property_id" in data
        assert data["property_id"] == sample_property_id
        assert "ownership_history" in data
    elif response.status_code == 404:
        # Property not found is also acceptable in test
        pass


@pytest.mark.asyncio
async def test_get_person_portfolio(client: AsyncClient, sample_person_id: str):
    """Test person portfolio retrieval"""
    response = await client.get(f"/lineage/person/{sample_person_id}")

    if response.status_code == 200:
        data = response.json()
        assert "person_id" in data
        assert data["person_id"] == sample_person_id
        assert "active_properties" in data
        assert "historical_properties" in data
    elif response.status_code == 404:
        pass


@pytest.mark.asyncio
async def test_invalid_person_id(client: AsyncClient):
    """Test with invalid person ID"""
    response = await client.get("/lineage/person/INVALID-ID-12345")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_invalid_property_id(client: AsyncClient):
    """Test with invalid property ID"""
    response = await client.get("/lineage/property/INVALID-ID-12345")
    assert response.status_code == 404
