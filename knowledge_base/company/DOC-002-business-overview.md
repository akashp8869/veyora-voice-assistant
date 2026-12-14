# VEYORA HOME TECHNOLOGIES — BUSINESS OVERVIEW AND OPERATIONAL MODEL

**Document ID:** VEY-BIZ-002  
**Document Name:** Business Overview and Operational Model  
**Version:** 1.0  
**Status:** APPROVED  
**Approved Date:** 17 November 2026  
**Effective Date:** 1 December 2026  
**Document Owner:** Business Operations  
**Classification:** Internal — Business and System Reference  

---

## 1. Purpose

This document describes Veyora's business model, sales channels, operational workflows, business-system responsibilities and customer-service lifecycle.

It provides a common business reference for the development of the Veyora Voice Support Assistant and its integration with backend business systems.

## 2. Business Model

Veyora follows a combined B2C and B2B business model.

### 2.1 Business-to-Consumer (B2C)

Individual customers purchase appliances for personal or household use.

The customer journey may include:

1. Product discovery.
2. Product comparison.
3. Order placement.
4. Payment.
5. Order fulfilment.
6. Delivery.
7. Installation, where applicable.
8. Warranty registration.
9. After-sales support.
10. Repair and maintenance.

### 2.2 Business-to-Business (B2B)

Business customers purchase appliances through business accounts.

B2B operations may include:

- Business-account registration.
- Account verification.
- Product enquiries.
- Quotations.
- Negotiated pricing.
- Purchase orders.
- Order fulfilment.
- Invoice and payment coordination.
- Bulk delivery coordination.
- After-sales service.

B2B pricing and commercial terms must be retrieved from authorized account-management systems. The AI assistant must not independently negotiate or promise special pricing.

## 3. Sales and Distribution Channels

Veyora supports the following fictional sales channels:

| Channel | Description | Transaction ownership |
|---|---|---|
| Official website | Direct online sales | Veyora order system |
| Authorized retail stores | Offline appliance purchases | Applicable retailer transaction system |
| Online marketplaces | Purchases through third-party marketplaces | Marketplace checkout and payment systems |
| B2B accounts | Business purchases and purchase orders | Authorized B2B account-management process |

### 3.1 Official Website Orders

For direct website purchases, the Veyora order management system is the authoritative source for order status.

### 3.2 Retail Purchases

For retailer purchases, proof of purchase and applicable retailer records may be required.

The assistant must not assume that a retail transaction exists in the direct website order system.

### 3.3 Marketplace Purchases

Marketplace orders must follow the relevant marketplace's checkout, payment, cancellation, return and refund processes.

The assistant may provide general guidance but must not claim authority over a marketplace transaction.

### 3.4 B2B Transactions

B2B quotations, negotiated prices and purchase orders must be validated through the authorized account-management process.

## 4. Product and Service Portfolio

Veyora's fictional product portfolio includes:

- Refrigerators.
- Washing machines.
- Air conditioners.
- Microwaves.
- Dishwashers.

Related services include:

- Product installation.
- Warranty support.
- Extended warranty support.
- Repair services.
- Preventive maintenance.
- Inspection visits.
- Technician visits.
- Complaint handling.

Product specifications and service eligibility must be validated against the relevant authoritative source.

## 5. Customer and Business Lifecycle

### 5.1 Customer Lifecycle

A typical customer lifecycle is:

CUSTOMER_REGISTRATION → CUSTOMER_VERIFICATION → PRODUCT_PURCHASE → ORDER_CONFIRMATION → DELIVERY → PRODUCT_REGISTRATION → WARRANTY_SUPPORT → AFTER_SALES_SERVICE

Not every customer journey follows every step. For example, product registration and installation requirements depend on the product and applicable process.

### 5.2 Order Lifecycle

An order may move through states such as:

CREATED → PAYMENT_PENDING → CONFIRMED → PROCESSING → DISPATCHED → IN_TRANSIT → DELIVERED

Alternative or exception states may include:

- PAYMENT_FAILED.
- PAYMENT_PENDING_CONFIRMATION.
- ON_HOLD.
- CANCELLED.
- DELIVERY_FAILED.
- RETURN_REQUESTED.

The order state must be retrieved from the order management system.

### 5.3 Payment Lifecycle

Payment status is independent of order status.

Possible payment states include:

- PENDING.
- AUTHORIZED.
- PAID.
- FAILED.
- REFUND_PENDING.
- REFUND_INITIATED.
- REFUNDED.
- PARTIALLY_REFUNDED.
- RECONCILIATION_REQUIRED.

A customer may have a payment deduction without a confirmed order. Such cases require payment and order reconciliation.

### 5.4 Delivery Lifecycle

Delivery status is independently maintained and may include:

- NOT_DISPATCHED.
- DISPATCHED.
- IN_TRANSIT.
- OUT_FOR_DELIVERY.
- DELIVERED.
- DELIVERY_FAILED.
- RETURN_TO_ORIGIN.

The assistant must not infer delivery status from order status alone.

## 6. After-Sales Service Lifecycle

After-sales requests may include installation, repair, maintenance and inspection.

A typical service request lifecycle is:

REQUESTED → VALIDATION → SERVICEABILITY_CHECK → ELIGIBILITY_CHECK → APPOINTMENT_PENDING → CONFIRMED → TECHNICIAN_ASSIGNED → IN_PROGRESS → COMPLETED

Alternative states may include:

- REJECTED.
- CANCELLED.
- ON_HOLD.
- CUSTOMER_CONFIRMATION_PENDING.
- PARTS_PENDING.
- RESCHEDULE_REQUIRED.
- UNRESOLVED.

The service request, appointment and technician assignment are separate operational records.

A service request being created does not automatically mean that an appointment is confirmed or a technician has been assigned.

## 7. Warranty and Service Eligibility

Warranty coverage and repair eligibility are separate decisions.

The following must be checked independently:

1. Product identity.
2. Purchase and registration details.
3. Warranty start and expiry dates.
4. Component-specific coverage.
5. Applicable exclusions.
6. Serviceability.
7. Required inspection.
8. Commercial approval, where applicable.
9. Customer acceptance of chargeable work.

The assistant must not represent an unverified warranty claim as approved.

## 8. Business Systems and Responsibilities

| Business information | Responsible system |
|---|---|
| Customer records | Customer management system |
| Customer authentication | Approved authentication service |
| Product catalogue | Product master system |
| Product specifications | Approved product knowledge repository |
| Orders | Order management system |
| Payments | Payment gateway and payment management system |
| Warranty | Warranty management system |
| Service requests | Service management system |
| Appointment slots | Scheduling system |
| Technician allocation | Technician management system |
| Service-centre coverage | Service-centre directory |
| Complaints | Complaint management system |
| Refund execution | Authorized finance/payment workflow |

Each system is responsible for maintaining the authoritative state of its own records.

## 9. Voice Support Assistant — Business Role

The Veyora Voice Support Assistant acts as a conversational interface between customers and approved business systems.

Its responsibilities include:

- Understanding customer intent.
- Collecting required information.
- Retrieving approved knowledge.
- Guiding safe troubleshooting.
- Triggering permitted backend operations.
- Communicating transaction status.
- Maintaining conversational context.
- Escalating cases when required.

The assistant is not the system of record for orders, payments, warranties or service transactions.

## 10. Transaction Safety and Confirmation

Before performing a consequential action, the assistant must:

1. Identify the requested operation.
2. Complete the required customer verification.
3. Retrieve the current business record.
4. Validate eligibility and applicable business rules through the backend.
5. Explain relevant consequences, charges or conditions.
6. Obtain customer confirmation when required.
7. Submit the operation using an authorized backend interface.
8. Verify the resulting transaction state.
9. Communicate only the confirmed outcome.

Customer confirmation does not replace backend authorization or eligibility validation.

## 11. API Failure and Unknown Transaction Outcomes

A timeout does not prove that a backend operation failed.

When an operation has an unknown outcome:

- Check the transaction status before retrying.
- Reuse the original idempotency key for a retry of the same operation.
- Avoid creating duplicate orders, service requests or other transactions.
- Do not claim success or failure until the state is established.
- Communicate that the result is being checked.
- Escalate if the final state cannot be established safely.

The backend remains the source of truth.

## 12. AI and Backend Responsibility Boundary

### AI Service Responsibilities

- Conversation management.
- Intent understanding.
- Retrieval of approved knowledge.
- LangGraph workflow orchestration.
- Tool selection within configured permissions.
- Response generation.
- Conversational context and handoff summaries.

### Business Backend Responsibilities

- Customer authentication and authorization.
- Business-rule validation.
- Product and order records.
- Payment and refund processing.
- Warranty eligibility.
- Serviceability and pricing.
- Appointment and technician assignment.
- Transaction integrity.
- Audit records.

The AI service must access business operations through authorized backend APIs. It must not directly modify business database records or independently determine restricted commercial outcomes.

## 13. Human Handoff

Human support must be involved when:

- The customer requests a human agent.
- The issue cannot be resolved using approved guidance.
- A safety concern is reported.
- A policy exception is required.
- A transaction has an unknown or inconsistent outcome.
- A complaint requires formal escalation.
- The assistant lacks sufficient confidence or authorized capability.

The handoff must preserve relevant context, verification state, case references and completed actions without exposing sensitive authentication information.

## 14. Business Operating Principles

1. Authoritative systems determine business status.
2. Customer verification precedes protected account information or actions.
3. Order, payment and delivery states remain independent.
4. Warranty coverage does not automatically mean repair approval.
5. Chargeable work requires applicable pricing validation and customer acceptance.
6. Appointment confirmation must be distinguished from request creation.
7. Every consequential operation must be traceable.
8. AI must communicate uncertainty honestly.
9. Safety takes precedence over automated troubleshooting.
10. Human teams retain authority over restricted decisions.

## 15. Project Disclaimer

This document describes the fictional Veyora business model for the Voice Support Assistant project.

It is not a representation of an actual commercial organization or production business process.

---

**End of DOC-002 — Business Overview and Operational Model**