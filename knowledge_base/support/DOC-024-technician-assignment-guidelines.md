
# DOC-024 — VEY-TEC-024: Technician Assignment Guidelines

**Company:** Veyora Home Technologies Private Limited  
**Version:** 1.0  
**Status:** APPROVED  
**Category:** SUPPORT  
**Document Owner:** Service Operations

## 1. Purpose

Define technician eligibility and assignment guidelines for service requests.

## 2. Assignment Criteria

Technician selection must consider:

- Service location and PIN coverage.
- Product category.
- Model expertise.
- Required technical skill.
- Availability.
- Current workload.
- Appointment window.
- Parts or equipment requirements.

## 3. Assignment Lifecycle

UNASSIGNED → ASSIGNMENT_PENDING → ASSIGNED → ACCEPTED → EN_ROUTE → ARRIVED → IN_PROGRESS → COMPLETED

## 4. Alternative States

- REASSIGNMENT_REQUIRED.
- CUSTOMER_UNAVAILABLE.
- VISIT_RESCHEDULED.
- VISIT_CANCELLED.
- PARTS_REQUIRED.

## 5. Assignment Rules

- Assign only active and eligible technicians.
- Do not assign technicians outside their supported product category.
- Do not disclose technician personal information unnecessarily.
- Communicate only confirmed appointment details.
- Record reassignment reasons.
- Preserve service request history.

## 6. AI Assistant Restrictions

The AI assistant may:

- Request technician assignment through an authorized backend API.
- Retrieve technician assignment status.
- Communicate confirmed appointment information.
- Explain a reassignment status.

The AI assistant cannot manually override assignment rules.

Technician selection must be determined by the backend using eligibility, skill, service coverage, workload and availability.
