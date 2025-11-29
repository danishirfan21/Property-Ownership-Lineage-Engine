# 🏗️ Property Ownership Lineage Engine

A production-grade graph database system for tracking property ownership lineage, built with **Neo4j** and **FastAPI**. This system models complete ownership history, temporal transitions, legal documents, transactions, and events using a sophisticated graph schema.

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-009688.svg)](https://fastapi.tiangolo.com)
[![Neo4j](https://img.shields.io/badge/Neo4j-5.16.0-008CC1.svg)](https://neo4j.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Graph Schema](#graph-schema)
- [Quick Start](#quick-start)
- [API Documentation](#api-documentation)
- [Query Examples](#query-examples)
- [Deployment](#deployment)
- [Testing](#testing)
- [Project Structure](#project-structure)
- [Contributing](#contributing)

---

## 🎯 Overview

The **Property Ownership Lineage Engine** is designed to solve complex real estate ownership tracking challenges:

- **Complete Historical Lineage**: Track every owner a property has ever had
- **Temporal Queries**: Query ownership at any point in time
- **Transaction Tracking**: Record all transfers with full documentation
- **Event Timeline**: Chronological event reconstruction
- **Document Management**: Link deeds, titles, mortgages, and liens
- **Portfolio Analysis**: View all properties owned by a person across time

### Use Cases

- **Title Companies**: Verify ownership chains and detect issues
- **Real Estate Platforms**: Display property history to buyers
- **Government Agencies**: Track property records and tax liens
- **Legal Firms**: Research ownership disputes
- **Investment Analysis**: Analyze property portfolios

---

## ✨ Features

### Core Features

✅ **Ownership Lineage Tracking**
- Complete ownership history with temporal validity
- Support for co-ownership and joint tenancy
- Automatic ownership chain construction

✅ **Temporal Modeling**
- Bitemporal design (effective time + transaction time)
- Point-in-time queries
- Historical state reconstruction

✅ **Transaction Management**
- Sale, transfer, inheritance, and gift transactions
- Atomic ownership transfer operations
- Transaction-document linking

✅ **Document Traceability**
- Deed, title, mortgage, and lien tracking
- Document versioning and amendments
- File path references with integrity hashing

✅ **Event Timeline**
- Event sourcing pattern
- Chronological event chains
- Event-transaction causality

✅ **Data Quality**
- Built-in validation and constraints
- Duplicate detection
- Data integrity checks

---

## 🏛️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Client Applications                     │
│              (Web, Mobile, Analytics Tools)                  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ HTTP/REST
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    FastAPI Application                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Routers    │  │   Services   │  │    Models    │      │
│  │              │  │              │  │              │      │
│  │ • Lineage    │  │ • Lineage    │  │ • Pydantic   │      │
│  │ • Ingestion  │  │ • Transaction│  │ • Validation │      │
│  │ • Transactions│ │ • Documents  │  │              │      │
│  │ • Documents  │  │ • Ingestion  │  │              │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ Bolt Protocol (async)
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                     Neo4j Graph Database                     │
│                                                              │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐           │
│  │   Person   │  │  Property  │  │Transaction │           │
│  └─────┬──────┘  └─────┬──────┘  └─────┬──────┘           │
│        │                │                │                   │
│        └────────OWNS────┴─TRANSFERRED_VIA┘                  │
│                         │                                    │
│  ┌────────────┐  ┌─────┴──────┐  ┌────────────┐           │
│  │  Document  │  │   Event    │  │  Indexes   │           │
│  └────────────┘  └────────────┘  └────────────┘           │
└─────────────────────────────────────────────────────────────┘
```

### Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Database** | Neo4j 5.16+ | Graph storage and querying |
| **Backend** | FastAPI 0.109+ | Async REST API framework |
| **Language** | Python 3.11+ | Application logic |
| **Driver** | neo4j-python-driver | Async database connectivity |
| **Validation** | Pydantic 2.5+ | Data validation and serialization |
| **Testing** | Pytest + httpx | Async testing suite |
| **Deployment** | Docker + Docker Compose | Containerization |

---

## 📊 Graph Schema

### Node Types

```cypher
// Person: Individuals or entities that can own property
(:Person {
  person_id: String (UNIQUE),
  first_name: String,
  last_name: String,
  email: String (INDEXED),
  phone: String,
  date_of_birth: Date,
  tax_id: String (INDEXED),
  created_at: DateTime,
  updated_at: DateTime
})

// Property: Real estate properties
(:Property {
  property_id: String (UNIQUE),
  address_line1: String,
  city: String (INDEXED),
  state: String (INDEXED),
  zip_code: String,
  parcel_id: String (UNIQUE, INDEXED),
  property_type: String,
  square_feet: Integer,
  year_built: Integer,
  assessed_value: Float,
  created_at: DateTime,
  updated_at: DateTime
})

// Transaction: Property transactions
(:Transaction {
  transaction_id: String (UNIQUE),
  transaction_type: String (INDEXED),
  transaction_date: DateTime (INDEXED),
  sale_price: Float,
  recording_number: String (INDEXED),
  notes: String,
  created_at: DateTime,
  updated_at: DateTime
})

// Document: Legal documents
(:Document {
  document_id: String (UNIQUE),
  document_type: String (INDEXED),
  document_number: String,
  filing_date: DateTime (INDEXED),
  effective_date: DateTime,
  file_path: String,
  hash: String,
  created_at: DateTime,
  updated_at: DateTime
})

// Event: State change events
(:Event {
  event_id: String (UNIQUE),
  event_type: String (INDEXED),
  event_timestamp: DateTime (INDEXED),
  description: String,
  metadata: Map,
  created_at: DateTime
})
```

### Relationship Types

```cypher
// Ownership (current or historical)
-[:OWNS {
  ownership_id: String (UNIQUE),
  ownership_percentage: Float,
  ownership_type: String,
  effective_start: DateTime (INDEXED),
  effective_end: DateTime (INDEXED),
  is_active: Boolean (INDEXED),
  created_at: DateTime,
  updated_at: DateTime
}]->

// Transaction links
-[:TRANSFERRED_VIA {role: String}]->
-[:DOCUMENTED_BY {document_role: String}]->
-[:AFFECTS {impact_type: String}]->

// Ownership chain
-[:PREVIOUS_OWNER {
  property_id: String,
  transition_date: DateTime
}]->

// Event relationships
-[:TRIGGERED_BY]->
-[:PREVIOUS_EVENT]->
-[:EVENT_AFFECTS]->
```

### Schema Diagram

```
         ┌──────────┐
         │  Person  │
         └────┬─────┘
              │
              │ OWNS {effective_start, effective_end, is_active}
              ▼
         ┌──────────┐
         │ Property │
         └────┬─────┘
              │
              │ AFFECTS
              ▼
        ┌─────────────┐      DOCUMENTED_BY      ┌──────────┐
        │ Transaction │◄─────────────────────────│ Document │
        └─────────────┘                          └──────────┘
              │
              │ TRIGGERED_BY
              ▼
         ┌────────┐
         │  Event │
         └────────┘
              │
              │ PREVIOUS_EVENT
              ▼
        (Next Event)

Person ──PREVIOUS_OWNER──► Person (for property X)
```

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.11+**
- **Neo4j 5.16+** (or Docker)
- **Git**

### Option 1: Local Setup

#### 1. Clone Repository

```bash
git clone https://github.com/yourusername/property-ownership-lineage-engine.git
cd property-ownership-lineage-engine
```

#### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

#### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

#### 4. Configure Environment

```bash
cp .env.example .env
# Edit .env with your Neo4j credentials
```

Example `.env`:
```
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=your_password
NEO4J_DATABASE=neo4j
API_HOST=0.0.0.0
API_PORT=8000
LOG_LEVEL=INFO
```

#### 5. Initialize Database Schema

Run the migration scripts in order:

```bash
# Optional: Drop existing data
cat cypher_migrations/01_drop_existing.cypher | cypher-shell -u neo4j -p your_password

# Create constraints
cat cypher_migrations/02_create_constraints.cypher | cypher-shell -u neo4j -p your_password

# Create indexes
cat cypher_migrations/03_create_indexes.cypher | cypher-shell -u neo4j -p your_password

# Load sample data
cat cypher_migrations/04_sample_data.cypher | cypher-shell -u neo4j -p your_password
```

#### 6. Start API Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### 7. Access API

- **API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

---

### Option 2: Docker Setup

#### 1. Clone Repository

```bash
git clone https://github.com/yourusername/property-ownership-lineage-engine.git
cd property-ownership-lineage-engine
```

#### 2. Configure Docker Environment

Edit `docker-compose.yml` and set your Neo4j password:

```yaml
environment:
  - NEO4J_AUTH=neo4j/your_password_here
```

Update the API service password to match:

```yaml
environment:
  - NEO4J_PASSWORD=your_password_here
```

#### 3. Start Services

```bash
docker-compose up -d
```

This will start:
- **Neo4j** on ports 7474 (HTTP) and 7687 (Bolt)
- **FastAPI** on port 8000

#### 4. Initialize Schema

Access Neo4j browser at http://localhost:7474 and run migration scripts:

```cypher
// Copy and paste contents of cypher_migrations files
```

Or use cypher-shell:

```bash
docker exec -it property-lineage-neo4j cypher-shell -u neo4j -p your_password_here < cypher_migrations/02_create_constraints.cypher
```

#### 5. Access Services

- **API Docs**: http://localhost:8000/docs
- **Neo4j Browser**: http://localhost:7474
- **Health Check**: http://localhost:8000/health

#### 6. View Logs

```bash
# API logs
docker-compose logs -f api

# Neo4j logs
docker-compose logs -f neo4j
```

#### 7. Stop Services

```bash
docker-compose down

# To remove volumes (deletes data):
docker-compose down -v
```

---

## 📚 API Documentation

### Base URL

```
http://localhost:8000
```

### Authentication

Currently no authentication (add JWT/OAuth as needed for production).

---

### Lineage Endpoints

#### Get Property Lineage

```http
GET /lineage/property/{property_id}
```

**Response:**
```json
{
  "property_id": "PROP-001",
  "address": "123 Maple Street",
  "city": "Portland",
  "state": "OR",
  "property_type": "RESIDENTIAL",
  "assessed_value": 450000.0,
  "current_owner": {
    "person_id": "PER-002",
    "owner_name": "Michael Chen",
    "email": "michael.chen@email.com",
    "ownership_id": "OWN-003",
    "effective_start": "2024-11-15T10:00:00Z",
    "effective_end": null,
    "is_active": true,
    "ownership_percentage": 100.0,
    "days_owned": 15
  },
  "ownership_history": [
    {
      "person_id": "PER-002",
      "owner_name": "Michael Chen",
      "effective_start": "2024-11-15T10:00:00Z",
      "is_active": true,
      "days_owned": 15
    },
    {
      "person_id": "PER-003",
      "owner_name": "Jennifer Williams",
      "effective_start": "2022-08-20T10:00:00Z",
      "effective_end": "2024-11-15T10:00:00Z",
      "is_active": false,
      "days_owned": 818
    },
    {
      "person_id": "PER-001",
      "owner_name": "Sarah Johnson",
      "effective_start": "2020-02-01T10:00:00Z",
      "effective_end": "2022-08-20T10:00:00Z",
      "is_active": false,
      "days_owned": 931
    }
  ],
  "total_owners": 3,
  "ownership_chain": [
    "Michael Chen",
    "Jennifer Williams",
    "Sarah Johnson"
  ]
}
```

---

#### Get Person Portfolio

```http
GET /lineage/person/{person_id}
```

**Response:**
```json
{
  "person_id": "PER-002",
  "owner_name": "Michael Chen",
  "email": "michael.chen@email.com",
  "active_properties": [
    {
      "property_id": "PROP-001",
      "address": "123 Maple Street",
      "city": "Portland",
      "state": "OR",
      "property_type": "RESIDENTIAL",
      "assessed_value": 450000.0,
      "ownership_percentage": 100.0,
      "owned_since": "2024-11-15T10:00:00Z",
      "is_active": true
    },
    {
      "property_id": "PROP-003",
      "address": "789 Pine Boulevard",
      "city": "San Francisco",
      "state": "CA",
      "property_type": "COMMERCIAL",
      "assessed_value": 1250000.0,
      "ownership_percentage": 100.0,
      "owned_since": "2023-01-10T12:00:00Z",
      "is_active": true
    }
  ],
  "historical_properties": [
    {
      "property_id": "PROP-002",
      "address": "456 Oak Avenue",
      "city": "Seattle",
      "state": "WA",
      "property_type": "RESIDENTIAL",
      "assessed_value": 575000.0,
      "ownership_percentage": 100.0,
      "owned_since": "2020-03-15T11:00:00Z",
      "is_active": false
    }
  ],
  "total_properties": 3,
  "active_count": 2,
  "historical_count": 1,
  "total_value": 1700000.0,
  "states_invested": ["OR", "CA", "WA"]
}
```

---

#### Query Ownership at Date

```http
GET /lineage/ownership/at-date?property_id=PROP-001&query_date=2023-01-15T00:00:00Z
```

**Response:**
```json
{
  "property_id": "PROP-001",
  "query_date": "2023-01-15T00:00:00Z",
  "ownership": {
    "person_id": "PER-003",
    "owner_name": "Jennifer Williams",
    "email": "jennifer.williams@email.com",
    "owned_since": "2022-08-20T10:00:00Z",
    "percentage": 100.0,
    "type": "SOLE"
  }
}
```

---

### Ingestion Endpoints

#### Create Person

```http
POST /ingest/person
Content-Type: application/json

{
  "first_name": "Alice",
  "last_name": "Johnson",
  "email": "alice.johnson@email.com",
  "phone": "555-0123",
  "date_of_birth": "1985-06-15",
  "tax_id": "XXX-XX-1234"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Person ingested successfully",
  "data": {
    "person_id": "PER-A1B2C3D4",
    "first_name": "Alice",
    "last_name": "Johnson",
    "email": "alice.johnson@email.com",
    "created_at": "2024-11-30T12:00:00Z"
  }
}
```

---

#### Create Property

```http
POST /ingest/property
Content-Type: application/json

{
  "address_line1": "789 Elm Street",
  "city": "Austin",
  "state": "TX",
  "zip_code": "78701",
  "parcel_id": "PAR-2024-NEW-001",
  "property_type": "RESIDENTIAL",
  "square_feet": 2500,
  "year_built": 2020,
  "assessed_value": 625000
}
```

---

#### Create Transaction (with Ownership Transfer)

```http
POST /ingest/transaction
Content-Type: application/json

{
  "transaction_type": "SALE",
  "transaction_date": "2024-11-30T10:00:00Z",
  "sale_price": 625000,
  "recording_date": "2024-12-02T14:00:00Z",
  "recording_number": "REC-2024-12345",
  "notes": "New purchase",
  "property_id": "PROP-A1B2C3D4",
  "buyer_id": "PER-X1Y2Z3W4",
  "seller_id": "PER-Q1R2S3T4"
}
```

**This endpoint automatically:**
1. Creates transaction record
2. Closes previous ownership (sets `effective_end`)
3. Creates new ownership record
4. Links previous and new owners
5. Creates event record

---

### Transaction Endpoints

#### Get Transactions by Date Range

```http
GET /transactions/range?start=2024-01-01T00:00:00Z&end=2024-12-31T23:59:59Z&limit=50
```

---

#### Get Property Transactions

```http
GET /transactions/property/{property_id}
```

---

#### Get Property Events

```http
GET /transactions/events/property/{property_id}
```

---

### Document Endpoints

#### Get Property Documents

```http
GET /documents/property/{property_id}
```

---

#### Get Document by ID

```http
GET /documents/{document_id}
```

---

## 🔍 Query Examples

### Example Cypher Queries

#### Find All Active Ownerships

```cypher
MATCH (p:Person)-[o:OWNS {is_active: true}]->(prop:Property)
RETURN p.first_name + ' ' + p.last_name as owner,
       prop.address_line1 as property,
       o.effective_start as owned_since
ORDER BY owner;
```

#### Property Ownership Timeline

```cypher
MATCH (prop:Property {property_id: 'PROP-001'})
MATCH (person:Person)-[owns:OWNS]->(prop)
RETURN person.first_name + ' ' + person.last_name as owner,
       owns.effective_start as from,
       owns.effective_end as until,
       owns.is_active as currently_owns
ORDER BY owns.effective_start DESC;
```

#### Ownership Chain Following PREVIOUS_OWNER

```cypher
MATCH (current:Person {person_id: 'PER-002'})
MATCH path = (current)-[:PREVIOUS_OWNER*]->(previous:Person)
WHERE ALL(rel IN relationships(path) WHERE rel.property_id = 'PROP-001')
RETURN [person IN nodes(path) | person.first_name + ' ' + person.last_name] as ownership_chain;
```

#### High-Value Transactions

```cypher
MATCH (txn:Transaction)
WHERE txn.sale_price >= 1000000
OPTIONAL MATCH (txn)-[:AFFECTS]->(prop:Property)
RETURN txn.transaction_date as date,
       txn.sale_price as price,
       prop.address_line1 as property
ORDER BY txn.sale_price DESC
LIMIT 10;
```

#### Data Quality: Find Properties Without Active Owner

```cypher
MATCH (prop:Property)
WHERE NOT EXISTS {
  MATCH (prop)<-[:OWNS {is_active: true}]-(:Person)
}
RETURN prop.property_id, prop.address_line1;
```

For more queries, see [QUERY_LIBRARY.md](cypher_migrations/QUERY_LIBRARY.md).

---

## 🧪 Testing

### Run Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_api.py

# Run with verbose output
pytest -v

# Run async tests
pytest -v tests/test_api.py::test_health_check
```

### Test Structure

```
tests/
├── conftest.py           # Pytest fixtures
├── test_api.py          # API endpoint tests
└── test_ingestion.py    # Ingestion service tests
```

### Example Test

```python
@pytest.mark.asyncio
async def test_get_property_lineage(client: AsyncClient, sample_property_id: str):
    response = await client.get(f"/lineage/property/{sample_property_id}")
    assert response.status_code == 200
    data = response.json()
    assert "property_id" in data
    assert "ownership_history" in data
```

---

## 📂 Project Structure

```
property-ownership-lineage-engine/
│
├── app/
│   ├── main.py                 # FastAPI application
│   ├── config.py               # Configuration management
│   │
│   ├── db/
│   │   └── neo4j_driver.py     # Neo4j async driver
│   │
│   ├── models/                 # Pydantic models
│   │   ├── person.py
│   │   ├── property.py
│   │   ├── transaction.py
│   │   ├── document.py
│   │   ├── ownership.py
│   │   └── lineage.py
│   │
│   ├── routers/                # API routers
│   │   ├── lineage.py
│   │   ├── ingestion.py
│   │   ├── transactions.py
│   │   └── documents.py
│   │
│   └── services/               # Business logic
│       ├── lineage.py
│       ├── transactions.py
│       ├── documents.py
│       └── ingestion.py
│
├── cypher_migrations/          # Database migrations
│   ├── 01_drop_existing.cypher
│   ├── 02_create_constraints.cypher
│   ├── 03_create_indexes.cypher
│   ├── 04_sample_data.cypher
│   └── QUERY_LIBRARY.md
│
├── scripts/
│   └── ingest_from_csv.py      # CSV/JSON ingestion pipeline
│
├── data/                       # Sample data
│   ├── sample_persons.csv
│   ├── sample_properties.csv
│   └── sample_data.json
│
├── tests/                      # Test suite
│   ├── conftest.py
│   ├── test_api.py
│   └── test_ingestion.py
│
├── docker/
├── SCHEMA.md                   # Complete schema documentation
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .dockerignore
└── README.md
```

---

## 🌐 Deployment

### Production Considerations

#### 1. Security

- **Authentication**: Add JWT or OAuth2
- **Authorization**: Role-based access control
- **Secrets Management**: Use HashiCorp Vault or AWS Secrets Manager
- **Encrypt Sensitive Data**: PII like tax_id, sale_price
- **HTTPS**: SSL/TLS certificates
- **CORS**: Configure allowed origins

#### 2. Performance

- **Connection Pooling**: Configure Neo4j pool size
- **Query Optimization**: Use PROFILE and EXPLAIN
- **Caching**: Redis for hot queries
- **Load Balancing**: Multiple API instances
- **Database Scaling**: Neo4j Causal Clustering (Enterprise)

#### 3. Monitoring

- **Logging**: Structured JSON logs
- **Metrics**: Prometheus + Grafana
- **APM**: New Relic or Datadog
- **Health Checks**: `/health` endpoint
- **Alerts**: Critical error notifications

#### 4. Backup & Recovery

- **Neo4j Backups**: Regular automated backups
- **Point-in-Time Recovery**: Transaction logs
- **Disaster Recovery**: Multi-region replication

### Docker Production Deployment

Update `docker-compose.yml` for production:

```yaml
services:
  neo4j:
    environment:
      - NEO4J_AUTH=neo4j/${NEO4J_PASSWORD}  # Use env var
      - NEO4J_dbms_memory_heap_max__size=4G
      - NEO4J_dbms_memory_pagecache_size=2G
    volumes:
      - /data/neo4j:/data  # Persistent storage
    restart: always

  api:
    environment:
      - DEBUG=false
      - LOG_LEVEL=WARNING
    restart: always
```

### Kubernetes Deployment

Example manifests available in `/k8s` (create as needed).

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run linter
flake8 app/

# Run formatter
black app/

# Run type checker
mypy app/
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 📧 Contact

For questions or support:

- **Issues**: https://github.com/yourusername/property-ownership-lineage-engine/issues
- **Email**: your.email@example.com
- **Documentation**: See `SCHEMA.md` and `cypher_migrations/QUERY_LIBRARY.md`

---

## 🙏 Acknowledgments

- **Neo4j** for the powerful graph database
- **FastAPI** for the excellent async framework
- **Pydantic** for data validation
- **Community** for feedback and contributions

---

## 📊 Sample Output

### Property Lineage Query

```bash
curl http://localhost:8000/lineage/property/PROP-001
```

```json
{
  "property_id": "PROP-001",
  "address": "123 Maple Street",
  "city": "Portland",
  "state": "OR",
  "current_owner": {
    "owner_name": "Michael Chen",
    "owned_since": "2024-11-15T10:00:00Z",
    "is_active": true
  },
  "ownership_history": [
    {"owner_name": "Michael Chen", "from": "2024-11-15", "to": null},
    {"owner_name": "Jennifer Williams", "from": "2022-08-20", "to": "2024-11-15"},
    {"owner_name": "Sarah Johnson", "from": "2020-02-01", "to": "2022-08-20"}
  ],
  "total_owners": 3
}
```

---

**Built with ❤️ using Neo4j + FastAPI + Python**

🚀 **Ready for production. Ready to scale.**
