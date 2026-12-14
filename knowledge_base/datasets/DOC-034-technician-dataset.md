
# DOC-034 — VEY-DAT-034: Technician Dataset

**Company:** Veyora Home Technologies Private Limited  
**Version:** 1.0  
**Status:** APPROVED  
**Category:** DATASET  
**Document Owner:** Service Operations

## 1. Purpose

Define the initial fictional technician dataset used by the Veyora Voice Support Agent.

These records are seed data for development and testing.

## 2. Technician Schema

| Field | Type | Description |
|---|---|---|
| technician_id | UUID | Unique technician identifier |
| technician_code | VARCHAR | Internal technician code |
| full_name | VARCHAR | Fictional name |
| centre_id | UUID | Service centre foreign key |
| supported_categories | JSONB | Supported product categories |
| service_pin_codes | JSONB | Service coverage |
| availability_status | VARCHAR | AVAILABLE, BUSY, OFFLINE |
| employment_status | VARCHAR | ACTIVE, INACTIVE |

## 3. Seed Records

| Technician ID | Code | Name | Centre | Supported Category | Availability |
|---|---|---|---|---|---|
| TEC-001 | VYT-MUM-01 | Amit Kulkarni | SC-MUM-001 | REFRIGERATOR, WASHING_MACHINE | AVAILABLE |
| TEC-002 | VYT-MUM-02 | Sagar Patil | SC-MUM-002 | AIR_CONDITIONER | BUSY |
| TEC-003 | VYT-PUN-01 | Nikhil Joshi | SC-PUN-001 | WASHING_MACHINE, DISHWASHER | AVAILABLE |
| TEC-004 | VYT-AHM-01 | Karan Shah | SC-AHM-001 | REFRIGERATOR, MICROWAVE | AVAILABLE |
| TEC-005 | VYT-DEL-01 | Rohit Malhotra | SC-DEL-001 | AIR_CONDITIONER, REFRIGERATOR | OFFLINE |

## 4. Technician Assignment Rules

Technician assignment must be determined by the backend using:

- Eligibility.
- Technical skill.
- Product category.
- Service coverage.
- Workload.
- Availability.
- Service centre association.

Only active and eligible technicians should be considered for assignment.

## 5. Data Integrity Requirements

- Technician identifiers must be unique.
- Technician codes must be unique.
- Centre references must point to valid service centres.
- Supported product categories must be maintained.
- Availability and employment status must be tracked separately.

## 6. AI Assistant Usage

The assistant may:

- Request technician assignment through an authorized backend API.
- Retrieve technician assignment status.
- Communicate confirmed appointment details.

The assistant must not independently select or override technician assignments.
