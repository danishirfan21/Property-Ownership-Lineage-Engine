// ============================================================================
// Migration 03: CREATE INDEXES
// ============================================================================
// Creates all performance indexes for the schema
// Run this AFTER creating constraints
// ============================================================================

// Person Indexes
CREATE INDEX person_email_idx IF NOT EXISTS
FOR (p:Person)
ON (p.email);

CREATE INDEX person_tax_id_idx IF NOT EXISTS
FOR (p:Person)
ON (p.tax_id);

CREATE INDEX person_name_idx IF NOT EXISTS
FOR (p:Person)
ON (p.last_name, p.first_name);

// Property Indexes
CREATE INDEX property_city_idx IF NOT EXISTS
FOR (p:Property)
ON (p.city);

CREATE INDEX property_state_idx IF NOT EXISTS
FOR (p:Property)
ON (p.state);

CREATE INDEX property_type_idx IF NOT EXISTS
FOR (p:Property)
ON (p.property_type);

CREATE INDEX property_parcel_idx IF NOT EXISTS
FOR (p:Property)
ON (p.parcel_id);

// Transaction Indexes
CREATE INDEX transaction_date_idx IF NOT EXISTS
FOR (t:Transaction)
ON (t.transaction_date);

CREATE INDEX transaction_type_idx IF NOT EXISTS
FOR (t:Transaction)
ON (t.transaction_type);

CREATE INDEX transaction_recording_idx IF NOT EXISTS
FOR (t:Transaction)
ON (t.recording_number);

// Document Indexes
CREATE INDEX document_type_idx IF NOT EXISTS
FOR (d:Document)
ON (d.document_type);

CREATE INDEX document_filing_date_idx IF NOT EXISTS
FOR (d:Document)
ON (d.filing_date);

CREATE INDEX document_number_idx IF NOT EXISTS
FOR (d:Document)
ON (d.document_number);

// Event Indexes
CREATE INDEX event_type_idx IF NOT EXISTS
FOR (e:Event)
ON (e.event_type);

CREATE INDEX event_timestamp_idx IF NOT EXISTS
FOR (e:Event)
ON (e.event_timestamp);

// Relationship Indexes (OWNS)
CREATE INDEX owns_active_idx IF NOT EXISTS
FOR ()-[r:OWNS]->()
ON (r.is_active);

CREATE INDEX owns_effective_start_idx IF NOT EXISTS
FOR ()-[r:OWNS]->()
ON (r.effective_start);

CREATE INDEX owns_effective_end_idx IF NOT EXISTS
FOR ()-[r:OWNS]->()
ON (r.effective_end);

// Verify indexes created
SHOW INDEXES;
