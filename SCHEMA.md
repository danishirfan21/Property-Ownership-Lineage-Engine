# Neo4j Graph Schema - Property Ownership Lineage Engine

## 1. OVERVIEW

This schema models property ownership lineage with temporal transitions, supporting:
- Historical ownership tracking
- Event-driven state changes
- Document traceability
- Transaction history
- Temporal querying at any point in time

## 2. NODE TYPES

### 2.1 Person
Represents individuals or entities that can own property.

**Properties:**
- `person_id` (String, UNIQUE, REQUIRED) - Unique identifier
- `first_name` (String, REQUIRED)
- `last_name` (String, REQUIRED)
- `email` (String, INDEXED)
- `phone` (String)
- `date_of_birth` (Date)
- `tax_id` (String, INDEXED)
- `created_at` (DateTime, REQUIRED)
- `updated_at` (DateTime, REQUIRED)

**Constraints:**
```cypher
CREATE CONSTRAINT person_id_unique IF NOT EXISTS FOR (p:Person) REQUIRE p.person_id IS UNIQUE;
```

**Indexes:**
```cypher
CREATE INDEX person_email_idx IF NOT EXISTS FOR (p:Person) ON (p.email);
CREATE INDEX person_tax_id_idx IF NOT EXISTS FOR (p:Person) ON (p.tax_id);
CREATE INDEX person_name_idx IF NOT EXISTS FOR (p:Person) ON (p.last_name, p.first_name);
```

---

### 2.2 Property
Represents real estate properties.

**Properties:**
- `property_id` (String, UNIQUE, REQUIRED) - Unique identifier
- `address_line1` (String, REQUIRED)
- `address_line2` (String)
- `city` (String, REQUIRED, INDEXED)
- `state` (String, REQUIRED, INDEXED)
- `zip_code` (String, REQUIRED)
- `parcel_id` (String, UNIQUE, INDEXED) - Government parcel identifier
- `property_type` (String) - e.g., "RESIDENTIAL", "COMMERCIAL", "LAND"
- `square_feet` (Integer)
- `year_built` (Integer)
- `assessed_value` (Float)
- `created_at` (DateTime, REQUIRED)
- `updated_at` (DateTime, REQUIRED)

**Constraints:**
```cypher
CREATE CONSTRAINT property_id_unique IF NOT EXISTS FOR (p:Property) REQUIRE p.property_id IS UNIQUE;
CREATE CONSTRAINT parcel_id_unique IF NOT EXISTS FOR (p:Property) REQUIRE p.parcel_id IS UNIQUE;
```

**Indexes:**
```cypher
CREATE INDEX property_city_idx IF NOT EXISTS FOR (p:Property) ON (p.city);
CREATE INDEX property_state_idx IF NOT EXISTS FOR (p:Property) ON (p.state);
CREATE INDEX property_type_idx IF NOT EXISTS FOR (p:Property) ON (p.property_type);
CREATE INDEX property_parcel_idx IF NOT EXISTS FOR (p:Property) ON (p.parcel_id);
```

---

### 2.3 Transaction
Represents legal property transactions (sales, transfers, inheritances).

**Properties:**
- `transaction_id` (String, UNIQUE, REQUIRED)
- `transaction_type` (String, REQUIRED) - e.g., "SALE", "TRANSFER", "INHERITANCE", "GIFT"
- `transaction_date` (DateTime, REQUIRED, INDEXED)
- `sale_price` (Float) - null for non-sale transactions
- `recording_date` (DateTime)
- `recording_number` (String, INDEXED)
- `notes` (String)
- `created_at` (DateTime, REQUIRED)
- `updated_at` (DateTime, REQUIRED)

**Constraints:**
```cypher
CREATE CONSTRAINT transaction_id_unique IF NOT EXISTS FOR (t:Transaction) REQUIRE t.transaction_id IS UNIQUE;
```

**Indexes:**
```cypher
CREATE INDEX transaction_date_idx IF NOT EXISTS FOR (t:Transaction) ON (t.transaction_date);
CREATE INDEX transaction_type_idx IF NOT EXISTS FOR (t:Transaction) ON (t.transaction_type);
CREATE INDEX transaction_recording_idx IF NOT EXISTS FOR (t:Transaction) ON (t.recording_number);
```

---

### 2.4 Document
Represents legal documents (deeds, titles, mortgages, liens).

**Properties:**
- `document_id` (String, UNIQUE, REQUIRED)
- `document_type` (String, REQUIRED) - e.g., "DEED", "TITLE", "MORTGAGE", "LIEN", "RELEASE"
- `document_number` (String, INDEXED)
- `filing_date` (DateTime, REQUIRED, INDEXED)
- `effective_date` (DateTime)
- `expiration_date` (DateTime)
- `file_path` (String) - Path to scanned document
- `hash` (String) - Document hash for integrity
- `notes` (String)
- `created_at` (DateTime, REQUIRED)
- `updated_at` (DateTime, REQUIRED)

**Constraints:**
```cypher
CREATE CONSTRAINT document_id_unique IF NOT EXISTS FOR (d:Document) REQUIRE d.document_id IS UNIQUE;
```

**Indexes:**
```cypher
CREATE INDEX document_type_idx IF NOT EXISTS FOR (d:Document) ON (d.document_type);
CREATE INDEX document_filing_date_idx IF NOT EXISTS FOR (d:Document) ON (d.filing_date);
CREATE INDEX document_number_idx IF NOT EXISTS FOR (d:Document) ON (d.document_number);
```

---

### 2.5 Event
Represents discrete state change events in the ownership timeline.

**Properties:**
- `event_id` (String, UNIQUE, REQUIRED)
- `event_type` (String, REQUIRED) - e.g., "OWNERSHIP_TRANSFER", "LIEN_FILED", "LIEN_RELEASED"
- `event_timestamp` (DateTime, REQUIRED, INDEXED)
- `description` (String)
- `metadata` (Map) - Flexible JSON metadata
- `created_at` (DateTime, REQUIRED)

**Constraints:**
```cypher
CREATE CONSTRAINT event_id_unique IF NOT EXISTS FOR (e:Event) REQUIRE e.event_id IS UNIQUE;
```

**Indexes:**
```cypher
CREATE INDEX event_type_idx IF NOT EXISTS FOR (e:Event) ON (e.event_type);
CREATE INDEX event_timestamp_idx IF NOT EXISTS FOR (e:Event) ON (e.event_timestamp);
```

---

## 3. RELATIONSHIP TYPES

### 3.1 OWNS (Person → Property)
Represents current or historical ownership.

**Properties:**
- `ownership_id` (String, UNIQUE, REQUIRED)
- `ownership_percentage` (Float, REQUIRED, DEFAULT 100.0) - For co-ownership
- `ownership_type` (String) - e.g., "SOLE", "JOINT_TENANCY", "TENANCY_IN_COMMON"
- `effective_start` (DateTime, REQUIRED, INDEXED)
- `effective_end` (DateTime, INDEXED) - null for active ownership
- `is_active` (Boolean, REQUIRED, INDEXED)
- `created_at` (DateTime, REQUIRED)
- `updated_at` (DateTime, REQUIRED)

**Constraints:**
```cypher
// Enforced at application level: Only one active OWNS relationship per property
```

**Indexes:**
```cypher
CREATE INDEX owns_active_idx IF NOT EXISTS FOR ()-[r:OWNS]->() ON (r.is_active);
CREATE INDEX owns_effective_start_idx IF NOT EXISTS FOR ()-[r:OWNS]->() ON (r.effective_start);
CREATE INDEX owns_effective_end_idx IF NOT EXISTS FOR ()-[r:OWNS]->() ON (r.effective_end);
```

---

### 3.2 TRANSFERRED_VIA (OWNS → Transaction)
Links ownership relationship to the transaction that created it.

**Properties:**
- `role` (String) - "BUYER" or "SELLER"
- `created_at` (DateTime, REQUIRED)

---

### 3.3 DOCUMENTED_BY (Transaction → Document)
Links transactions to their supporting documents.

**Properties:**
- `document_role` (String) - e.g., "PRIMARY", "SUPPORTING", "AMENDMENT"
- `created_at` (DateTime, REQUIRED)

---

### 3.4 AFFECTS (Transaction → Property)
Links transactions to the properties they affect.

**Properties:**
- `impact_type` (String) - e.g., "OWNERSHIP_CHANGE", "LIEN", "ENCUMBRANCE"
- `created_at` (DateTime, REQUIRED)

---

### 3.5 PREVIOUS_OWNER (Person → Person)
Creates a chain of ownership at the person level.

**Properties:**
- `property_id` (String, REQUIRED) - Which property this chain refers to
- `transition_date` (DateTime, REQUIRED)
- `created_at` (DateTime, REQUIRED)

---

### 3.6 TRIGGERED_BY (Event → Transaction)
Links events to the transactions that triggered them.

**Properties:**
- `created_at` (DateTime, REQUIRED)

---

### 3.7 PREVIOUS_EVENT (Event → Event)
Creates a temporal chain of events.

**Properties:**
- `created_at` (DateTime, REQUIRED)

---

### 3.8 EVENT_AFFECTS (Event → Property)
Links events to affected properties.

**Properties:**
- `created_at` (DateTime, REQUIRED)

---

## 4. TEMPORAL MODELING STRATEGY

### 4.1 Bitemporal Design
We use **effective time** (when ownership was actually valid) and **transaction time** (when we recorded it).

- `effective_start` / `effective_end`: Real-world validity period
- `created_at` / `updated_at`: System recording time

### 4.2 Active vs Historical Ownership
- `is_active = true`: Current ownership
- `is_active = false`: Historical ownership
- `effective_end IS NULL`: Active ownership
- `effective_end IS NOT NULL`: Ended ownership

### 4.3 Ownership Closing Strategy
When a new owner acquires a property:
1. Find current OWNS relationship where `is_active = true`
2. Set `effective_end = transaction_date`
3. Set `is_active = false`
4. Create new OWNS relationship with `is_active = true`
5. Create PREVIOUS_OWNER link between old and new owner

---

## 5. OWNERSHIP LINEAGE MODEL

### 5.1 Full Property Lineage
```
(Person:Owner1) -[OWNS {effective_start: T1, effective_end: T2}]-> (Property)
(Person:Owner2) -[OWNS {effective_start: T2, effective_end: T3}]-> (Property)
(Person:Owner3) -[OWNS {effective_start: T3, effective_end: NULL, is_active: true}]-> (Property)

(Owner2) -[PREVIOUS_OWNER {transition_date: T2}]-> (Owner1)
(Owner3) -[PREVIOUS_OWNER {transition_date: T3}]-> (Owner2)
```

### 5.2 Co-Ownership
Multiple concurrent OWNS relationships:
```
(Person:A) -[OWNS {ownership_percentage: 50, effective_start: T1, is_active: true}]-> (Property)
(Person:B) -[OWNS {ownership_percentage: 50, effective_start: T1, is_active: true}]-> (Property)
```

---

## 6. EVENT GRAPH MODEL

### 6.1 Event Chain
Events form a temporal linked list:
```
(Event:E1 {event_timestamp: T1}) -[PREVIOUS_EVENT]-> (Event:E2 {event_timestamp: T2})
(Event:E2) -[PREVIOUS_EVENT]-> (Event:E3 {event_timestamp: T3})
```

### 6.2 Event Causality
```
(Event) -[TRIGGERED_BY]-> (Transaction)
(Event) -[EVENT_AFFECTS]-> (Property)
```

---

## 7. DOCUMENT GRAPH MODEL

### 7.1 Document Traceability
```
(Transaction) -[DOCUMENTED_BY {document_role: "PRIMARY"}]-> (Document:Deed)
(Transaction) -[DOCUMENTED_BY {document_role: "SUPPORTING"}]-> (Document:Title)
```

### 7.2 Document Chains
For amended or superseded documents:
```
(Document:Original) <-[AMENDS]- (Document:Amendment)
(Document:Old) <-[SUPERSEDES]- (Document:New)
```

---

## 8. NAMING CONVENTIONS

### 8.1 Nodes
- PascalCase: `Person`, `Property`, `Transaction`, `Document`, `Event`

### 8.2 Relationships
- SCREAMING_SNAKE_CASE: `OWNS`, `TRANSFERRED_VIA`, `DOCUMENTED_BY`, `PREVIOUS_OWNER`

### 8.3 Properties
- snake_case: `person_id`, `first_name`, `effective_start`, `is_active`

### 8.4 ID Patterns
- `person_id`: `PER-{UUID}`
- `property_id`: `PROP-{UUID}`
- `transaction_id`: `TXN-{UUID}`
- `document_id`: `DOC-{UUID}`
- `event_id`: `EVT-{UUID}`
- `ownership_id`: `OWN-{UUID}`

---

## 9. SCHEMA DIAGRAM (ASCII)

```
┌──────────────┐                    ┌──────────────┐
│    Person    │                    │   Property   │
│──────────────│                    │──────────────│
│ person_id    │                    │ property_id  │
│ first_name   │                    │ address      │
│ last_name    │                    │ city, state  │
│ email        │                    │ parcel_id    │
│ tax_id       │                    │ square_feet  │
└──────┬───────┘                    └──────┬───────┘
       │                                   │
       │        ┌────────────────┐         │
       └────────┤  OWNS (rel)    │─────────┘
                │ ───────────────│
                │ ownership_id   │
                │ effective_start│
                │ effective_end  │
                │ is_active      │
                │ ownership_%    │
                └────────┬───────┘
                         │
                         │ TRANSFERRED_VIA
                         ↓
                ┌────────────────┐
                │  Transaction   │
                │────────────────│
                │ transaction_id │
                │ type           │
                │ date           │
                │ sale_price     │
                └────┬───────────┘
                     │
                     │ DOCUMENTED_BY
                     ↓
                ┌────────────────┐          ┌──────────────┐
                │   Document     │          │    Event     │
                │────────────────│          │──────────────│
                │ document_id    │          │ event_id     │
                │ type           │◄─────────│ type         │
                │ filing_date    │  TRIGGERED_BY timestamp │
                │ file_path      │          │ metadata     │
                └────────────────┘          └──────┬───────┘
                                                   │
                                                   │ PREVIOUS_EVENT
                                                   ↓
                                            (Next Event in chain)

Person ────PREVIOUS_OWNER────► Person
  (creates ownership chain at person level)
```

---

## 10. QUERY OPTIMIZATION GUIDELINES

### 10.1 Index Usage
- Always filter on indexed properties first
- Use `USING INDEX` hint when needed
- Profile queries with `PROFILE` and `EXPLAIN`

### 10.2 Relationship Direction
- Define canonical direction for relationships
- Use `-[]-` for undirected only when necessary

### 10.3 Temporal Queries
```cypher
// Finding active ownership
MATCH (p:Person)-[o:OWNS]->(prop:Property)
WHERE o.is_active = true

// Finding ownership at specific time
MATCH (p:Person)-[o:OWNS]->(prop:Property)
WHERE o.effective_start <= datetime('2023-01-01')
  AND (o.effective_end IS NULL OR o.effective_end > datetime('2023-01-01'))
```

### 10.4 Avoid Cartesian Products
- Always connect patterns with relationships
- Use `WITH` to control cardinality

---

## 11. DATA INTEGRITY RULES

### Application-Level Enforcement:

1. **Single Active Owner**: Only one OWNS relationship with `is_active=true` per property (excluding co-ownership scenarios)
2. **Temporal Consistency**: `effective_start < effective_end` when both are set
3. **Transaction Atomicity**: Ownership transfers must:
   - Close previous ownership
   - Create new ownership
   - Create transaction record
   - Link via TRANSFERRED_VIA
   - Create event
   - All in single transaction

4. **Event Ordering**: Events must maintain chronological order in PREVIOUS_EVENT chain
5. **Document Requirements**: Certain transaction types require specific documents

---

## 12. VERSIONING & AUDITING

All nodes include:
- `created_at`: Immutable creation timestamp
- `updated_at`: Last modification timestamp

For complete audit trail, consider:
- Separate audit log storage
- Event sourcing pattern
- Neo4j change data capture (CDC)

---

## 13. SECURITY CONSIDERATIONS

### 13.1 Sensitive Data
- `tax_id`: Encrypt at application layer
- `sale_price`: Consider access controls
- Document `file_path`: Store securely, reference only

### 13.2 Access Control
Implement role-based access at application layer:
- Public: Basic property info
- Authenticated: Full lineage
- Admin: All data including PII

---

## 14. SCALABILITY PATTERNS

### 14.1 Partitioning Strategy
- Shard by geographic region (state/city)
- Separate active vs archived data
- Use composite databases in Neo4j Enterprise

### 14.2 Caching
- Cache active ownership queries
- Materialize common lineage paths
- Use Redis for hot data

### 14.3 Batch Operations
- Bulk ingestion via APOC procedures
- Use `UNWIND` for batch creates
- Transaction batching (500-1000 records)

---

## END OF SCHEMA SPECIFICATION
