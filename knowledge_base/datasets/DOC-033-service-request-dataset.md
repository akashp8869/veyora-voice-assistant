
# DOC-033 — VEY-DAT-033: Service Request Dataset

**Company:** Veyora Home Technologies Private Limited  
**Version:** 1.0  
**Status:** APPROVED  
**Category:** DATASET  
**Document Owner:** Service Operations

## 1. Purpose

Define the initial fictional service request dataset used by the Veyora Voice Support Agent.

These records are seed data for development and testing.

## 2. Service Request Schema

| Field | Type | Description |
|---|---|---|
| service_request_id | UUID | Internal identifier |
| service_reference | VARCHAR | Customer-facing reference |
| customer_id | UUID | Customer foreign key |
| product_id | UUID | Product foreign key |
| warranty_id | UUID, nullable | Applicable warranty |
| issue_category | VARCHAR | Issue classification |
| issue_description | TEXT | Customer-reported problem |
| service_type | VARCHAR | INSTALLATION, REPAIR, MAINTENANCE |
| priority | VARCHAR | P1, P2, P3, P4 |
| request_status | VARCHAR | Service lifecycle status |
| technician_id | UUID, nullable | Assigned technician |
| centre_id | UUID, nullable | Assigned service centre |
| idempotency_key | VARCHAR | Unique operation key |
| created_at | TIMESTAMP | Creation timestamp |

## 3. Example Records

| Reference | Customer | Product | Issue | Type | Status |
|---|---|---|---|---|---|
| VY-SRV-50001 | CUS-001 | PRD-002 | Loud spinning noise | REPAIR | ASSIGNED |
| VY-SRV-50002 | CUS-002 | PRD-001 | Refrigerator not cooling | REPAIR | UNDER_REVIEW |
| VY-SRV-50003 | CUS-003 | PRD-003 | AC installation | INSTALLATION | COMPLETED |
| VY-SRV-50004 | CUS-004 | PRD-004 | Microwave not heating | REPAIR | REQUESTED |
| VY-SRV-50005 | CUS-005 | PRD-005 | Preventive maintenance | MAINTENANCE | SCHEDULED |

## 4. Transaction Integrity Requirements

- Idempotency key must be unique within the relevant operation scope.
- A retry with the same key must not create another service request.
- Status updates must be auditable.
- Service request creation must use an atomic database transaction.
- Unknown transaction outcomes must be reconciled before retrying with a new operation.

## 5. Service Request Lifecycle

The request status must reflect the actual backend workflow.

Technician assignment and service centre assignment must be linked to valid records when available.

## 6. AI Assistant Usage

The assistant may:

- Collect service request information.
- Check service eligibility through backend APIs.
- Submit a service request after required confirmation.
- Retrieve an existing service request.
- Communicate confirmed service references and status.

The assistant must not:

- Create duplicate requests on retry.
- Assume a timed-out request failed.
- Claim successful creation without backend confirmation.
- Directly update service request records outside authorized backend operations.
