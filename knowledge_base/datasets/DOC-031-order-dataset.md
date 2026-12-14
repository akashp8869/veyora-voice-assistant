
# DOC-031 — VEY-DAT-031: Order Dataset

**Company:** Veyora Home Technologies Private Limited  
**Version:** 1.0  
**Status:** APPROVED  
**Category:** DATASET  
**Document Owner:** Order Operations

## 1. Purpose

Define the initial fictional order dataset used by the Veyora Voice Support Agent.

These are seed records for development and testing, not a complete production database.

## 2. Order Schema

| Field | Type | Description |
|---|---|---|
| order_id | UUID | Unique order identifier |
| order_number | VARCHAR | Customer-facing reference |
| customer_id | UUID | Customer foreign key |
| product_id | UUID | Product foreign key |
| quantity | INTEGER | Quantity |
| order_amount | DECIMAL | Order amount |
| order_status | VARCHAR | Order lifecycle status |
| payment_status | VARCHAR | Payment lifecycle status |
| delivery_status | VARCHAR | Delivery lifecycle status |
| order_date | TIMESTAMP | Order creation time |

## 3. Example Records

| Order Number | Customer | Product | Amount | Order Status | Payment Status | Delivery Status |
|---|---|---|---:|---|---|---|
| VY-ORD-10001 | CUS-001 | PRD-002 | ₹32,990 | CONFIRMED | PAID | DELIVERED |
| VY-ORD-10002 | CUS-002 | PRD-001 | ₹38,490 | CONFIRMED | PAID | IN_TRANSIT |
| VY-ORD-10003 | CUS-003 | PRD-003 | ₹42,990 | PROCESSING | PENDING | NOT_DISPATCHED |
| VY-ORD-10004 | CUS-004 | PRD-004 | ₹14,990 | CANCELLED | REFUND_INITIATED | CANCELLED |
| VY-ORD-10005 | CUS-005 | PRD-005 | ₹29,990 | CONFIRMED | PAID | DELIVERED |

## 4. Order State Management

Order, payment and delivery states must remain independent.

The assistant must not assume:

- A successful payment means an order is confirmed.
- A confirmed order means the product has been dispatched.
- A refund initiation means the customer has received the money.
- A cancelled order automatically means the refund is completed.

Each state must be retrieved from its authoritative backend source.

## 5. Data Integrity Requirements

- Each order must have a unique order identifier.
- Customer and product references must point to valid records.
- Order amount must be stored using an appropriate decimal type.
- Order status changes must be auditable.
- Payment and delivery updates must not overwrite unrelated order states.

## 6. AI Assistant Usage

The assistant may:

- Retrieve orders after required customer verification.
- Explain the current order status.
- Retrieve payment and delivery status.
- Initiate permitted order enquiries through backend APIs.

The assistant must not independently modify order, payment or delivery states.
