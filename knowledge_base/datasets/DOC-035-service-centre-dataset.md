
# DOC-035 — VEY-DAT-035: Service Centre Dataset

**Company:** Veyora Home Technologies Private Limited  
**Version:** 1.0  
**Status:** APPROVED  
**Category:** DATASET  
**Document Owner:** Service Operations

## 1. Purpose

Define the initial fictional service centre dataset used by the Veyora Voice Support Agent.

These records are seed data for development and testing.

## 2. Service Centre Schema

| Field | Type | Description |
|---|---|---|
| centre_id | UUID | Unique centre identifier |
| centre_code | VARCHAR | Business reference |
| centre_name | VARCHAR | Display name |
| city | VARCHAR | City |
| state | VARCHAR | State |
| pin_code | VARCHAR | Primary PIN |
| supported_categories | JSONB | Supported product categories |
| operational_status | VARCHAR | ACTIVE, INACTIVE |
| working_hours | JSONB | Operating schedule |

## 3. Seed Records

| Centre ID | Name | City | PIN | Status |
|---|---|---|---|---|
| SC-MUM-001 | Veyora Mumbai Central | Mumbai | 400001 | ACTIVE |
| SC-MUM-002 | Veyora Andheri Service Hub | Mumbai | 400053 | ACTIVE |
| SC-PUN-001 | Veyora Pune Service Hub | Pune | 411001 | ACTIVE |
| SC-AHM-001 | Veyora Ahmedabad Centre | Ahmedabad | 380001 | ACTIVE |
| SC-DEL-001 | Veyora Delhi Service Hub | Delhi | 110001 | ACTIVE |
| SC-JAI-001 | Veyora Jaipur Centre | Jaipur | 302001 | ACTIVE |
| SC-BLR-001 | Veyora Bengaluru Centre | Bengaluru | 560001 | ACTIVE |
| SC-HYD-001 | Veyora Hyderabad Centre | Hyderabad | 500001 | ACTIVE |
| SC-KOL-001 | Veyora Kolkata Centre | Kolkata | 700001 | ACTIVE |

## 4. Data Management Rules

- Centre identifiers must be unique.
- Centre codes must be unique.
- PIN codes must be maintained accurately.
- Supported product categories must be recorded.
- Operational status must be maintained as ACTIVE or INACTIVE.
- Working hours must come from an authoritative operational source.

## 5. AI Assistant Usage

The assistant may:

- Retrieve service centre information.
- Check centre status.
- Retrieve supported product categories.
- Support PIN-based service coverage checks.
- Use centre information during service request workflows.

The assistant must not invent centre contact numbers, working hours or service coverage.

## 6. Implementation Note

The service centre dataset is structured transactional data.

It should be implemented in PostgreSQL and accessed through authorized Django REST Framework APIs rather than treated as an independent RAG document collection.
