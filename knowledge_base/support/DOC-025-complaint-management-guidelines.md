
# DOC-025 — VEY-CMP-025: Complaint Management Guidelines

**Company:** Veyora Home Technologies Private Limited  
**Version:** 1.0  
**Status:** APPROVED  
**Category:** SUPPORT  
**Document Owner:** Customer Support Operations

## 1. Purpose

Define complaint classification, registration, ownership, tracking and closure.

## 2. Complaint Categories

- Product quality.
- Product malfunction.
- Installation.
- Technician conduct.
- Service delay.
- Warranty dispute.
- Payment or billing.
- Delivery.
- Repeated unresolved issue.
- Other.

## 3. Complaint Registration

Capture the following information:

- Complaint category.
- Customer reference.
- Related order or service request.
- Complaint description.
- Severity.
- Date and time.
- Supporting information, where available.

## 4. Complaint Lifecycle

OPEN → ACKNOWLEDGED → ASSIGNED → UNDER_REVIEW → ACTION_PENDING → RESOLVED → CUSTOMER_CONFIRMATION → CLOSED

## 5. Alternative States

- REOPENED.
- ESCALATED.
- ON_HOLD.
- REJECTED_WITH_REASON.

## 6. Complaint Ownership

Every open complaint must have an accountable team or owner.

The responsible team must review the complaint and record the action taken.

## 7. Complaint Closure

A complaint must not be marked resolved merely because a response was sent.

The resolution outcome must be recorded and follow the approved closure procedure.

## 8. AI Assistant Guidelines

The AI assistant may:

- Understand and classify a complaint.
- Collect the required complaint information.
- Register a complaint through an authorized backend API.
- Retrieve complaint status.
- Communicate the confirmed complaint reference.
- Initiate escalation where the applicable workflow permits.

The AI assistant must not:

- Invent complaint status.
- Mark a complaint resolved without backend confirmation.
- Close a complaint merely because a response was sent.
- Make unauthorized compensation or policy decisions.
