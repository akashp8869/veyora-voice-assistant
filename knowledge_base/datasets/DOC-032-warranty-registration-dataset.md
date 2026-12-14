
# DOC-032 — VEY-DAT-032: Warranty Registration Dataset

**Company:** Veyora Home Technologies Private Limited  
**Version:** 1.0  
**Status:** APPROVED  
**Category:** DATASET  
**Document Owner:** Warranty Operations

## 1. Purpose

Define the initial fictional warranty registration dataset used by the Veyora Voice Support Agent.

These records are seed data for development and testing.

## 2. Warranty Schema

| Field | Type | Description |
|---|---|---|
| warranty_id | UUID | Unique warranty record |
| customer_id | UUID | Customer foreign key |
| product_id | UUID | Product foreign key |
| serial_number | VARCHAR | Unique product serial number |
| purchase_date | DATE | Verified purchase date |
| warranty_start_date | DATE | Coverage start date |
| warranty_end_date | DATE | Standard coverage expiry |
| extended_warranty_id | UUID, nullable | Optional extended plan |
| status | VARCHAR | ACTIVE, EXPIRED, UNDER_REVIEW |

## 3. Example Records

| Warranty ID | Customer | Product | Serial Number | Start Date | End Date | Status |
|---|---|---|---|---|---|---|
| WAR-001 | CUS-001 | PRD-002 | VYWM8000001 | 2026-05-10 | 2028-05-09 | ACTIVE |
| WAR-002 | CUS-002 | PRD-001 | VYRF3350002 | 2026-04-15 | 2028-04-14 | ACTIVE |
| WAR-003 | CUS-003 | PRD-003 | VYAC1500003 | 2025-01-10 | 2026-01-09 | EXPIRED |
| WAR-004 | CUS-004 | PRD-004 | VYMW2800004 | 2026-02-01 | 2027-01-31 | ACTIVE |
| WAR-005 | CUS-005 | PRD-005 | VYDW1400005 | 2026-06-01 | 2028-05-31 | ACTIVE |

## 4. Warranty Coverage Rules

- Component-level coverage must be represented separately.
- Extended coverage must be represented separately.
- Standard warranty duration must not automatically imply extended coverage.
- Warranty eligibility must be determined from authoritative warranty records and applicable policy documents.
- Warranty status must not be inferred from the customer's statement alone.

## 5. Data Integrity Requirements

- Warranty identifiers must be unique.
- Serial numbers must be unique.
- Customer and product references must point to valid records.
- Warranty dates must be stored using DATE fields.
- Extended warranty references may be null.
- Warranty status changes must be auditable.

## 6. AI Assistant Usage

The assistant may:

- Retrieve warranty information after required verification.
- Check the registered product and serial number.
- Explain standard warranty dates.
- Retrieve applicable extended warranty information.
- Explain when a case requires further review.

The assistant must not independently approve warranty claims or override warranty eligibility decisions.
