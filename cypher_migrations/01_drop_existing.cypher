// ============================================================================
// Migration 01: DROP EXISTING SCHEMA (OPTIONAL - USE WITH CAUTION)
// ============================================================================
// Run this ONLY if you want to completely reset the database
// WARNING: This will delete ALL data
// ============================================================================

// Drop all constraints
DROP CONSTRAINT person_id_unique IF EXISTS;
DROP CONSTRAINT property_id_unique IF EXISTS;
DROP CONSTRAINT parcel_id_unique IF EXISTS;
DROP CONSTRAINT transaction_id_unique IF EXISTS;
DROP CONSTRAINT document_id_unique IF EXISTS;
DROP CONSTRAINT event_id_unique IF EXISTS;

// Drop all indexes
DROP INDEX person_email_idx IF EXISTS;
DROP INDEX person_tax_id_idx IF EXISTS;
DROP INDEX person_name_idx IF EXISTS;
DROP INDEX property_city_idx IF EXISTS;
DROP INDEX property_state_idx IF EXISTS;
DROP INDEX property_type_idx IF EXISTS;
DROP INDEX property_parcel_idx IF EXISTS;
DROP INDEX transaction_date_idx IF EXISTS;
DROP INDEX transaction_type_idx IF EXISTS;
DROP INDEX transaction_recording_idx IF EXISTS;
DROP INDEX document_type_idx IF EXISTS;
DROP INDEX document_filing_date_idx IF EXISTS;
DROP INDEX document_number_idx IF EXISTS;
DROP INDEX event_type_idx IF EXISTS;
DROP INDEX event_timestamp_idx IF EXISTS;
DROP INDEX owns_active_idx IF EXISTS;
DROP INDEX owns_effective_start_idx IF EXISTS;
DROP INDEX owns_effective_end_idx IF EXISTS;

// Delete all nodes and relationships
MATCH (n)
DETACH DELETE n;

// Verify deletion
MATCH (n)
RETURN count(n) as remaining_nodes;
