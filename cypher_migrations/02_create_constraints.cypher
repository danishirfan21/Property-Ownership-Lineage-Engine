// ============================================================================
// Migration 02: CREATE CONSTRAINTS
// ============================================================================
// Creates all uniqueness constraints for the schema
// Run this BEFORE creating indexes
// ============================================================================

// Person Constraints
CREATE CONSTRAINT person_id_unique IF NOT EXISTS
FOR (p:Person)
REQUIRE p.person_id IS UNIQUE;

// Property Constraints
CREATE CONSTRAINT property_id_unique IF NOT EXISTS
FOR (p:Property)
REQUIRE p.property_id IS UNIQUE;

CREATE CONSTRAINT parcel_id_unique IF NOT EXISTS
FOR (p:Property)
REQUIRE p.parcel_id IS UNIQUE;

// Transaction Constraints
CREATE CONSTRAINT transaction_id_unique IF NOT EXISTS
FOR (t:Transaction)
REQUIRE t.transaction_id IS UNIQUE;

// Document Constraints
CREATE CONSTRAINT document_id_unique IF NOT EXISTS
FOR (d:Document)
REQUIRE d.document_id IS UNIQUE;

// Event Constraints
CREATE CONSTRAINT event_id_unique IF NOT EXISTS
FOR (e:Event)
REQUIRE e.event_id IS UNIQUE;

// Verify constraints created
SHOW CONSTRAINTS;
