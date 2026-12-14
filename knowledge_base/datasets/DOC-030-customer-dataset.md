
# DOC-030 — VEY-DAT-030: Customer Dataset

**Company:** Veyora Home Technologies Private Limited  
**Version:** 1.0  
**Status:** APPROVED  
**Category:** DATASET  
**Document Owner:** Customer Operations

## 1. Purpose

Define the initial fictional customer dataset used by the Veyora Voice Support Agent.

These are seed records for development and testing. They are not intended to represent a complete production customer database.

## 2. Customer Schema

| Field | Type | Description |
|---|---|---|
| customer_id | UUID | Unique customer identifier |
| full_name | VARCHAR | Customer name |
| registered_mobile | VARCHAR | Fictional registered number |
| email | VARCHAR | Fictional email |
| city | VARCHAR | City |
| state | VARCHAR | State |
| pin_code | VARCHAR | Postal PIN |
| account_status | VARCHAR | ACTIVE, BLOCKED or INACTIVE |
| created_at | TIMESTAMP | Record creation time |

## 3. Seed Records

All contact details below are reserved fictional example values.

| Customer ID | Name | Mobile | City | PIN |
|---|---|---|---|---|
| CUS-001 | Rahul Sharma | +91-9000000001 | Pune | 411001 |
| CUS-002 | Priya Mehta | +91-9000000002 | Mumbai | 400053 |
| CUS-003 | Arjun Patel | +91-9000000003 | Ahmedabad | 380001 |
| CUS-004 | Neha Verma | +91-9000000004 | Delhi | 110001 |
| CUS-005 | Rohan Iyer | +91-9000000005 | Bengaluru | 560001 |

## 4. Data Security Rules

- Customer authentication secrets must never be stored in this customer table.
- OTP values must never be stored in this customer table.
- Customer records must be accessed through authorized backend operations.
- Customer information must not be disclosed before the required verification.
- Access to customer records must follow applicable authorization rules.

## 5. Account Status

The account status field supports the following values:

- ACTIVE
- BLOCKED
- INACTIVE

The assistant must not assume that an account is active. Account status must be retrieved from the authoritative customer record.

## 6. Usage by the Voice Support Agent

The customer dataset supports:

- Customer identification.
- Registered mobile lookup.
- Customer-to-order relationships.
- Customer-to-product registration relationships.
- Customer-to-service request relationships.
- Customer location and PIN-based service coverage checks.

## 7. Implementation Note

The customer dataset is a structured transactional dataset. In the target architecture, it should be implemented in PostgreSQL and accessed through authorized Django REST Framework APIs.

It should not be treated as a document collection for vector retrieval.
