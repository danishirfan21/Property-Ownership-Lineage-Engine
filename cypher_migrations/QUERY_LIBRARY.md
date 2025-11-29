# Advanced Cypher Query Library

## TABLE OF CONTENTS
1. [Full Ownership Lineage for Property](#1-full-ownership-lineage-for-property)
2. [All Past Owners](#2-all-past-owners)
3. [All Properties Owned by Person](#3-all-properties-owned-by-person)
4. [Transaction History with Filtering](#4-transaction-history-with-filtering)
5. [Document Traceability](#5-document-traceability)
6. [Event Transitions & Timelines](#6-event-transitions--timelines)
7. [Data Quality Checks](#7-data-quality-checks)
8. [Temporal Queries](#8-temporal-queries)
9. [Complex Aggregations](#9-complex-aggregations)

---

## 1. FULL OWNERSHIP LINEAGE FOR PROPERTY

### Query 1.1: Complete Ownership History (Raw)

```cypher
// Get complete ownership timeline for a property
MATCH (prop:Property {property_id: 'PROP-001'})
MATCH (person:Person)-[owns:OWNS]->(prop)
RETURN
  person.person_id as person_id,
  person.first_name + ' ' + person.last_name as owner_name,
  owns.effective_start as start_date,
  owns.effective_end as end_date,
  owns.is_active as is_active,
  owns.ownership_percentage as percentage
ORDER BY owns.effective_start DESC;
```

### Query 1.2: Complete Ownership History (Optimized)

```cypher
// Optimized version with index hints
MATCH (prop:Property {property_id: $property_id})
MATCH (person:Person)-[owns:OWNS]->(prop)
USING INDEX owns:OWNS(effective_start)
WITH person, owns
ORDER BY owns.effective_start DESC
RETURN
  person.person_id as person_id,
  person.first_name + ' ' + person.last_name as owner_name,
  person.email as email,
  owns.ownership_id as ownership_id,
  owns.effective_start as start_date,
  owns.effective_end as end_date,
  owns.is_active as is_active,
  owns.ownership_percentage as percentage,
  owns.ownership_type as type,
  duration.between(owns.effective_start,
    coalesce(owns.effective_end, datetime())).days as days_owned
LIMIT 100;
```

**Optimization Notes:**
- Uses parameterized query ($property_id)
- USING INDEX hint for effective_start
- WITH clause to sort before RETURN
- LIMIT clause to prevent unbounded results
- coalesce() for active ownerships
- Computed duration field

---

### Query 1.3: Ownership Chain with Transitions

```cypher
// Get ownership chain following PREVIOUS_OWNER relationships
MATCH (prop:Property {property_id: $property_id})
MATCH (current:Person)-[owns:OWNS {is_active: true}]->(prop)
OPTIONAL MATCH path = (current)-[:PREVIOUS_OWNER*]->(previous:Person)
WHERE ALL(rel IN relationships(path) WHERE rel.property_id = $property_id)
WITH current, owns,
     nodes(path) as ownership_chain,
     relationships(path) as transitions
RETURN
  current.first_name + ' ' + current.last_name as current_owner,
  owns.effective_start as current_ownership_start,
  [person IN ownership_chain | person.first_name + ' ' + person.last_name] as previous_owners,
  [trans IN transitions | trans.transition_date] as transition_dates,
  size(ownership_chain) as total_previous_owners;
```

**Features:**
- Follows ownership chain through PREVIOUS_OWNER
- Filters transitions by property_id
- Returns complete lineage in single query
- Counts total transfers

---

## 2. ALL PAST OWNERS

### Query 2.1: Historical Owners Only

```cypher
// Get all historical (non-active) owners
MATCH (prop:Property {property_id: $property_id})
MATCH (person:Person)-[owns:OWNS {is_active: false}]->(prop)
USING INDEX owns:OWNS(is_active)
RETURN
  person.person_id as person_id,
  person.first_name + ' ' + person.last_name as owner_name,
  owns.effective_start as owned_from,
  owns.effective_end as owned_until,
  duration.between(owns.effective_start, owns.effective_end).days as days_owned,
  owns.ownership_percentage as percentage
ORDER BY owns.effective_start DESC;
```

### Query 2.2: Past Owners with Transaction Details

```cypher
// Get past owners with acquisition and disposal transactions
MATCH (prop:Property {property_id: $property_id})
MATCH (person:Person)-[owns:OWNS {is_active: false}]->(prop)
OPTIONAL MATCH (acquire_txn:Transaction)-[:AFFECTS]->(prop)
WHERE acquire_txn.transaction_date = owns.effective_start
OPTIONAL MATCH (dispose_txn:Transaction)-[:AFFECTS]->(prop)
WHERE dispose_txn.transaction_date = owns.effective_end
RETURN
  person.first_name + ' ' + person.last_name as owner_name,
  owns.effective_start as owned_from,
  owns.effective_end as owned_until,
  acquire_txn.transaction_type as how_acquired,
  acquire_txn.sale_price as purchase_price,
  dispose_txn.transaction_type as how_disposed,
  dispose_txn.sale_price as sale_price,
  dispose_txn.sale_price - acquire_txn.sale_price as profit_loss
ORDER BY owns.effective_start DESC;
```

**Features:**
- Links ownership to transactions
- Calculates profit/loss
- Shows acquisition and disposal methods

---

## 3. ALL PROPERTIES OWNED BY PERSON

### Query 3.1: Current Properties

```cypher
// Get all active properties owned by a person
MATCH (person:Person {person_id: $person_id})
MATCH (person)-[owns:OWNS {is_active: true}]->(prop:Property)
RETURN
  prop.property_id as property_id,
  prop.address_line1 as address,
  prop.city as city,
  prop.state as state,
  prop.property_type as type,
  prop.assessed_value as value,
  owns.effective_start as owned_since,
  owns.ownership_percentage as percentage,
  duration.between(owns.effective_start, datetime()).days as days_owned
ORDER BY owns.effective_start DESC;
```

### Query 3.2: All Properties (Current + Historical)

```cypher
// Get all properties ever owned by a person
MATCH (person:Person {person_id: $person_id})
MATCH (person)-[owns:OWNS]->(prop:Property)
OPTIONAL MATCH (txn:Transaction)-[:AFFECTS]->(prop)
WHERE txn.transaction_date = owns.effective_start
RETURN
  prop.property_id as property_id,
  prop.address_line1 + ', ' + prop.city + ', ' + prop.state as full_address,
  prop.property_type as type,
  owns.is_active as currently_owned,
  owns.effective_start as owned_from,
  owns.effective_end as owned_until,
  txn.transaction_type as acquisition_type,
  txn.sale_price as purchase_price,
  CASE
    WHEN owns.is_active THEN duration.between(owns.effective_start, datetime()).days
    ELSE duration.between(owns.effective_start, owns.effective_end).days
  END as days_owned
ORDER BY owns.is_active DESC, owns.effective_start DESC;
```

### Query 3.3: Portfolio Summary

```cypher
// Get portfolio statistics for a person
MATCH (person:Person {person_id: $person_id})
MATCH (person)-[owns:OWNS]->(prop:Property)
WITH person,
     count(DISTINCT prop) as total_properties,
     count(DISTINCT CASE WHEN owns.is_active THEN prop END) as active_properties,
     sum(CASE WHEN owns.is_active THEN prop.assessed_value * owns.ownership_percentage / 100 ELSE 0 END) as total_value,
     collect(DISTINCT prop.state) as states_invested
RETURN
  person.first_name + ' ' + person.last_name as owner_name,
  total_properties,
  active_properties,
  total_properties - active_properties as historical_properties,
  total_value,
  states_invested,
  size(states_invested) as states_count;
```

**Features:**
- Aggregates portfolio statistics
- Calculates total value (weighted by ownership percentage)
- Geographic diversification

---

## 4. TRANSACTION HISTORY WITH FILTERING

### Query 4.1: Transactions by Date Range

```cypher
// Get transactions within date range
MATCH (txn:Transaction)
WHERE txn.transaction_date >= datetime($start_date)
  AND txn.transaction_date <= datetime($end_date)
OPTIONAL MATCH (txn)-[:AFFECTS]->(prop:Property)
OPTIONAL MATCH (txn)-[:DOCUMENTED_BY]->(doc:Document)
USING INDEX txn:Transaction(transaction_date)
RETURN
  txn.transaction_id as transaction_id,
  txn.transaction_type as type,
  txn.transaction_date as date,
  txn.sale_price as price,
  prop.address_line1 as property_address,
  prop.city as city,
  prop.state as state,
  collect(doc.document_type) as documents
ORDER BY txn.transaction_date DESC
LIMIT 100;
```

### Query 4.2: Transactions by Property

```cypher
// Get all transactions affecting a property
MATCH (prop:Property {property_id: $property_id})
MATCH (txn:Transaction)-[:AFFECTS]->(prop)
OPTIONAL MATCH (txn)-[:DOCUMENTED_BY]->(doc:Document)
OPTIONAL MATCH (evt:Event)-[:TRIGGERED_BY]->(txn)
WITH txn, prop,
     collect(DISTINCT doc.document_type) as doc_types,
     collect(DISTINCT evt.event_type) as event_types
ORDER BY txn.transaction_date DESC
RETURN
  txn.transaction_id as transaction_id,
  txn.transaction_type as type,
  txn.transaction_date as date,
  txn.sale_price as price,
  txn.recording_number as recording_number,
  doc_types,
  event_types,
  txn.notes as notes;
```

### Query 4.3: High-Value Transactions

```cypher
// Find transactions above threshold
MATCH (txn:Transaction)
WHERE txn.sale_price >= $min_price
OPTIONAL MATCH (txn)-[:AFFECTS]->(prop:Property)
OPTIONAL MATCH (person:Person)-[owns:OWNS]->(prop)
WHERE owns.effective_start = txn.transaction_date
RETURN
  txn.transaction_id as transaction_id,
  txn.transaction_date as date,
  txn.sale_price as price,
  txn.transaction_type as type,
  prop.address_line1 + ', ' + prop.city as property,
  person.first_name + ' ' + person.last_name as buyer
ORDER BY txn.sale_price DESC
LIMIT 50;
```

**Optimization:**
- Uses index on transaction_date and sale_price
- LIMIT prevents unbounded results
- Parameterized for reusability

---

## 5. DOCUMENT TRACEABILITY

### Query 5.1: Documents for Property

```cypher
// Get all documents related to a property
MATCH (prop:Property {property_id: $property_id})
MATCH (txn:Transaction)-[:AFFECTS]->(prop)
MATCH (txn)-[db:DOCUMENTED_BY]->(doc:Document)
RETURN
  doc.document_id as document_id,
  doc.document_type as type,
  doc.document_number as number,
  doc.filing_date as filed,
  doc.effective_date as effective,
  db.document_role as role,
  txn.transaction_id as transaction_id,
  txn.transaction_type as transaction_type,
  doc.file_path as file_path
ORDER BY doc.filing_date DESC;
```

### Query 5.2: Document Chain (Amendments & Supersedes)

```cypher
// Find document chains (if AMENDS/SUPERSEDES relationships exist)
MATCH (prop:Property {property_id: $property_id})
MATCH (txn:Transaction)-[:AFFECTS]->(prop)
MATCH (txn)-[:DOCUMENTED_BY]->(doc:Document)
OPTIONAL MATCH path = (doc)<-[:AMENDS|SUPERSEDES*]-(amended_doc:Document)
RETURN
  doc.document_id as original_document,
  doc.document_type as type,
  doc.filing_date as filed,
  [d IN nodes(path) | d.document_id] as amendment_chain,
  size(nodes(path)) as total_amendments
ORDER BY doc.filing_date DESC;
```

### Query 5.3: Missing Documents Check

```cypher
// Find transactions without required documents
MATCH (txn:Transaction {transaction_type: 'SALE'})
WHERE NOT EXISTS {
  MATCH (txn)-[:DOCUMENTED_BY]->(:Document {document_type: 'DEED'})
}
OPTIONAL MATCH (txn)-[:AFFECTS]->(prop:Property)
RETURN
  txn.transaction_id as transaction_id,
  txn.transaction_date as date,
  txn.transaction_type as type,
  prop.address_line1 as property,
  'MISSING DEED' as issue
ORDER BY txn.transaction_date DESC;
```

**Data Quality:**
- Identifies incomplete records
- Validates document requirements
- Useful for data cleanup

---

## 6. EVENT TRANSITIONS & TIMELINES

### Query 6.1: Event Timeline for Property

```cypher
// Get chronological event timeline
MATCH (prop:Property {property_id: $property_id})
MATCH (evt:Event)-[:EVENT_AFFECTS]->(prop)
OPTIONAL MATCH (evt)-[:TRIGGERED_BY]->(txn:Transaction)
RETURN
  evt.event_id as event_id,
  evt.event_type as type,
  evt.event_timestamp as timestamp,
  evt.description as description,
  evt.metadata as metadata,
  txn.transaction_id as triggered_by_transaction,
  txn.transaction_type as transaction_type
ORDER BY evt.event_timestamp DESC;
```

### Query 6.2: Event Chain (Following PREVIOUS_EVENT)

```cypher
// Traverse event chain
MATCH (latest:Event)
WHERE NOT EXISTS {
  MATCH (latest)<-[:PREVIOUS_EVENT]-(:Event)
}
MATCH path = (latest)-[:PREVIOUS_EVENT*0..50]->(earlier:Event)
WHERE ANY(rel IN relationships(path) WHERE
  (earlier)-[:EVENT_AFFECTS]->(:Property {property_id: $property_id})
)
RETURN
  [evt IN nodes(path) | {
    event_id: evt.event_id,
    type: evt.event_type,
    timestamp: evt.event_timestamp,
    description: evt.description
  }] as event_chain,
  size(nodes(path)) as chain_length;
```

### Query 6.3: Events Between Dates

```cypher
// Filter events by date range
MATCH (evt:Event)
WHERE evt.event_timestamp >= datetime($start_date)
  AND evt.event_timestamp <= datetime($end_date)
OPTIONAL MATCH (evt)-[:EVENT_AFFECTS]->(prop:Property)
OPTIONAL MATCH (evt)-[:TRIGGERED_BY]->(txn:Transaction)
USING INDEX evt:Event(event_timestamp)
RETURN
  evt.event_type as type,
  evt.event_timestamp as timestamp,
  evt.description as description,
  prop.address_line1 as affected_property,
  txn.transaction_type as transaction_type
ORDER BY evt.event_timestamp DESC
LIMIT 100;
```

---

## 7. DATA QUALITY CHECKS

### Query 7.1: Detect Multiple Active Owners (Data Integrity Issue)

```cypher
// Find properties with multiple active ownerships (should be flagged)
MATCH (prop:Property)
MATCH (person:Person)-[owns:OWNS {is_active: true}]->(prop)
WITH prop, count(person) as active_owner_count, collect(person.person_id) as owners
WHERE active_owner_count > 1
  AND NOT ANY(owns IN [(person)-[o:OWNS {is_active: true}]->(prop) | o]
    WHERE owns.ownership_type IN ['JOINT_TENANCY', 'TENANCY_IN_COMMON'])
RETURN
  prop.property_id as property_id,
  prop.address_line1 as address,
  active_owner_count,
  owners,
  'MULTIPLE_ACTIVE_OWNERS' as issue_type;
```

### Query 7.2: Detect Missing OWNS Relationships

```cypher
// Find properties with no active owner
MATCH (prop:Property)
WHERE NOT EXISTS {
  MATCH (prop)<-[:OWNS {is_active: true}]-(:Person)
}
RETURN
  prop.property_id as property_id,
  prop.address_line1 as address,
  prop.city as city,
  prop.state as state,
  'NO_ACTIVE_OWNER' as issue;
```

### Query 7.3: Detect Temporal Inconsistencies

```cypher
// Find ownership records where effective_end < effective_start
MATCH (person:Person)-[owns:OWNS]->(prop:Property)
WHERE owns.effective_end IS NOT NULL
  AND owns.effective_end < owns.effective_start
RETURN
  person.person_id as person_id,
  prop.property_id as property_id,
  owns.ownership_id as ownership_id,
  owns.effective_start as start,
  owns.effective_end as end,
  'INVALID_DATE_RANGE' as issue;
```

### Query 7.4: Detect Overlapping Ownerships (Same Person)

```cypher
// Find overlapping ownership periods for same person/property
MATCH (person:Person)-[owns1:OWNS]->(prop:Property)
MATCH (person)-[owns2:OWNS]->(prop)
WHERE owns1.ownership_id <> owns2.ownership_id
  AND owns1.effective_start < coalesce(owns2.effective_end, datetime())
  AND coalesce(owns1.effective_end, datetime()) > owns2.effective_start
RETURN
  person.person_id as person_id,
  prop.property_id as property_id,
  owns1.ownership_id as ownership1,
  owns1.effective_start as start1,
  owns1.effective_end as end1,
  owns2.ownership_id as ownership2,
  owns2.effective_start as start2,
  owns2.effective_end as end2,
  'OVERLAPPING_OWNERSHIP' as issue;
```

---

## 8. TEMPORAL QUERIES

### Query 8.1: Ownership at Specific Point in Time

```cypher
// Who owned the property on a specific date?
MATCH (prop:Property {property_id: $property_id})
MATCH (person:Person)-[owns:OWNS]->(prop)
WHERE owns.effective_start <= datetime($query_date)
  AND (owns.effective_end IS NULL OR owns.effective_end > datetime($query_date))
RETURN
  person.person_id as person_id,
  person.first_name + ' ' + person.last_name as owner,
  owns.effective_start as owned_since,
  owns.ownership_percentage as percentage,
  owns.ownership_type as type;
```

### Query 8.2: Reconstruct Historical State

```cypher
// Get snapshot of all properties and owners at specific date
MATCH (person:Person)-[owns:OWNS]->(prop:Property)
WHERE owns.effective_start <= datetime($snapshot_date)
  AND (owns.effective_end IS NULL OR owns.effective_end > datetime($snapshot_date))
RETURN
  person.first_name + ' ' + person.last_name as owner,
  collect({
    property_id: prop.property_id,
    address: prop.address_line1,
    city: prop.city,
    state: prop.state,
    percentage: owns.ownership_percentage
  }) as properties_owned,
  count(prop) as property_count
ORDER BY owner;
```

### Query 8.3: Changes Within Period

```cypher
// Find all ownership changes in date range
MATCH (person:Person)-[owns:OWNS]->(prop:Property)
WHERE (owns.effective_start >= datetime($start_date)
       AND owns.effective_start <= datetime($end_date))
   OR (owns.effective_end >= datetime($start_date)
       AND owns.effective_end <= datetime($end_date))
OPTIONAL MATCH (txn:Transaction)-[:AFFECTS]->(prop)
WHERE txn.transaction_date >= datetime($start_date)
  AND txn.transaction_date <= datetime($end_date)
RETURN
  prop.address_line1 as property,
  person.first_name + ' ' + person.last_name as person,
  owns.effective_start as start,
  owns.effective_end as end,
  owns.is_active as currently_active,
  txn.transaction_type as transaction_type,
  txn.sale_price as price
ORDER BY owns.effective_start DESC;
```

---

## 9. COMPLEX AGGREGATIONS

### Query 9.1: Market Activity by State

```cypher
// Aggregate transaction volume by state
MATCH (txn:Transaction)-[:AFFECTS]->(prop:Property)
WHERE txn.transaction_date >= datetime($start_date)
  AND txn.transaction_date <= datetime($end_date)
  AND txn.sale_price IS NOT NULL
WITH prop.state as state,
     count(txn) as transaction_count,
     sum(txn.sale_price) as total_volume,
     avg(txn.sale_price) as avg_price,
     min(txn.sale_price) as min_price,
     max(txn.sale_price) as max_price
RETURN
  state,
  transaction_count,
  total_volume,
  avg_price,
  min_price,
  max_price
ORDER BY total_volume DESC;
```

### Query 9.2: Average Ownership Duration

```cypher
// Calculate average holding period
MATCH (person:Person)-[owns:OWNS {is_active: false}]->(prop:Property)
WITH duration.between(owns.effective_start, owns.effective_end).days as days_held,
     person, prop
RETURN
  avg(days_held) as avg_days_held,
  min(days_held) as min_days_held,
  max(days_held) as max_days_held,
  percentileCont(days_held, 0.5) as median_days_held,
  count(*) as total_closed_ownerships;
```

### Query 9.3: Person Network Analysis

```cypher
// Find people who have traded properties with each other
MATCH (p1:Person)-[:PREVIOUS_OWNER]->(p2:Person)
WITH p1, p2, count(*) as transactions_between
WHERE transactions_between > 0
RETURN
  p1.first_name + ' ' + p1.last_name as person1,
  p2.first_name + ' ' + p2.last_name as person2,
  transactions_between,
  'TRADING_PARTNERS' as relationship_type
ORDER BY transactions_between DESC
LIMIT 20;
```

---

## 10. PERFORMANCE PROFILING

### How to Profile Queries

```cypher
// Use PROFILE to see execution plan with actual row counts
PROFILE
MATCH (prop:Property {property_id: $property_id})
MATCH (person:Person)-[owns:OWNS]->(prop)
RETURN person, owns
ORDER BY owns.effective_start DESC;

// Use EXPLAIN to see planned execution without running
EXPLAIN
MATCH (prop:Property {property_id: $property_id})
MATCH (person:Person)-[owns:OWNS]->(prop)
RETURN person, owns;
```

### Optimization Checklist

✅ **Always use:**
- Parameterized queries ($param_name)
- Index hints (USING INDEX) when applicable
- LIMIT clauses for unbounded results
- Relationship direction (unless truly bidirectional needed)

✅ **Avoid:**
- SELECT * equivalents (return only needed fields)
- Cartesian products (unconnected patterns)
- Large OPTIONAL MATCH chains
- String concatenation in WHERE clauses

✅ **Index Strategy:**
- Index on frequently filtered properties
- Unique constraints automatically create indexes
- Relationship property indexes for temporal queries
- Composite indexes for multi-property filters

---

## END OF QUERY LIBRARY
