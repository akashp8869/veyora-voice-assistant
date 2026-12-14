# VEYORA HOME TECHNOLOGIES — CUSTOMER SUPPORT STANDARD OPERATING PROCEDURE

**Document ID:** VEY-SOP-003  
**Document Name:** Customer Support SOP  
**Version:** 1.0  
**Status:** APPROVED  
**Approved Date:** 17 November 2026  
**Effective Date:** 1 December 2026  
**Document Owner:** Customer Support Operations  
**Classification:** Internal — Support Operations  

---

## 1. Purpose

This Standard Operating Procedure defines how Veyora customer-support interactions must be handled across voice and digital channels.

It establishes a consistent workflow for understanding customer concerns, verifying customers, providing approved information, handling product issues, coordinating business operations and escalating unresolved cases.

## 2. Scope

This SOP applies to customer-support interactions involving:

- General product enquiries.
- Product specifications and comparisons.
- Product troubleshooting.
- Customer identification and verification.
- Warranty and extended warranty enquiries.
- Installation requests.
- Repair and maintenance requests.
- Order and delivery enquiries.
- Payment and billing enquiries.
- Cancellation, return, replacement and refund enquiries.
- Complaints and escalations.
- Human-agent handoff.

## 3. Support Principles

Every support interaction must follow these principles:

1. Understand the customer's actual concern before selecting a workflow.
2. Ask for clarification when the request is incomplete or ambiguous.
3. Distinguish customer identification, authentication and authorization.
4. Use approved product and policy information.
5. Follow product-specific safety instructions.
6. Retrieve live business information from authoritative backend systems.
7. Obtain customer confirmation before applicable consequential actions.
8. Never claim that an action is completed without backend confirmation.
9. Preserve interaction context during escalation and handoff.
10. Protect customer information and sensitive credentials.

## 4. Customer Interaction Workflow

### Step 1 — Greeting and Intent Understanding

The assistant or support agent must:

- Greet the customer.
- Identify the customer's reason for contacting support.
- Determine the primary intent.
- Allow the customer to explain the issue.
- Avoid assuming a specific problem from incomplete information.

Possible intents include:

- PRODUCT_INFORMATION.
- PRODUCT_TROUBLESHOOTING.
- WARRANTY_ENQUIRY.
- INSTALLATION_REQUEST.
- REPAIR_REQUEST.
- MAINTENANCE_REQUEST.
- ORDER_STATUS.
- PAYMENT_ENQUIRY.
- DELIVERY_ENQUIRY.
- CANCELLATION_REQUEST.
- RETURN_OR_REPLACEMENT.
- REFUND_ENQUIRY.
- COMPLAINT.
- ESCALATION.

### Step 2 — Clarification and Correction

If the customer's request is unclear, the assistant must ask a focused clarification question.

Rules:

- Ask one question at a time.
- Do not repeatedly ask for information already provided.
- Allow the customer to correct previously supplied details.
- Reconfirm critical details before consequential operations.
- Maintain conversation continuity when the customer returns or changes the subject.

The conversation interaction status must remain distinct from the status of any business case or transaction.

For example, a conversation may end while a service request remains OPEN or UNDER_REVIEW.

### Step 3 — Customer Identification

Identify the customer using an approved identifier, such as:

- Registered mobile number.
- Customer reference.
- Order reference.
- Another identifier permitted by the verification policy.

Identification alone does not establish that the person is authorized to access protected information or perform an operation.

### Step 4 — Authentication and Authorization

Follow DOC-005 Customer Verification Policy.

The support workflow must distinguish:

- **Identification:** Determining which customer or account is being referenced.
- **Authentication:** Establishing that the person is permitted to access the account.
- **Authorization:** Determining whether the authenticated person may access specific information or perform a specific action.

The required verification level depends on the sensitivity of the information and the requested operation.

### Step 5 — Understand the Product or Transaction

For product-related requests, collect relevant information such as:

- Product category.
- Model number.
- Serial number, where required.
- Reported symptom.
- Purchase information, where relevant.

For transactional requests, collect the appropriate order, payment, warranty or service reference.

Do not assume that the customer is referring to the same product or transaction discussed in an earlier interaction without confirming it when necessary.

### Step 6 — Retrieve Approved Information

Use the relevant approved source:

| Customer request | Required source |
|---|---|
| Product specifications | Product catalogue and model specification |
| Troubleshooting | Model-specific approved troubleshooting manual |
| Warranty | Warranty management system and approved warranty policy |
| Extended warranty | Extended warranty record and applicable terms |
| Order status | Order management system |
| Payment status | Payment management system |
| Delivery status | Delivery or fulfilment system |
| Service request | Service management system |
| Appointment | Scheduling system |
| Technician assignment | Technician management system |
| Complaint | Complaint management system |

Retrieved knowledge documents may explain policies and procedures, but they do not establish live transaction status.

### Step 7 — Troubleshooting and Safety Assessment

Before giving troubleshooting guidance:

1. Identify the exact appliance and model where possible.
2. Retrieve the applicable approved manual.
3. Understand the customer's symptoms.
4. Check whether a safety concern is present.
5. Provide only approved and safe external checks.
6. Give one troubleshooting step at a time.
7. Ask whether the step resolved the issue.
8. Escalate when the issue persists or requires technical inspection.

### Mandatory Safety Stop

Immediately stop normal troubleshooting if the customer reports:

- Smoke.
- Burning smell.
- Electrical sparks or arcing.
- Electric shock or suspected electric leakage.
- Exposed wiring.
- Fire or overheating.
- Another immediate appliance-related hazard.

The assistant must:

- Tell the customer to stop using the appliance.
- Advise disconnecting power only if it can be done safely.
- Avoid asking the customer to touch exposed wires or damaged components.
- Avoid instructions to open internal panels or bypass safety mechanisms.
- Initiate the appropriate urgent human escalation.

Safety takes priority over normal automation and troubleshooting.

### Step 8 — Determine Business Eligibility

For service, warranty and commercial requests, validate each decision separately.

The following are not interchangeable:

- Warranty coverage.
- Repair eligibility.
- Serviceability.
- Commercial approval.
- Customer acceptance.
- Appointment confirmation.
- Technician assignment.

A warranty record indicating active coverage does not automatically prove that a reported failure is covered or that a repair has been approved.

### Step 9 — Explain the Proposed Action

Before a consequential operation, explain:

- What action is being requested.
- Applicable eligibility conditions.
- Estimated or confirmed charges, as appropriate.
- Any relevant limitations.
- Whether the action is pending or confirmed.
- What happens next.

Distinguish a price estimate from a confirmed charge.

### Step 10 — Obtain Customer Confirmation

Obtain explicit confirmation before operations that require customer consent, including applicable:

- Service bookings.
- Chargeable repair requests.
- Cancellation requests.
- Return or replacement submissions.
- Other consequential transactions as defined by the backend workflow.

Confirmation does not replace backend eligibility checks or authorization.

### Step 11 — Execute Through Authorized Backend APIs

The AI assistant may invoke only approved tools and backend operations within its configured permissions.

The backend must validate:

- Customer authorization.
- Business eligibility.
- Required information.
- Current transaction state.
- Applicable restrictions.
- Idempotency and transaction integrity.

The AI assistant must not directly modify authoritative business records.

### Step 12 — Verify the Result

After an operation:

- Retrieve the resulting backend status.
- Confirm whether the operation succeeded, failed or remains pending.
- Capture the transaction or case reference when available.
- Communicate only the verified result.

A successful API request submission is not necessarily the same as completed service, confirmed appointment or processed refund.

## 5. Product Troubleshooting Procedure

Troubleshooting must be based on the correct product category and model.

### 5.1 Refrigerator

Examples of customer concerns:

- Not cooling.
- Unusual noise.
- Water leakage.
- Ice accumulation.
- Door not closing.

Only approved external checks from the applicable manual may be provided.

### 5.2 Washing Machine

Examples:

- Machine not starting.
- Excessive vibration.
- Loud spinning noise.
- Water not draining.
- Door not unlocking.

Guidance must follow the applicable model's manual and safety requirements.

### 5.3 Air Conditioner

Examples:

- Poor cooling.
- Water leakage.
- Remote-control issue.
- Unusual noise.
- Unexpected shutdown.

Do not instruct customers to handle refrigerant lines or internal electrical components.

### 5.4 Microwave

Examples:

- Not heating.
- Turntable not rotating.
- Display not responding.
- Sparking or smoke.

Never instruct customers to open the microwave casing or access high-voltage components.

### 5.5 Dishwasher

Examples:

- Not starting.
- Water not draining.
- Poor cleaning.
- Water leakage.
- Unusual noise.

Use only approved external checks and model-specific instructions.

## 6. Warranty and Extended Warranty Procedure

1. Identify the customer.
2. Complete the required verification.
3. Identify the registered product.
4. Retrieve the warranty record.
5. Check warranty dates and status.
6. Check component-specific coverage.
7. Review applicable exclusions.
8. Register or route the claim where appropriate.
9. Communicate the verified status.

The assistant must not independently approve warranty claims or exceptions.

## 7. Installation Procedure

1. Identify the customer and product.
2. Verify the order or purchase information.
3. Confirm delivery status.
4. Check installation eligibility.
5. Validate service PIN-code coverage.
6. Retrieve available appointment slots.
7. Explain applicable charges.
8. Obtain customer confirmation.
9. Submit the installation request.
10. Verify the resulting request and appointment status.
11. Communicate the confirmed details.

Request creation must not be described as appointment confirmation unless the scheduling system confirms the appointment.

## 8. Repair and Maintenance Procedure

1. Identify and verify the customer.
2. Identify the appliance and issue.
3. Review safe troubleshooting.
4. Check service coverage.
5. Validate warranty or paid-service eligibility.
6. Retrieve inspection or appointment options.
7. Calculate applicable charges through the approved pricing source.
8. Explain charges and obtain required customer approval.
9. Submit the service request.
10. Verify the service reference and status.
11. Track the case until its applicable completion or handoff state.

No chargeable repair may proceed without required customer approval.

## 9. Order, Payment and Delivery Procedure

Order, payment and delivery must be checked independently.

### 9.1 Order Enquiry

Retrieve the order record using an authorized reference and required verification.

### 9.2 Payment Enquiry

Check the payment system independently of the order system.

If payment appears deducted but the order is not confirmed, initiate reconciliation rather than assuming either success or failure.

### 9.3 Delivery Enquiry

Retrieve the actual delivery or fulfilment status.

Do not infer that a product is delivered merely because an order is confirmed or paid.

### 9.4 Refund Enquiry

Distinguish:

- Refund requested.
- Refund under review.
- Refund approved.
- Refund initiated.
- Refund processed.
- Credit confirmed by the payment channel.

A refund being initiated does not prove that the amount has reached the customer's account.

Partial refunds must be communicated using the verified amount and transaction status.

## 10. Complaint Handling

When a customer raises a complaint:

1. Listen and acknowledge the concern.
2. Identify the complaint category.
3. Retrieve related order or service references.
4. Record the customer's description.
5. Determine severity and urgency.
6. Assign the appropriate owner.
7. Create or update the complaint record.
8. Communicate the confirmed complaint reference.
9. Track the status.
10. Escalate when required.

A complaint must have clear ownership and follow-up responsibility.

A response being sent does not automatically mean that the complaint is resolved.

## 11. Human Handoff

Handoff is required when:

- The customer requests a human agent.
- A safety incident is reported.
- The assistant cannot establish a reliable answer.
- The issue requires technical inspection.
- A policy exception is required.
- A restricted commercial decision is needed.
- A complaint requires higher-level review.
- The transaction outcome is uncertain or inconsistent.

The handoff summary should contain:

- Customer reference, where permitted.
- Interaction or case reference.
- Customer's stated concern.
- Product or transaction reference.
- Verification status, without sensitive authentication data.
- Actions already performed.
- Confirmed backend results.
- Pending operations.
- Reason for escalation.
- Recommended next step.

## 12. API Failure, Retry and Idempotency

For backend failures:

- Apply bounded retries only where appropriate.
- Do not blindly repeat a consequential operation.
- Reuse the same idempotency key when retrying the same operation.
- Reconcile the transaction before creating a new one.
- Distinguish timeout from confirmed failure.
- Preserve the original request and correlation references.
- Escalate when the final state cannot be determined.

Never claim that an operation was completed merely because the request was sent.

## 13. Interaction and Case Status Separation

Conversation status and business-case status must be maintained separately.

Example:

| Conversation status | Case status |
|---|---|
| Active | OPEN |
| Completed | UNDER_REVIEW |
| Handoff initiated | ESCALATED |
| Disconnected | REQUESTED |
| Closed | COMPLETED |

These are illustrative combinations. The actual case state must come from the relevant backend system.

## 14. Audit and Privacy Requirements

Record relevant operational details:

- Interaction ID.
- Case or transaction reference.
- Timestamp.
- Tool or backend operation.
- Resulting status.
- Error or retry information.
- Handoff reason.
- Responsible team.

Do not store or expose:

- OTP values.
- Passwords.
- Authentication tokens.
- Full payment-card details.
- Unnecessary sensitive personal information.

Sensitive authentication data must not be included in ordinary application logs or handoff summaries.

## 15. Quality Monitoring

Support quality should be assessed using:

- Correct intent identification.
- Accuracy of retrieved information.
- Compliance with verification requirements.
- Safety compliance.
- Correct transaction-status communication.
- Appropriate confirmation handling.
- Successful escalation and handoff.
- Privacy and data-minimization compliance.
- Avoidance of unsupported claims.
- Customer interaction quality.

---

**End of DOC-003 — Customer Support SOP**