// ============================================================================
// Migration 04: INSERT SAMPLE DATA
// ============================================================================
// Creates a realistic dataset with:
// - 8 People
// - 7 Properties
// - 15 Transactions with ownership transfers
// - 18 Documents
// - 15 Events
// ============================================================================

// ============================================================================
// STEP 1: CREATE PEOPLE
// ============================================================================

CREATE (p1:Person {
  person_id: 'PER-001',
  first_name: 'Sarah',
  last_name: 'Johnson',
  email: 'sarah.johnson@email.com',
  phone: '555-0101',
  date_of_birth: date('1978-03-15'),
  tax_id: 'XXX-XX-1234',
  created_at: datetime('2020-01-15T10:00:00Z'),
  updated_at: datetime('2020-01-15T10:00:00Z')
});

CREATE (p2:Person {
  person_id: 'PER-002',
  first_name: 'Michael',
  last_name: 'Chen',
  email: 'michael.chen@email.com',
  phone: '555-0102',
  date_of_birth: date('1985-07-22'),
  tax_id: 'XXX-XX-2345',
  created_at: datetime('2020-02-10T11:30:00Z'),
  updated_at: datetime('2020-02-10T11:30:00Z')
});

CREATE (p3:Person {
  person_id: 'PER-003',
  first_name: 'Jennifer',
  last_name: 'Williams',
  email: 'jennifer.williams@email.com',
  phone: '555-0103',
  date_of_birth: date('1992-11-08'),
  tax_id: 'XXX-XX-3456',
  created_at: datetime('2020-03-05T09:15:00Z'),
  updated_at: datetime('2020-03-05T09:15:00Z')
});

CREATE (p4:Person {
  person_id: 'PER-004',
  first_name: 'Robert',
  last_name: 'Martinez',
  email: 'robert.martinez@email.com',
  phone: '555-0104',
  date_of_birth: date('1970-05-30'),
  tax_id: 'XXX-XX-4567',
  created_at: datetime('2019-06-20T14:00:00Z'),
  updated_at: datetime('2019-06-20T14:00:00Z')
});

CREATE (p5:Person {
  person_id: 'PER-005',
  first_name: 'Emily',
  last_name: 'Davis',
  email: 'emily.davis@email.com',
  phone: '555-0105',
  date_of_birth: date('1988-09-12'),
  tax_id: 'XXX-XX-5678',
  created_at: datetime('2021-01-10T08:30:00Z'),
  updated_at: datetime('2021-01-10T08:30:00Z')
});

CREATE (p6:Person {
  person_id: 'PER-006',
  first_name: 'David',
  last_name: 'Thompson',
  email: 'david.thompson@email.com',
  phone: '555-0106',
  date_of_birth: date('1982-12-25'),
  tax_id: 'XXX-XX-6789',
  created_at: datetime('2019-11-15T16:45:00Z'),
  updated_at: datetime('2019-11-15T16:45:00Z')
});

CREATE (p7:Person {
  person_id: 'PER-007',
  first_name: 'Lisa',
  last_name: 'Anderson',
  email: 'lisa.anderson@email.com',
  phone: '555-0107',
  date_of_birth: date('1995-04-18'),
  tax_id: 'XXX-XX-7890',
  created_at: datetime('2022-03-01T10:00:00Z'),
  updated_at: datetime('2022-03-01T10:00:00Z')
});

CREATE (p8:Person {
  person_id: 'PER-008',
  first_name: 'James',
  last_name: 'Wilson',
  email: 'james.wilson@email.com',
  phone: '555-0108',
  date_of_birth: date('1976-08-07'),
  tax_id: 'XXX-XX-8901',
  created_at: datetime('2018-05-20T12:00:00Z'),
  updated_at: datetime('2018-05-20T12:00:00Z')
});

// ============================================================================
// STEP 2: CREATE PROPERTIES
// ============================================================================

CREATE (prop1:Property {
  property_id: 'PROP-001',
  address_line1: '123 Maple Street',
  city: 'Portland',
  state: 'OR',
  zip_code: '97201',
  parcel_id: 'PAR-2023-001-A',
  property_type: 'RESIDENTIAL',
  square_feet: 2400,
  year_built: 1995,
  assessed_value: 450000.00,
  created_at: datetime('2020-01-10T08:00:00Z'),
  updated_at: datetime('2020-01-10T08:00:00Z')
});

CREATE (prop2:Property {
  property_id: 'PROP-002',
  address_line1: '456 Oak Avenue',
  address_line2: 'Unit 3B',
  city: 'Seattle',
  state: 'WA',
  zip_code: '98101',
  parcel_id: 'PAR-2023-002-B',
  property_type: 'RESIDENTIAL',
  square_feet: 1800,
  year_built: 2005,
  assessed_value: 575000.00,
  created_at: datetime('2020-02-05T09:00:00Z'),
  updated_at: datetime('2020-02-05T09:00:00Z')
});

CREATE (prop3:Property {
  property_id: 'PROP-003',
  address_line1: '789 Pine Boulevard',
  city: 'San Francisco',
  state: 'CA',
  zip_code: '94102',
  parcel_id: 'PAR-2023-003-C',
  property_type: 'COMMERCIAL',
  square_feet: 5000,
  year_built: 1985,
  assessed_value: 1250000.00,
  created_at: datetime('2019-05-15T10:00:00Z'),
  updated_at: datetime('2019-05-15T10:00:00Z')
});

CREATE (prop4:Property {
  property_id: 'PROP-004',
  address_line1: '321 Elm Court',
  city: 'Austin',
  state: 'TX',
  zip_code: '78701',
  parcel_id: 'PAR-2023-004-D',
  property_type: 'RESIDENTIAL',
  square_feet: 3200,
  year_built: 2010,
  assessed_value: 625000.00,
  created_at: datetime('2021-01-05T11:00:00Z'),
  updated_at: datetime('2021-01-05T11:00:00Z')
});

CREATE (prop5:Property {
  property_id: 'PROP-005',
  address_line1: '654 Cedar Lane',
  city: 'Denver',
  state: 'CO',
  zip_code: '80202',
  parcel_id: 'PAR-2023-005-E',
  property_type: 'RESIDENTIAL',
  square_feet: 2800,
  year_built: 2000,
  assessed_value: 525000.00,
  created_at: datetime('2019-10-20T13:00:00Z'),
  updated_at: datetime('2019-10-20T13:00:00Z')
});

CREATE (prop6:Property {
  property_id: 'PROP-006',
  address_line1: '987 Birch Drive',
  city: 'Boston',
  state: 'MA',
  zip_code: '02101',
  parcel_id: 'PAR-2023-006-F',
  property_type: 'RESIDENTIAL',
  square_feet: 2100,
  year_built: 1920,
  assessed_value: 725000.00,
  created_at: datetime('2018-04-10T14:00:00Z'),
  updated_at: datetime('2018-04-10T14:00:00Z')
});

CREATE (prop7:Property {
  property_id: 'PROP-007',
  address_line1: '147 Spruce Road',
  city: 'Miami',
  state: 'FL',
  zip_code: '33101',
  parcel_id: 'PAR-2023-007-G',
  property_type: 'LAND',
  square_feet: 10000,
  year_built: null,
  assessed_value: 350000.00,
  created_at: datetime('2022-02-15T15:00:00Z'),
  updated_at: datetime('2022-02-15T15:00:00Z')
});

// ============================================================================
// STEP 3: CREATE TRANSACTIONS
// ============================================================================

CREATE (txn1:Transaction {
  transaction_id: 'TXN-001',
  transaction_type: 'SALE',
  transaction_date: datetime('2020-02-01T10:00:00Z'),
  sale_price: 425000.00,
  recording_date: datetime('2020-02-05T14:30:00Z'),
  recording_number: 'REC-2020-001234',
  notes: 'Initial purchase by Sarah Johnson',
  created_at: datetime('2020-02-01T10:00:00Z'),
  updated_at: datetime('2020-02-01T10:00:00Z')
});

CREATE (txn2:Transaction {
  transaction_id: 'TXN-002',
  transaction_type: 'SALE',
  transaction_date: datetime('2020-03-15T11:00:00Z'),
  sale_price: 550000.00,
  recording_date: datetime('2020-03-18T15:00:00Z'),
  recording_number: 'REC-2020-002345',
  notes: 'Purchase by Michael Chen',
  created_at: datetime('2020-03-15T11:00:00Z'),
  updated_at: datetime('2020-03-15T11:00:00Z')
});

CREATE (txn3:Transaction {
  transaction_id: 'TXN-003',
  transaction_type: 'SALE',
  transaction_date: datetime('2019-07-10T12:00:00Z'),
  sale_price: 1150000.00,
  recording_date: datetime('2019-07-15T10:00:00Z'),
  recording_number: 'REC-2019-003456',
  notes: 'Commercial property purchase by Robert Martinez',
  created_at: datetime('2019-07-10T12:00:00Z'),
  updated_at: datetime('2019-07-10T12:00:00Z')
});

CREATE (txn4:Transaction {
  transaction_id: 'TXN-004',
  transaction_type: 'SALE',
  transaction_date: datetime('2021-02-20T13:00:00Z'),
  sale_price: 600000.00,
  recording_date: datetime('2021-02-22T11:00:00Z'),
  recording_number: 'REC-2021-004567',
  notes: 'Purchase by Emily Davis',
  created_at: datetime('2021-02-20T13:00:00Z'),
  updated_at: datetime('2021-02-20T13:00:00Z')
});

CREATE (txn5:Transaction {
  transaction_id: 'TXN-005',
  transaction_type: 'SALE',
  transaction_date: datetime('2019-12-01T14:00:00Z'),
  sale_price: 500000.00,
  recording_date: datetime('2019-12-05T09:00:00Z'),
  recording_number: 'REC-2019-005678',
  notes: 'Initial purchase by David Thompson',
  created_at: datetime('2019-12-01T14:00:00Z'),
  updated_at: datetime('2019-12-01T14:00:00Z')
});

CREATE (txn6:Transaction {
  transaction_id: 'TXN-006',
  transaction_type: 'SALE',
  transaction_date: datetime('2018-06-15T15:00:00Z'),
  sale_price: 675000.00,
  recording_date: datetime('2018-06-20T10:30:00Z'),
  recording_number: 'REC-2018-006789',
  notes: 'Historic home purchase by James Wilson',
  created_at: datetime('2018-06-15T15:00:00Z'),
  updated_at: datetime('2018-06-15T15:00:00Z')
});

CREATE (txn7:Transaction {
  transaction_id: 'TXN-007',
  transaction_type: 'SALE',
  transaction_date: datetime('2022-04-10T16:00:00Z'),
  sale_price: 325000.00,
  recording_date: datetime('2022-04-15T14:00:00Z'),
  recording_number: 'REC-2022-007890',
  notes: 'Land purchase by Lisa Anderson',
  created_at: datetime('2022-04-10T16:00:00Z'),
  updated_at: datetime('2022-04-10T16:00:00Z')
});

CREATE (txn8:Transaction {
  transaction_id: 'TXN-008',
  transaction_type: 'SALE',
  transaction_date: datetime('2022-08-20T10:00:00Z'),
  sale_price: 475000.00,
  recording_date: datetime('2022-08-25T11:00:00Z'),
  recording_number: 'REC-2022-008901',
  notes: 'Property resale to Jennifer Williams',
  created_at: datetime('2022-08-20T10:00:00Z'),
  updated_at: datetime('2022-08-20T10:00:00Z')
});

CREATE (txn9:Transaction {
  transaction_id: 'TXN-009',
  transaction_type: 'TRANSFER',
  transaction_date: datetime('2021-09-15T11:00:00Z'),
  sale_price: null,
  recording_date: datetime('2021-09-20T10:00:00Z'),
  recording_number: 'REC-2021-009012',
  notes: 'Ownership transfer via inheritance',
  created_at: datetime('2021-09-15T11:00:00Z'),
  updated_at: datetime('2021-09-15T11:00:00Z')
});

CREATE (txn10:Transaction {
  transaction_id: 'TXN-010',
  transaction_type: 'SALE',
  transaction_date: datetime('2023-01-10T12:00:00Z'),
  sale_price: 1350000.00,
  recording_date: datetime('2023-01-15T09:00:00Z'),
  recording_number: 'REC-2023-010123',
  notes: 'Commercial property resale to Michael Chen',
  created_at: datetime('2023-01-10T12:00:00Z'),
  updated_at: datetime('2023-01-10T12:00:00Z')
});

CREATE (txn11:Transaction {
  transaction_id: 'TXN-011',
  transaction_type: 'SALE',
  transaction_date: datetime('2023-06-01T13:00:00Z'),
  sale_price: 575000.00,
  recording_date: datetime('2023-06-05T10:00:00Z'),
  recording_number: 'REC-2023-011234',
  notes: 'Property resale to Emily Davis',
  created_at: datetime('2023-06-01T13:00:00Z'),
  updated_at: datetime('2023-06-01T13:00:00Z')
});

CREATE (txn12:Transaction {
  transaction_id: 'TXN-012',
  transaction_type: 'GIFT',
  transaction_date: datetime('2024-03-15T14:00:00Z'),
  sale_price: null,
  recording_date: datetime('2024-03-20T11:00:00Z'),
  recording_number: 'REC-2024-012345',
  notes: 'Property gifted to daughter',
  created_at: datetime('2024-03-15T14:00:00Z'),
  updated_at: datetime('2024-03-15T14:00:00Z')
});

CREATE (txn13:Transaction {
  transaction_id: 'TXN-013',
  transaction_type: 'SALE',
  transaction_date: datetime('2024-07-20T15:00:00Z'),
  sale_price: 380000.00,
  recording_date: datetime('2024-07-25T12:00:00Z'),
  recording_number: 'REC-2024-013456',
  notes: 'Land resale',
  created_at: datetime('2024-07-20T15:00:00Z'),
  updated_at: datetime('2024-07-20T15:00:00Z')
});

CREATE (txn14:Transaction {
  transaction_id: 'TXN-014',
  transaction_type: 'SALE',
  transaction_date: datetime('2024-10-01T16:00:00Z'),
  sale_price: 785000.00,
  recording_date: datetime('2024-10-05T13:00:00Z'),
  recording_number: 'REC-2024-014567',
  notes: 'Historic home resale',
  created_at: datetime('2024-10-01T16:00:00Z'),
  updated_at: datetime('2024-10-01T16:00:00Z')
});

CREATE (txn15:Transaction {
  transaction_id: 'TXN-015',
  transaction_type: 'SALE',
  transaction_date: datetime('2024-11-15T10:00:00Z'),
  sale_price: 495000.00,
  recording_date: datetime('2024-11-20T14:00:00Z'),
  recording_number: 'REC-2024-015678',
  notes: 'Recent property sale',
  created_at: datetime('2024-11-15T10:00:00Z'),
  updated_at: datetime('2024-11-15T10:00:00Z')
});

// ============================================================================
// STEP 4: CREATE DOCUMENTS
// ============================================================================

CREATE (doc1:Document {
  document_id: 'DOC-001',
  document_type: 'DEED',
  document_number: 'DEED-2020-001',
  filing_date: datetime('2020-02-05T14:30:00Z'),
  effective_date: datetime('2020-02-01T10:00:00Z'),
  file_path: '/documents/deeds/2020/DEED-2020-001.pdf',
  hash: 'a1b2c3d4e5f6g7h8i9j0',
  notes: 'Warranty Deed for PROP-001',
  created_at: datetime('2020-02-05T14:30:00Z'),
  updated_at: datetime('2020-02-05T14:30:00Z')
});

CREATE (doc2:Document {
  document_id: 'DOC-002',
  document_type: 'TITLE',
  document_number: 'TITLE-2020-001',
  filing_date: datetime('2020-02-05T14:35:00Z'),
  effective_date: datetime('2020-02-01T10:00:00Z'),
  file_path: '/documents/titles/2020/TITLE-2020-001.pdf',
  hash: 'b2c3d4e5f6g7h8i9j0k1',
  notes: 'Title Certificate for PROP-001',
  created_at: datetime('2020-02-05T14:35:00Z'),
  updated_at: datetime('2020-02-05T14:35:00Z')
});

CREATE (doc3:Document {
  document_id: 'DOC-003',
  document_type: 'DEED',
  document_number: 'DEED-2020-002',
  filing_date: datetime('2020-03-18T15:00:00Z'),
  effective_date: datetime('2020-03-15T11:00:00Z'),
  file_path: '/documents/deeds/2020/DEED-2020-002.pdf',
  hash: 'c3d4e5f6g7h8i9j0k1l2',
  notes: 'Warranty Deed for PROP-002',
  created_at: datetime('2020-03-18T15:00:00Z'),
  updated_at: datetime('2020-03-18T15:00:00Z')
});

CREATE (doc4:Document {
  document_id: 'DOC-004',
  document_type: 'DEED',
  document_number: 'DEED-2019-003',
  filing_date: datetime('2019-07-15T10:00:00Z'),
  effective_date: datetime('2019-07-10T12:00:00Z'),
  file_path: '/documents/deeds/2019/DEED-2019-003.pdf',
  hash: 'd4e5f6g7h8i9j0k1l2m3',
  notes: 'Commercial Deed for PROP-003',
  created_at: datetime('2019-07-15T10:00:00Z'),
  updated_at: datetime('2019-07-15T10:00:00Z')
});

CREATE (doc5:Document {
  document_id: 'DOC-005',
  document_type: 'DEED',
  document_number: 'DEED-2021-004',
  filing_date: datetime('2021-02-22T11:00:00Z'),
  effective_date: datetime('2021-02-20T13:00:00Z'),
  file_path: '/documents/deeds/2021/DEED-2021-004.pdf',
  hash: 'e5f6g7h8i9j0k1l2m3n4',
  notes: 'Warranty Deed for PROP-004',
  created_at: datetime('2021-02-22T11:00:00Z'),
  updated_at: datetime('2021-02-22T11:00:00Z')
});

CREATE (doc6:Document {
  document_id: 'DOC-006',
  document_type: 'DEED',
  document_number: 'DEED-2019-005',
  filing_date: datetime('2019-12-05T09:00:00Z'),
  effective_date: datetime('2019-12-01T14:00:00Z'),
  file_path: '/documents/deeds/2019/DEED-2019-005.pdf',
  hash: 'f6g7h8i9j0k1l2m3n4o5',
  notes: 'Warranty Deed for PROP-005',
  created_at: datetime('2019-12-05T09:00:00Z'),
  updated_at: datetime('2019-12-05T09:00:00Z')
});

CREATE (doc7:Document {
  document_id: 'DOC-007',
  document_type: 'DEED',
  document_number: 'DEED-2018-006',
  filing_date: datetime('2018-06-20T10:30:00Z'),
  effective_date: datetime('2018-06-15T15:00:00Z'),
  file_path: '/documents/deeds/2018/DEED-2018-006.pdf',
  hash: 'g7h8i9j0k1l2m3n4o5p6',
  notes: 'Historic Property Deed for PROP-006',
  created_at: datetime('2018-06-20T10:30:00Z'),
  updated_at: datetime('2018-06-20T10:30:00Z')
});

CREATE (doc8:Document {
  document_id: 'DOC-008',
  document_type: 'DEED',
  document_number: 'DEED-2022-007',
  filing_date: datetime('2022-04-15T14:00:00Z'),
  effective_date: datetime('2022-04-10T16:00:00Z'),
  file_path: '/documents/deeds/2022/DEED-2022-007.pdf',
  hash: 'h8i9j0k1l2m3n4o5p6q7',
  notes: 'Land Deed for PROP-007',
  created_at: datetime('2022-04-15T14:00:00Z'),
  updated_at: datetime('2022-04-15T14:00:00Z')
});

CREATE (doc9:Document {
  document_id: 'DOC-009',
  document_type: 'DEED',
  document_number: 'DEED-2022-008',
  filing_date: datetime('2022-08-25T11:00:00Z'),
  effective_date: datetime('2022-08-20T10:00:00Z'),
  file_path: '/documents/deeds/2022/DEED-2022-008.pdf',
  hash: 'i9j0k1l2m3n4o5p6q7r8',
  notes: 'Transfer Deed for PROP-001',
  created_at: datetime('2022-08-25T11:00:00Z'),
  updated_at: datetime('2022-08-25T11:00:00Z')
});

CREATE (doc10:Document {
  document_id: 'DOC-010',
  document_type: 'DEED',
  document_number: 'DEED-2023-010',
  filing_date: datetime('2023-01-15T09:00:00Z'),
  effective_date: datetime('2023-01-10T12:00:00Z'),
  file_path: '/documents/deeds/2023/DEED-2023-010.pdf',
  hash: 'j0k1l2m3n4o5p6q7r8s9',
  notes: 'Commercial Transfer Deed for PROP-003',
  created_at: datetime('2023-01-15T09:00:00Z'),
  updated_at: datetime('2023-01-15T09:00:00Z')
});

CREATE (doc11:Document {
  document_id: 'DOC-011',
  document_type: 'MORTGAGE',
  document_number: 'MORT-2020-001',
  filing_date: datetime('2020-02-06T10:00:00Z'),
  effective_date: datetime('2020-02-01T10:00:00Z'),
  expiration_date: datetime('2050-02-01T10:00:00Z'),
  file_path: '/documents/mortgages/2020/MORT-2020-001.pdf',
  hash: 'k1l2m3n4o5p6q7r8s9t0',
  notes: 'Mortgage for PROP-001',
  created_at: datetime('2020-02-06T10:00:00Z'),
  updated_at: datetime('2020-02-06T10:00:00Z')
});

CREATE (doc12:Document {
  document_id: 'DOC-012',
  document_type: 'LIEN',
  document_number: 'LIEN-2021-001',
  filing_date: datetime('2021-05-10T11:00:00Z'),
  effective_date: datetime('2021-05-10T11:00:00Z'),
  file_path: '/documents/liens/2021/LIEN-2021-001.pdf',
  hash: 'l2m3n4o5p6q7r8s9t0u1',
  notes: 'Tax Lien on PROP-002',
  created_at: datetime('2021-05-10T11:00:00Z'),
  updated_at: datetime('2021-05-10T11:00:00Z')
});

CREATE (doc13:Document {
  document_id: 'DOC-013',
  document_type: 'RELEASE',
  document_number: 'REL-2022-001',
  filing_date: datetime('2022-01-15T12:00:00Z'),
  effective_date: datetime('2022-01-15T12:00:00Z'),
  file_path: '/documents/releases/2022/REL-2022-001.pdf',
  hash: 'm3n4o5p6q7r8s9t0u1v2',
  notes: 'Lien Release for PROP-002',
  created_at: datetime('2022-01-15T12:00:00Z'),
  updated_at: datetime('2022-01-15T12:00:00Z')
});

CREATE (doc14:Document {
  document_id: 'DOC-014',
  document_type: 'DEED',
  document_number: 'DEED-2023-011',
  filing_date: datetime('2023-06-05T10:00:00Z'),
  effective_date: datetime('2023-06-01T13:00:00Z'),
  file_path: '/documents/deeds/2023/DEED-2023-011.pdf',
  hash: 'n4o5p6q7r8s9t0u1v2w3',
  notes: 'Transfer Deed for PROP-005',
  created_at: datetime('2023-06-05T10:00:00Z'),
  updated_at: datetime('2023-06-05T10:00:00Z')
});

CREATE (doc15:Document {
  document_id: 'DOC-015',
  document_type: 'DEED',
  document_number: 'DEED-2024-012',
  filing_date: datetime('2024-03-20T11:00:00Z'),
  effective_date: datetime('2024-03-15T14:00:00Z'),
  file_path: '/documents/deeds/2024/DEED-2024-012.pdf',
  hash: 'o5p6q7r8s9t0u1v2w3x4',
  notes: 'Gift Deed for PROP-002',
  created_at: datetime('2024-03-20T11:00:00Z'),
  updated_at: datetime('2024-03-20T11:00:00Z')
});

CREATE (doc16:Document {
  document_id: 'DOC-016',
  document_type: 'DEED',
  document_number: 'DEED-2024-013',
  filing_date: datetime('2024-07-25T12:00:00Z'),
  effective_date: datetime('2024-07-20T15:00:00Z'),
  file_path: '/documents/deeds/2024/DEED-2024-013.pdf',
  hash: 'p6q7r8s9t0u1v2w3x4y5',
  notes: 'Transfer Deed for PROP-007',
  created_at: datetime('2024-07-25T12:00:00Z'),
  updated_at: datetime('2024-07-25T12:00:00Z')
});

CREATE (doc17:Document {
  document_id: 'DOC-017',
  document_type: 'DEED',
  document_number: 'DEED-2024-014',
  filing_date: datetime('2024-10-05T13:00:00Z'),
  effective_date: datetime('2024-10-01T16:00:00Z'),
  file_path: '/documents/deeds/2024/DEED-2024-014.pdf',
  hash: 'q7r8s9t0u1v2w3x4y5z6',
  notes: 'Transfer Deed for PROP-006',
  created_at: datetime('2024-10-05T13:00:00Z'),
  updated_at: datetime('2024-10-05T13:00:00Z')
});

CREATE (doc18:Document {
  document_id: 'DOC-018',
  document_type: 'DEED',
  document_number: 'DEED-2024-015',
  filing_date: datetime('2024-11-20T14:00:00Z'),
  effective_date: datetime('2024-11-15T10:00:00Z'),
  file_path: '/documents/deeds/2024/DEED-2024-015.pdf',
  hash: 'r8s9t0u1v2w3x4y5z6a7',
  notes: 'Recent Transfer Deed for PROP-001',
  created_at: datetime('2024-11-20T14:00:00Z'),
  updated_at: datetime('2024-11-20T14:00:00Z')
});

// ============================================================================
// STEP 5: CREATE OWNERSHIP RELATIONSHIPS & PROPERTY LINEAGE
// ============================================================================

// PROP-001: Sarah Johnson (2020-02-01 to 2022-08-20) -> Jennifer Williams (2022-08-20 to 2024-11-15) -> Michael Chen (2024-11-15 to present)
MATCH (p1:Person {person_id: 'PER-001'}), (prop1:Property {property_id: 'PROP-001'})
CREATE (p1)-[:OWNS {
  ownership_id: 'OWN-001',
  ownership_percentage: 100.0,
  ownership_type: 'SOLE',
  effective_start: datetime('2020-02-01T10:00:00Z'),
  effective_end: datetime('2022-08-20T10:00:00Z'),
  is_active: false,
  created_at: datetime('2020-02-01T10:00:00Z'),
  updated_at: datetime('2022-08-20T10:00:00Z')
}]->(prop1);

MATCH (p3:Person {person_id: 'PER-003'}), (prop1:Property {property_id: 'PROP-001'})
CREATE (p3)-[:OWNS {
  ownership_id: 'OWN-002',
  ownership_percentage: 100.0,
  ownership_type: 'SOLE',
  effective_start: datetime('2022-08-20T10:00:00Z'),
  effective_end: datetime('2024-11-15T10:00:00Z'),
  is_active: false,
  created_at: datetime('2022-08-20T10:00:00Z'),
  updated_at: datetime('2024-11-15T10:00:00Z')
}]->(prop1);

MATCH (p2:Person {person_id: 'PER-002'}), (prop1:Property {property_id: 'PROP-001'})
CREATE (p2)-[:OWNS {
  ownership_id: 'OWN-003',
  ownership_percentage: 100.0,
  ownership_type: 'SOLE',
  effective_start: datetime('2024-11-15T10:00:00Z'),
  effective_end: null,
  is_active: true,
  created_at: datetime('2024-11-15T10:00:00Z'),
  updated_at: datetime('2024-11-15T10:00:00Z')
}]->(prop1);

// PROP-002: Michael Chen (2020-03-15 to 2024-03-15) -> Jennifer Williams (2024-03-15 to present)
MATCH (p2:Person {person_id: 'PER-002'}), (prop2:Property {property_id: 'PROP-002'})
CREATE (p2)-[:OWNS {
  ownership_id: 'OWN-004',
  ownership_percentage: 100.0,
  ownership_type: 'SOLE',
  effective_start: datetime('2020-03-15T11:00:00Z'),
  effective_end: datetime('2024-03-15T14:00:00Z'),
  is_active: false,
  created_at: datetime('2020-03-15T11:00:00Z'),
  updated_at: datetime('2024-03-15T14:00:00Z')
}]->(prop2);

MATCH (p3:Person {person_id: 'PER-003'}), (prop2:Property {property_id: 'PROP-002'})
CREATE (p3)-[:OWNS {
  ownership_id: 'OWN-005',
  ownership_percentage: 100.0,
  ownership_type: 'SOLE',
  effective_start: datetime('2024-03-15T14:00:00Z'),
  effective_end: null,
  is_active: true,
  created_at: datetime('2024-03-15T14:00:00Z'),
  updated_at: datetime('2024-03-15T14:00:00Z')
}]->(prop2);

// PROP-003: Robert Martinez (2019-07-10 to 2023-01-10) -> Michael Chen (2023-01-10 to present)
MATCH (p4:Person {person_id: 'PER-004'}), (prop3:Property {property_id: 'PROP-003'})
CREATE (p4)-[:OWNS {
  ownership_id: 'OWN-006',
  ownership_percentage: 100.0,
  ownership_type: 'SOLE',
  effective_start: datetime('2019-07-10T12:00:00Z'),
  effective_end: datetime('2023-01-10T12:00:00Z'),
  is_active: false,
  created_at: datetime('2019-07-10T12:00:00Z'),
  updated_at: datetime('2023-01-10T12:00:00Z')
}]->(prop3);

MATCH (p2:Person {person_id: 'PER-002'}), (prop3:Property {property_id: 'PROP-003'})
CREATE (p2)-[:OWNS {
  ownership_id: 'OWN-007',
  ownership_percentage: 100.0,
  ownership_type: 'SOLE',
  effective_start: datetime('2023-01-10T12:00:00Z'),
  effective_end: null,
  is_active: true,
  created_at: datetime('2023-01-10T12:00:00Z'),
  updated_at: datetime('2023-01-10T12:00:00Z')
}]->(prop3);

// PROP-004: Emily Davis (2021-02-20 to present)
MATCH (p5:Person {person_id: 'PER-005'}), (prop4:Property {property_id: 'PROP-004'})
CREATE (p5)-[:OWNS {
  ownership_id: 'OWN-008',
  ownership_percentage: 100.0,
  ownership_type: 'SOLE',
  effective_start: datetime('2021-02-20T13:00:00Z'),
  effective_end: null,
  is_active: true,
  created_at: datetime('2021-02-20T13:00:00Z'),
  updated_at: datetime('2021-02-20T13:00:00Z')
}]->(prop4);

// PROP-005: David Thompson (2019-12-01 to 2023-06-01) -> Emily Davis (2023-06-01 to present)
MATCH (p6:Person {person_id: 'PER-006'}), (prop5:Property {property_id: 'PROP-005'})
CREATE (p6)-[:OWNS {
  ownership_id: 'OWN-009',
  ownership_percentage: 100.0,
  ownership_type: 'SOLE',
  effective_start: datetime('2019-12-01T14:00:00Z'),
  effective_end: datetime('2023-06-01T13:00:00Z'),
  is_active: false,
  created_at: datetime('2019-12-01T14:00:00Z'),
  updated_at: datetime('2023-06-01T13:00:00Z')
}]->(prop5);

MATCH (p5:Person {person_id: 'PER-005'}), (prop5:Property {property_id: 'PROP-005'})
CREATE (p5)-[:OWNS {
  ownership_id: 'OWN-010',
  ownership_percentage: 100.0,
  ownership_type: 'SOLE',
  effective_start: datetime('2023-06-01T13:00:00Z'),
  effective_end: null,
  is_active: true,
  created_at: datetime('2023-06-01T13:00:00Z'),
  updated_at: datetime('2023-06-01T13:00:00Z')
}]->(prop5);

// PROP-006: James Wilson (2018-06-15 to 2024-10-01) -> Sarah Johnson (2024-10-01 to present)
MATCH (p8:Person {person_id: 'PER-008'}), (prop6:Property {property_id: 'PROP-006'})
CREATE (p8)-[:OWNS {
  ownership_id: 'OWN-011',
  ownership_percentage: 100.0,
  ownership_type: 'SOLE',
  effective_start: datetime('2018-06-15T15:00:00Z'),
  effective_end: datetime('2024-10-01T16:00:00Z'),
  is_active: false,
  created_at: datetime('2018-06-15T15:00:00Z'),
  updated_at: datetime('2024-10-01T16:00:00Z')
}]->(prop6);

MATCH (p1:Person {person_id: 'PER-001'}), (prop6:Property {property_id: 'PROP-006'})
CREATE (p1)-[:OWNS {
  ownership_id: 'OWN-012',
  ownership_percentage: 100.0,
  ownership_type: 'SOLE',
  effective_start: datetime('2024-10-01T16:00:00Z'),
  effective_end: null,
  is_active: true,
  created_at: datetime('2024-10-01T16:00:00Z'),
  updated_at: datetime('2024-10-01T16:00:00Z')
}]->(prop6);

// PROP-007: Lisa Anderson (2022-04-10 to 2024-07-20) -> David Thompson (2024-07-20 to present)
MATCH (p7:Person {person_id: 'PER-007'}), (prop7:Property {property_id: 'PROP-007'})
CREATE (p7)-[:OWNS {
  ownership_id: 'OWN-013',
  ownership_percentage: 100.0,
  ownership_type: 'SOLE',
  effective_start: datetime('2022-04-10T16:00:00Z'),
  effective_end: datetime('2024-07-20T15:00:00Z'),
  is_active: false,
  created_at: datetime('2022-04-10T16:00:00Z'),
  updated_at: datetime('2024-07-20T15:00:00Z')
}]->(prop7);

MATCH (p6:Person {person_id: 'PER-006'}), (prop7:Property {property_id: 'PROP-007'})
CREATE (p6)-[:OWNS {
  ownership_id: 'OWN-014',
  ownership_percentage: 100.0,
  ownership_type: 'SOLE',
  effective_start: datetime('2024-07-20T15:00:00Z'),
  effective_end: null,
  is_active: true,
  created_at: datetime('2024-07-20T15:00:00Z'),
  updated_at: datetime('2024-07-20T15:00:00Z')
}]->(prop7);

// ============================================================================
// STEP 6: CREATE PREVIOUS_OWNER CHAINS
// ============================================================================

// PROP-001 ownership chain
MATCH (p3:Person {person_id: 'PER-003'}), (p1:Person {person_id: 'PER-001'})
CREATE (p3)-[:PREVIOUS_OWNER {
  property_id: 'PROP-001',
  transition_date: datetime('2022-08-20T10:00:00Z'),
  created_at: datetime('2022-08-20T10:00:00Z')
}]->(p1);

MATCH (p2:Person {person_id: 'PER-002'}), (p3:Person {person_id: 'PER-003'})
CREATE (p2)-[:PREVIOUS_OWNER {
  property_id: 'PROP-001',
  transition_date: datetime('2024-11-15T10:00:00Z'),
  created_at: datetime('2024-11-15T10:00:00Z')
}]->(p3);

// PROP-002 ownership chain
MATCH (p3:Person {person_id: 'PER-003'}), (p2:Person {person_id: 'PER-002'})
CREATE (p3)-[:PREVIOUS_OWNER {
  property_id: 'PROP-002',
  transition_date: datetime('2024-03-15T14:00:00Z'),
  created_at: datetime('2024-03-15T14:00:00Z')
}]->(p2);

// PROP-003 ownership chain
MATCH (p2:Person {person_id: 'PER-002'}), (p4:Person {person_id: 'PER-004'})
CREATE (p2)-[:PREVIOUS_OWNER {
  property_id: 'PROP-003',
  transition_date: datetime('2023-01-10T12:00:00Z'),
  created_at: datetime('2023-01-10T12:00:00Z')
}]->(p4);

// PROP-005 ownership chain
MATCH (p5:Person {person_id: 'PER-005'}), (p6:Person {person_id: 'PER-006'})
CREATE (p5)-[:PREVIOUS_OWNER {
  property_id: 'PROP-005',
  transition_date: datetime('2023-06-01T13:00:00Z'),
  created_at: datetime('2023-06-01T13:00:00Z')
}]->(p6);

// PROP-006 ownership chain
MATCH (p1:Person {person_id: 'PER-001'}), (p8:Person {person_id: 'PER-008'})
CREATE (p1)-[:PREVIOUS_OWNER {
  property_id: 'PROP-006',
  transition_date: datetime('2024-10-01T16:00:00Z'),
  created_at: datetime('2024-10-01T16:00:00Z')
}]->(p8);

// PROP-007 ownership chain
MATCH (p6:Person {person_id: 'PER-006'}), (p7:Person {person_id: 'PER-007'})
CREATE (p6)-[:PREVIOUS_OWNER {
  property_id: 'PROP-007',
  transition_date: datetime('2024-07-20T15:00:00Z'),
  created_at: datetime('2024-07-20T15:00:00Z')
}]->(p7);

// ============================================================================
// STEP 7: LINK TRANSACTIONS TO PROPERTIES (AFFECTS)
// ============================================================================

MATCH (txn:Transaction {transaction_id: 'TXN-001'}), (prop:Property {property_id: 'PROP-001'})
CREATE (txn)-[:AFFECTS {impact_type: 'OWNERSHIP_CHANGE', created_at: datetime('2020-02-01T10:00:00Z')}]->(prop);

MATCH (txn:Transaction {transaction_id: 'TXN-002'}), (prop:Property {property_id: 'PROP-002'})
CREATE (txn)-[:AFFECTS {impact_type: 'OWNERSHIP_CHANGE', created_at: datetime('2020-03-15T11:00:00Z')}]->(prop);

MATCH (txn:Transaction {transaction_id: 'TXN-003'}), (prop:Property {property_id: 'PROP-003'})
CREATE (txn)-[:AFFECTS {impact_type: 'OWNERSHIP_CHANGE', created_at: datetime('2019-07-10T12:00:00Z')}]->(prop);

MATCH (txn:Transaction {transaction_id: 'TXN-004'}), (prop:Property {property_id: 'PROP-004'})
CREATE (txn)-[:AFFECTS {impact_type: 'OWNERSHIP_CHANGE', created_at: datetime('2021-02-20T13:00:00Z')}]->(prop);

MATCH (txn:Transaction {transaction_id: 'TXN-005'}), (prop:Property {property_id: 'PROP-005'})
CREATE (txn)-[:AFFECTS {impact_type: 'OWNERSHIP_CHANGE', created_at: datetime('2019-12-01T14:00:00Z')}]->(prop);

MATCH (txn:Transaction {transaction_id: 'TXN-006'}), (prop:Property {property_id: 'PROP-006'})
CREATE (txn)-[:AFFECTS {impact_type: 'OWNERSHIP_CHANGE', created_at: datetime('2018-06-15T15:00:00Z')}]->(prop);

MATCH (txn:Transaction {transaction_id: 'TXN-007'}), (prop:Property {property_id: 'PROP-007'})
CREATE (txn)-[:AFFECTS {impact_type: 'OWNERSHIP_CHANGE', created_at: datetime('2022-04-10T16:00:00Z')}]->(prop);

MATCH (txn:Transaction {transaction_id: 'TXN-008'}), (prop:Property {property_id: 'PROP-001'})
CREATE (txn)-[:AFFECTS {impact_type: 'OWNERSHIP_CHANGE', created_at: datetime('2022-08-20T10:00:00Z')}]->(prop);

MATCH (txn:Transaction {transaction_id: 'TXN-010'}), (prop:Property {property_id: 'PROP-003'})
CREATE (txn)-[:AFFECTS {impact_type: 'OWNERSHIP_CHANGE', created_at: datetime('2023-01-10T12:00:00Z')}]->(prop);

MATCH (txn:Transaction {transaction_id: 'TXN-011'}), (prop:Property {property_id: 'PROP-005'})
CREATE (txn)-[:AFFECTS {impact_type: 'OWNERSHIP_CHANGE', created_at: datetime('2023-06-01T13:00:00Z')}]->(prop);

MATCH (txn:Transaction {transaction_id: 'TXN-012'}), (prop:Property {property_id: 'PROP-002'})
CREATE (txn)-[:AFFECTS {impact_type: 'OWNERSHIP_CHANGE', created_at: datetime('2024-03-15T14:00:00Z')}]->(prop);

MATCH (txn:Transaction {transaction_id: 'TXN-013'}), (prop:Property {property_id: 'PROP-007'})
CREATE (txn)-[:AFFECTS {impact_type: 'OWNERSHIP_CHANGE', created_at: datetime('2024-07-20T15:00:00Z')}]->(prop);

MATCH (txn:Transaction {transaction_id: 'TXN-014'}), (prop:Property {property_id: 'PROP-006'})
CREATE (txn)-[:AFFECTS {impact_type: 'OWNERSHIP_CHANGE', created_at: datetime('2024-10-01T16:00:00Z')}]->(prop);

MATCH (txn:Transaction {transaction_id: 'TXN-015'}), (prop:Property {property_id: 'PROP-001'})
CREATE (txn)-[:AFFECTS {impact_type: 'OWNERSHIP_CHANGE', created_at: datetime('2024-11-15T10:00:00Z')}]->(prop);

// ============================================================================
// STEP 8: LINK TRANSACTIONS TO DOCUMENTS (DOCUMENTED_BY)
// ============================================================================

MATCH (txn:Transaction {transaction_id: 'TXN-001'}), (doc:Document {document_id: 'DOC-001'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'PRIMARY', created_at: datetime('2020-02-05T14:30:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-001'}), (doc:Document {document_id: 'DOC-002'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'SUPPORTING', created_at: datetime('2020-02-05T14:35:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-001'}), (doc:Document {document_id: 'DOC-011'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'SUPPORTING', created_at: datetime('2020-02-06T10:00:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-002'}), (doc:Document {document_id: 'DOC-003'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'PRIMARY', created_at: datetime('2020-03-18T15:00:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-003'}), (doc:Document {document_id: 'DOC-004'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'PRIMARY', created_at: datetime('2019-07-15T10:00:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-004'}), (doc:Document {document_id: 'DOC-005'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'PRIMARY', created_at: datetime('2021-02-22T11:00:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-005'}), (doc:Document {document_id: 'DOC-006'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'PRIMARY', created_at: datetime('2019-12-05T09:00:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-006'}), (doc:Document {document_id: 'DOC-007'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'PRIMARY', created_at: datetime('2018-06-20T10:30:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-007'}), (doc:Document {document_id: 'DOC-008'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'PRIMARY', created_at: datetime('2022-04-15T14:00:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-008'}), (doc:Document {document_id: 'DOC-009'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'PRIMARY', created_at: datetime('2022-08-25T11:00:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-010'}), (doc:Document {document_id: 'DOC-010'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'PRIMARY', created_at: datetime('2023-01-15T09:00:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-011'}), (doc:Document {document_id: 'DOC-014'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'PRIMARY', created_at: datetime('2023-06-05T10:00:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-012'}), (doc:Document {document_id: 'DOC-015'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'PRIMARY', created_at: datetime('2024-03-20T11:00:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-013'}), (doc:Document {document_id: 'DOC-016'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'PRIMARY', created_at: datetime('2024-07-25T12:00:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-014'}), (doc:Document {document_id: 'DOC-017'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'PRIMARY', created_at: datetime('2024-10-05T13:00:00Z')}]->(doc);

MATCH (txn:Transaction {transaction_id: 'TXN-015'}), (doc:Document {document_id: 'DOC-018'})
CREATE (txn)-[:DOCUMENTED_BY {document_role: 'PRIMARY', created_at: datetime('2024-11-20T14:00:00Z')}]->(doc);

// Link lien and release documents to PROP-002
MATCH (doc:Document {document_id: 'DOC-012'}), (prop:Property {property_id: 'PROP-002'})
CREATE (doc)-[:AFFECTS_PROPERTY {impact_type: 'LIEN', created_at: datetime('2021-05-10T11:00:00Z')}]->(prop);

MATCH (doc:Document {document_id: 'DOC-013'}), (prop:Property {property_id: 'PROP-002'})
CREATE (doc)-[:AFFECTS_PROPERTY {impact_type: 'LIEN_RELEASE', created_at: datetime('2022-01-15T12:00:00Z')}]->(prop);

// ============================================================================
// STEP 9: CREATE EVENTS
// ============================================================================

CREATE (evt1:Event {
  event_id: 'EVT-001',
  event_type: 'OWNERSHIP_TRANSFER',
  event_timestamp: datetime('2020-02-01T10:00:00Z'),
  description: 'Sarah Johnson acquired PROP-001',
  metadata: {buyer: 'PER-001', property: 'PROP-001', transaction: 'TXN-001'},
  created_at: datetime('2020-02-01T10:00:00Z')
});

CREATE (evt2:Event {
  event_id: 'EVT-002',
  event_type: 'OWNERSHIP_TRANSFER',
  event_timestamp: datetime('2020-03-15T11:00:00Z'),
  description: 'Michael Chen acquired PROP-002',
  metadata: {buyer: 'PER-002', property: 'PROP-002', transaction: 'TXN-002'},
  created_at: datetime('2020-03-15T11:00:00Z')
});

CREATE (evt3:Event {
  event_id: 'EVT-003',
  event_type: 'OWNERSHIP_TRANSFER',
  event_timestamp: datetime('2019-07-10T12:00:00Z'),
  description: 'Robert Martinez acquired PROP-003',
  metadata: {buyer: 'PER-004', property: 'PROP-003', transaction: 'TXN-003'},
  created_at: datetime('2019-07-10T12:00:00Z')
});

CREATE (evt4:Event {
  event_id: 'EVT-004',
  event_type: 'OWNERSHIP_TRANSFER',
  event_timestamp: datetime('2021-02-20T13:00:00Z'),
  description: 'Emily Davis acquired PROP-004',
  metadata: {buyer: 'PER-005', property: 'PROP-004', transaction: 'TXN-004'},
  created_at: datetime('2021-02-20T13:00:00Z')
});

CREATE (evt5:Event {
  event_id: 'EVT-005',
  event_type: 'OWNERSHIP_TRANSFER',
  event_timestamp: datetime('2019-12-01T14:00:00Z'),
  description: 'David Thompson acquired PROP-005',
  metadata: {buyer: 'PER-006', property: 'PROP-005', transaction: 'TXN-005'},
  created_at: datetime('2019-12-01T14:00:00Z')
});

CREATE (evt6:Event {
  event_id: 'EVT-006',
  event_type: 'OWNERSHIP_TRANSFER',
  event_timestamp: datetime('2018-06-15T15:00:00Z'),
  description: 'James Wilson acquired PROP-006',
  metadata: {buyer: 'PER-008', property: 'PROP-006', transaction: 'TXN-006'},
  created_at: datetime('2018-06-15T15:00:00Z')
});

CREATE (evt7:Event {
  event_id: 'EVT-007',
  event_type: 'OWNERSHIP_TRANSFER',
  event_timestamp: datetime('2022-04-10T16:00:00Z'),
  description: 'Lisa Anderson acquired PROP-007',
  metadata: {buyer: 'PER-007', property: 'PROP-007', transaction: 'TXN-007'},
  created_at: datetime('2022-04-10T16:00:00Z')
});

CREATE (evt8:Event {
  event_id: 'EVT-008',
  event_type: 'OWNERSHIP_TRANSFER',
  event_timestamp: datetime('2022-08-20T10:00:00Z'),
  description: 'Jennifer Williams acquired PROP-001 from Sarah Johnson',
  metadata: {buyer: 'PER-003', seller: 'PER-001', property: 'PROP-001', transaction: 'TXN-008'},
  created_at: datetime('2022-08-20T10:00:00Z')
});

CREATE (evt9:Event {
  event_id: 'EVT-009',
  event_type: 'LIEN_FILED',
  event_timestamp: datetime('2021-05-10T11:00:00Z'),
  description: 'Tax lien filed on PROP-002',
  metadata: {property: 'PROP-002', document: 'DOC-012'},
  created_at: datetime('2021-05-10T11:00:00Z')
});

CREATE (evt10:Event {
  event_id: 'EVT-010',
  event_type: 'LIEN_RELEASED',
  event_timestamp: datetime('2022-01-15T12:00:00Z'),
  description: 'Tax lien released on PROP-002',
  metadata: {property: 'PROP-002', document: 'DOC-013'},
  created_at: datetime('2022-01-15T12:00:00Z')
});

CREATE (evt11:Event {
  event_id: 'EVT-011',
  event_type: 'OWNERSHIP_TRANSFER',
  event_timestamp: datetime('2023-01-10T12:00:00Z'),
  description: 'Michael Chen acquired PROP-003 from Robert Martinez',
  metadata: {buyer: 'PER-002', seller: 'PER-004', property: 'PROP-003', transaction: 'TXN-010'},
  created_at: datetime('2023-01-10T12:00:00Z')
});

CREATE (evt12:Event {
  event_id: 'EVT-012',
  event_type: 'OWNERSHIP_TRANSFER',
  event_timestamp: datetime('2023-06-01T13:00:00Z'),
  description: 'Emily Davis acquired PROP-005 from David Thompson',
  metadata: {buyer: 'PER-005', seller: 'PER-006', property: 'PROP-005', transaction: 'TXN-011'},
  created_at: datetime('2023-06-01T13:00:00Z')
});

CREATE (evt13:Event {
  event_id: 'EVT-013',
  event_type: 'OWNERSHIP_TRANSFER',
  event_timestamp: datetime('2024-03-15T14:00:00Z'),
  description: 'Jennifer Williams received PROP-002 as gift from Michael Chen',
  metadata: {buyer: 'PER-003', seller: 'PER-002', property: 'PROP-002', transaction: 'TXN-012'},
  created_at: datetime('2024-03-15T14:00:00Z')
});

CREATE (evt14:Event {
  event_id: 'EVT-014',
  event_type: 'OWNERSHIP_TRANSFER',
  event_timestamp: datetime('2024-07-20T15:00:00Z'),
  description: 'David Thompson acquired PROP-007 from Lisa Anderson',
  metadata: {buyer: 'PER-006', seller: 'PER-007', property: 'PROP-007', transaction: 'TXN-013'},
  created_at: datetime('2024-07-20T15:00:00Z')
});

CREATE (evt15:Event {
  event_id: 'EVT-015',
  event_type: 'OWNERSHIP_TRANSFER',
  event_timestamp: datetime('2024-10-01T16:00:00Z'),
  description: 'Sarah Johnson acquired PROP-006 from James Wilson',
  metadata: {buyer: 'PER-001', seller: 'PER-008', property: 'PROP-006', transaction: 'TXN-014'},
  created_at: datetime('2024-10-01T16:00:00Z')
});

CREATE (evt16:Event {
  event_id: 'EVT-016',
  event_type: 'OWNERSHIP_TRANSFER',
  event_timestamp: datetime('2024-11-15T10:00:00Z'),
  description: 'Michael Chen acquired PROP-001 from Jennifer Williams',
  metadata: {buyer: 'PER-002', seller: 'PER-003', property: 'PROP-001', transaction: 'TXN-015'},
  created_at: datetime('2024-11-15T10:00:00Z')
});

// ============================================================================
// STEP 10: LINK EVENTS TO TRANSACTIONS (TRIGGERED_BY)
// ============================================================================

MATCH (evt:Event {event_id: 'EVT-001'}), (txn:Transaction {transaction_id: 'TXN-001'})
CREATE (evt)-[:TRIGGERED_BY {created_at: datetime('2020-02-01T10:00:00Z')}]->(txn);

MATCH (evt:Event {event_id: 'EVT-002'}), (txn:Transaction {transaction_id: 'TXN-002'})
CREATE (evt)-[:TRIGGERED_BY {created_at: datetime('2020-03-15T11:00:00Z')}]->(txn);

MATCH (evt:Event {event_id: 'EVT-003'}), (txn:Transaction {transaction_id: 'TXN-003'})
CREATE (evt)-[:TRIGGERED_BY {created_at: datetime('2019-07-10T12:00:00Z')}]->(txn);

MATCH (evt:Event {event_id: 'EVT-004'}), (txn:Transaction {transaction_id: 'TXN-004'})
CREATE (evt)-[:TRIGGERED_BY {created_at: datetime('2021-02-20T13:00:00Z')}]->(txn);

MATCH (evt:Event {event_id: 'EVT-005'}), (txn:Transaction {transaction_id: 'TXN-005'})
CREATE (evt)-[:TRIGGERED_BY {created_at: datetime('2019-12-01T14:00:00Z')}]->(txn);

MATCH (evt:Event {event_id: 'EVT-006'}), (txn:Transaction {transaction_id: 'TXN-006'})
CREATE (evt)-[:TRIGGERED_BY {created_at: datetime('2018-06-15T15:00:00Z')}]->(txn);

MATCH (evt:Event {event_id: 'EVT-007'}), (txn:Transaction {transaction_id: 'TXN-007'})
CREATE (evt)-[:TRIGGERED_BY {created_at: datetime('2022-04-10T16:00:00Z')}]->(txn);

MATCH (evt:Event {event_id: 'EVT-008'}), (txn:Transaction {transaction_id: 'TXN-008'})
CREATE (evt)-[:TRIGGERED_BY {created_at: datetime('2022-08-20T10:00:00Z')}]->(txn);

MATCH (evt:Event {event_id: 'EVT-011'}), (txn:Transaction {transaction_id: 'TXN-010'})
CREATE (evt)-[:TRIGGERED_BY {created_at: datetime('2023-01-10T12:00:00Z')}]->(txn);

MATCH (evt:Event {event_id: 'EVT-012'}), (txn:Transaction {transaction_id: 'TXN-011'})
CREATE (evt)-[:TRIGGERED_BY {created_at: datetime('2023-06-01T13:00:00Z')}]->(txn);

MATCH (evt:Event {event_id: 'EVT-013'}), (txn:Transaction {transaction_id: 'TXN-012'})
CREATE (evt)-[:TRIGGERED_BY {created_at: datetime('2024-03-15T14:00:00Z')}]->(txn);

MATCH (evt:Event {event_id: 'EVT-014'}), (txn:Transaction {transaction_id: 'TXN-013'})
CREATE (evt)-[:TRIGGERED_BY {created_at: datetime('2024-07-20T15:00:00Z')}]->(txn);

MATCH (evt:Event {event_id: 'EVT-015'}), (txn:Transaction {transaction_id: 'TXN-014'})
CREATE (evt)-[:TRIGGERED_BY {created_at: datetime('2024-10-01T16:00:00Z')}]->(txn);

MATCH (evt:Event {event_id: 'EVT-016'}), (txn:Transaction {transaction_id: 'TXN-015'})
CREATE (evt)-[:TRIGGERED_BY {created_at: datetime('2024-11-15T10:00:00Z')}]->(txn);

// ============================================================================
// STEP 11: LINK EVENTS TO PROPERTIES (EVENT_AFFECTS)
// ============================================================================

MATCH (evt:Event {event_id: 'EVT-001'}), (prop:Property {property_id: 'PROP-001'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2020-02-01T10:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-002'}), (prop:Property {property_id: 'PROP-002'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2020-03-15T11:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-003'}), (prop:Property {property_id: 'PROP-003'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2019-07-10T12:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-004'}), (prop:Property {property_id: 'PROP-004'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2021-02-20T13:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-005'}), (prop:Property {property_id: 'PROP-005'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2019-12-01T14:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-006'}), (prop:Property {property_id: 'PROP-006'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2018-06-15T15:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-007'}), (prop:Property {property_id: 'PROP-007'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2022-04-10T16:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-008'}), (prop:Property {property_id: 'PROP-001'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2022-08-20T10:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-009'}), (prop:Property {property_id: 'PROP-002'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2021-05-10T11:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-010'}), (prop:Property {property_id: 'PROP-002'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2022-01-15T12:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-011'}), (prop:Property {property_id: 'PROP-003'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2023-01-10T12:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-012'}), (prop:Property {property_id: 'PROP-005'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2023-06-01T13:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-013'}), (prop:Property {property_id: 'PROP-002'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2024-03-15T14:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-014'}), (prop:Property {property_id: 'PROP-007'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2024-07-20T15:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-015'}), (prop:Property {property_id: 'PROP-006'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2024-10-01T16:00:00Z')}]->(prop);

MATCH (evt:Event {event_id: 'EVT-016'}), (prop:Property {property_id: 'PROP-001'})
CREATE (evt)-[:EVENT_AFFECTS {created_at: datetime('2024-11-15T10:00:00Z')}]->(prop);

// ============================================================================
// STEP 12: CREATE EVENT CHAINS (PREVIOUS_EVENT)
// ============================================================================
// Events in chronological order, creating temporal chain

MATCH (evt:Event {event_id: 'EVT-003'}), (prev:Event {event_id: 'EVT-006'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2019-07-10T12:00:00Z')}]->(prev);

MATCH (evt:Event {event_id: 'EVT-005'}), (prev:Event {event_id: 'EVT-003'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2019-12-01T14:00:00Z')}]->(prev);

MATCH (evt:Event {event_id: 'EVT-001'}), (prev:Event {event_id: 'EVT-005'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2020-02-01T10:00:00Z')}]->(prev);

MATCH (evt:Event {event_id: 'EVT-002'}), (prev:Event {event_id: 'EVT-001'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2020-03-15T11:00:00Z')}]->(prev);

MATCH (evt:Event {event_id: 'EVT-004'}), (prev:Event {event_id: 'EVT-002'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2021-02-20T13:00:00Z')}]->(prev);

MATCH (evt:Event {event_id: 'EVT-009'}), (prev:Event {event_id: 'EVT-004'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2021-05-10T11:00:00Z')}]->(prev);

MATCH (evt:Event {event_id: 'EVT-010'}), (prev:Event {event_id: 'EVT-009'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2022-01-15T12:00:00Z')}]->(prev);

MATCH (evt:Event {event_id: 'EVT-007'}), (prev:Event {event_id: 'EVT-010'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2022-04-10T16:00:00Z')}]->(prev);

MATCH (evt:Event {event_id: 'EVT-008'}), (prev:Event {event_id: 'EVT-007'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2022-08-20T10:00:00Z')}]->(prev);

MATCH (evt:Event {event_id: 'EVT-011'}), (prev:Event {event_id: 'EVT-008'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2023-01-10T12:00:00Z')}]->(prev);

MATCH (evt:Event {event_id: 'EVT-012'}), (prev:Event {event_id: 'EVT-011'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2023-06-01T13:00:00Z')}]->(prev);

MATCH (evt:Event {event_id: 'EVT-013'}), (prev:Event {event_id: 'EVT-012'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2024-03-15T14:00:00Z')}]->(prev);

MATCH (evt:Event {event_id: 'EVT-014'}), (prev:Event {event_id: 'EVT-013'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2024-07-20T15:00:00Z')}]->(prev);

MATCH (evt:Event {event_id: 'EVT-015'}), (prev:Event {event_id: 'EVT-014'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2024-10-01T16:00:00Z')}]->(prev);

MATCH (evt:Event {event_id: 'EVT-016'}), (prev:Event {event_id: 'EVT-015'})
CREATE (evt)-[:PREVIOUS_EVENT {created_at: datetime('2024-11-15T10:00:00Z')}]->(prev);

// ============================================================================
// VERIFICATION QUERIES
// ============================================================================

// Count all nodes
MATCH (n)
RETURN labels(n)[0] as NodeType, count(n) as Count
ORDER BY NodeType;

// Count all relationships
MATCH ()-[r]->()
RETURN type(r) as RelationshipType, count(r) as Count
ORDER BY RelationshipType;

// Verify active ownerships
MATCH (p:Person)-[o:OWNS {is_active: true}]->(prop:Property)
RETURN p.first_name + ' ' + p.last_name as Owner, prop.address_line1 as Property
ORDER BY Owner;
