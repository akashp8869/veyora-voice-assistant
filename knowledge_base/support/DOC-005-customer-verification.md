# VEYORA HOME TECHNOLOGIES — CUSTOMER VERIFICATION POLICY

**Document ID:** VEY-VER-005  
**Document Name:** Customer Verification Policy  
**Version:** 1.0  
**Status:** APPROVED  
**Approved Date:** 17 November 2026  
**Effective Date:** 1 December 2026  
**Document Owner:** Customer Support and Security Operations  
**Classification:** Internal — Customer Identity, Authentication and Authorization  

---

## 1. Purpose

This policy defines how Veyora identifies customers, verifies their identity and validates authorization before providing protected account information or performing customer-related operations.

It establishes verification requirements for the AI Voice Support Assistant, customer-support representatives and integrated backend systems.

## 2. Scope

This policy applies to:

- Customer account enquiries.
- Registered product information.
- Order and delivery information.
- Payment and billing information.
- Warranty records.
- Service requests and appointments.
- Cancellation requests.
- Return and replacement requests.
- Refund enquiries and operations.
- Complaint and escalation records.
- Requests made by third parties on behalf of customers.

## 3. Core Verification Principles

1. Identification, authentication and authorization are separate checks.
2. Customer verification requires two factors: registered phone number and Customer ID.
3. Both factors must match the customer records in the database.
4. Verification is performed through a direct database lookup.
5. No OTP, SMS or verification code is generated or sent.
6. Authentication does not automatically authorize every operation.
7. Backend systems must enforce authorization independently of the AI assistant.
8. Verification results must be traceable without storing unnecessary sensitive information.
9. Verification must be repeated when the security context requires it.
10. Failed or uncertain verification must not be bypassed.
11. Human support must handle exceptional verification cases.

## 4. Identification, Authentication and Authorization

### 4.1 Identification

Identification determines which customer or account is being referenced.

Permitted identifiers include:

- Registered phone number (10 digits).
- Customer ID (2 digits).
- Order reference.
- Service request reference.
- Another approved customer identifier.

The registered phone number and Customer ID are used together to locate and verify the relevant customer record.

An identifier alone does not independently establish customer identity.

### 4.2 Authentication

Authentication establishes that the person interacting with support matches the customer records.

The assistant verifies customer identity using **two factors**:

1. **Registered phone number** (10 digits).
2. **Customer ID** (2 digits).

Verification is a direct database lookup — no OTP, SMS, or verification code is sent.

If both factors match the customer records, the customer is verified for this conversation.

If they don't match, the assistant asks the customer to re-check their details.

### 4.3 Authorization

Authorization determines whether the verified customer is permitted to access specific information or perform a particular operation.

Authorization must be checked by the backend for every protected operation.

For example, a customer may be verified but still not be authorized to:

- Access another customer's account.
- Change another customer's registered details.
- Cancel an order belonging to another person.
- Approve a refund.
- Override a warranty decision.
- Access restricted business records.

## 5. Verification Levels

Verification must be proportional to the sensitivity of the request.

### Level 0 — General Information

**Purpose:** Provide non-personal, publicly available or approved general information.

Examples:

- Product features.
- General operating guidance.
- Public product specifications.
- General warranty-policy explanation.
- General installation guidance.

Requirements:

- No customer authentication is required.
- Do not disclose customer-specific information.
- Do not retrieve protected account records.

### Level 1 — Customer Identification

**Purpose:** Identify the customer or locate a relevant record before completing customer verification.

Examples:

- Locating an order reference.
- Identifying a registered product.
- Starting a warranty enquiry.
- Finding an existing service reference.

Requirements:

- Collect the registered phone number and Customer ID when verification is required.
- Validate the details against the customer database.
- Use the information only for the intended lookup or verification workflow.
- Do not disclose protected information solely because an identifier was supplied.

### Level 2 — Customer Authentication

**Purpose:** Confirm that the person is permitted to access protected customer-specific information.

Examples:

- Viewing protected order details.
- Accessing registered product information.
- Checking customer-specific warranty details.
- Accessing protected service history.
- Retrieving customer-specific payment or delivery information.

Requirements:

- Collect the registered phone number (10 digits).
- Collect the Customer ID (2 digits).
- Perform a direct database lookup.
- Verify that both factors match the same customer record.
- Confirm that the verification result is valid and applicable to the requested account.
- Do not accept a customer-provided claim of successful verification without backend confirmation.

### Level 3 — Sensitive or Consequential Operations

**Purpose:** Protect sensitive customer information and operations that may change business records or create commercial consequences.

Examples:

- Changing protected customer information.
- Submitting an eligible cancellation request.
- Initiating a return or replacement request.
- Booking or changing a service appointment where required.
- Initiating another consequential operation permitted by business policy.

Requirements:

- Complete the required customer verification.
- Validate authorization for the specific operation.
- Check current business status and eligibility.
- Explain relevant consequences and charges.
- Obtain customer confirmation where required.
- Execute only through an authorized backend operation.
- Verify the resulting transaction status.

Some operations may require additional human approval. Customer verification and confirmation do not replace that approval.

### Level 4 — Restricted or Exceptional Operations

**Purpose:** Handle operations requiring elevated business or security authority.

Examples:

- Refund approval.
- Warranty exceptions.
- Compensation approval.
- Commercial policy exceptions.
- Disputed customer ownership.
- Suspected fraud.
- Sensitive account-security changes.

Requirements:

- Route the case to the authorized human team.
- Preserve the relevant case and verification context.
- Do not allow the AI assistant to independently approve or override the decision.
- Record the authorized decision through the relevant backend process.

## 6. Customer Verification Policy

The assistant verifies customer identity using **two factors**:

1. **Registered phone number** (10 digits).
2. **Customer ID** (2 digits).

Verification is a direct database lookup — no OTP, SMS, or verification code is sent.

If both factors match the customer records, the customer is verified for this conversation.

If they don't match, the assistant asks the customer to re-check their details.

**Assistant behavior:**

- Ask for phone number and customer ID.
- Never claim to send a verification code, OTP, or SMS.
- If the customer asks "did you send me a code?" — clarify that verification is done directly, no code is sent.

### 6.1 Database Verification

Customer verification must be performed through an approved backend database lookup.

The backend must validate:

- Whether the registered phone number contains exactly 10 digits.
- Whether the Customer ID contains exactly 2 digits.
- Whether both values match the same customer record.
- Whether the customer record is valid and available.
- Whether the verification result applies to the intended customer account.

### 6.2 Verification Result

If both factors match:

- Mark the customer as verified for the current conversation.
- Allow the assistant to continue with the applicable customer-specific workflow.
- Enforce authorization independently for every protected operation.

If either factor does not match:

- Do not treat the customer as verified.
- Ask the customer to re-check their phone number and Customer ID.
- Do not disclose protected customer information.
- Do not perform protected operations.

### 6.3 Verification Confidentiality

The assistant must never:

- Claim that an OTP has been generated or sent.
- Claim that an SMS or verification code has been sent.
- Ask the customer to provide an OTP.
- Invent or fabricate a successful verification result.
- Reveal unnecessary customer information during verification.
- Expose passwords, access tokens or other credentials.

The verification workflow must be completed through the approved backend database lookup.

### 6.4 Verification Failure and Retry

If the supplied details do not match:

- Inform the customer that the details could not be verified.
- Ask the customer to re-check the registered phone number and Customer ID.
- Follow the backend's configured retry and rate-limiting rules.
- Do not bypass security controls.
- Escalate when the customer cannot complete verification.

## 7. Authorization Rules by Request Type

| Request type | Verification requirement | Authorization requirement |
|---|---|---|
| General product information | Level 0 | No customer-specific access |
| Product specifications | Level 0 | No customer-specific access |
| Customer-specific product registration | Level 2 | Access to the relevant customer record |
| Order status | Level 2 | Access to the relevant order |
| Payment details | Level 2 or higher as configured | Access to the relevant payment record |
| Warranty details | Level 2 | Access to the registered product and warranty |
| Service history | Level 2 | Access to the relevant customer and service records |
| New service request | Applicable customer verification | Backend service eligibility and authorization |
| Appointment change | Level 3 where required | Permission to modify the relevant appointment |
| Cancellation | Level 3 where required | Order-state and cancellation eligibility |
| Return or replacement | Level 3 where required | Return eligibility and authorized processing |
| Refund approval | Level 4 | Authorized human or finance approval |
| Warranty exception | Level 4 | Authorized warranty approval |
| Customer ownership dispute | Level 4 | Human review |

The backend must enforce the actual authorization rules for each operation.

## 8. Customer Ownership Validation

Before accessing or modifying customer-specific records, the system must establish that the requested record belongs to the verified customer or that the customer has another valid authorization.

Ownership validation may include:

- Customer ID association.
- Registered mobile association.
- Order-to-customer relationship.
- Product-registration relationship.
- Warranty-to-customer relationship.
- Service-request ownership.
- Another approved business relationship.

A customer knowing an order number, serial number or another reference does not automatically establish ownership.

The backend must validate record relationships before returning protected information or accepting a modification.

## 9. Third-Party Requests

A person contacting support on behalf of another customer must not automatically receive access to that customer's information.

Examples include:

- Family members.
- Friends.
- Retailer representatives.
- Delivery personnel.
- Technicians.
- Other third-party callers.

The support system must determine whether the person has an approved authorization or delegation.

Where delegated access is supported:

- Validate the delegation through the approved process.
- Confirm its scope.
- Confirm that it is still valid.
- Restrict access to the permitted information and actions.
- Record the authorization reference.

If ownership or authority cannot be established, route the request for human review.

## 10. Verification Failure Handling

Verification may fail because of:

- Incorrect phone number.
- Incorrect Customer ID.
- Customer-record mismatch.
- Too many verification attempts.
- Unavailable customer record.
- Database connectivity failure.
- Suspected account compromise.
- Unclear or disputed ownership.

When verification fails:

1. Do not disclose protected information.
2. Do not perform the requested protected operation.
3. Communicate the failure in simple language.
4. Follow the backend's retry rules.
5. Avoid revealing unnecessary details about the account or security configuration.
6. Ask the customer to re-check their details.
7. Escalate suspected fraud, ownership disputes or repeated failures.

### 10.1 Database Service Unavailable

If the customer database or verification service is unavailable:

- Do not treat the customer as verified.
- Do not bypass the verification requirement.
- Avoid performing protected operations.
- Communicate that verification cannot currently be completed.
- Retry only according to the configured operational policy.
- Route the case to the appropriate support process.

## 11. AI Assistant Restrictions

The Veyora AI assistant must not:

- Treat a customer's name or mobile number alone as sufficient verification.
- Reveal protected information before required verification.
- Decide customer ownership using conversational assumptions.
- Accept a customer-provided claim of successful verification without backend confirmation.
- Generate or fabricate authentication success.
- Bypass failed verification.
- Override account authorization.
- Modify authentication or security settings without an authorized workflow.
- Claim to send OTPs, SMS messages or verification codes.
- Expose passwords, access tokens or other credentials.
- Approve restricted financial or warranty operations.
- Claim an operation succeeded without backend confirmation.

The AI assistant may:

- Explain the verification process.
- Collect the registered phone number and Customer ID.
- Trigger an approved database verification lookup.
- Retrieve verification status.
- Continue when the backend confirms the required verification.
- Request human assistance for exceptional cases.

## 12. Backend Responsibilities

The backend authentication and business systems are responsible for enforcing verification and authorization.

They must provide:

- Customer-to-account association.
- Registered phone number validation.
- Customer ID validation.
- Direct database lookup.
- Matching of both verification factors against the same customer record.
- Verification-state management.
- Role and permission checks where applicable.
- Record ownership validation.
- Operation-level authorization.
- Rate limiting and abuse prevention.
- Security event recording.
- Appropriate failure responses.

The AI service must consume these results through authorized APIs.

The language model must not independently determine whether a customer is authenticated or authorized.

## 13. Verification State and Session Handling

Verification state must be maintained by the trusted backend service.

The system must consider:

- Customer identity.
- Verification method.
- Verification result.
- Verification timestamp.
- Applicable conversation or session.
- Permitted scope.
- Expiry or invalidation.
- Relevant security events.

A previous successful verification must not be assumed to authorize every future request.

The backend must determine whether the verification is still valid for the requested operation.

## 14. Audit and Logging Requirements

The system must record relevant verification events, including:

- Interaction reference.
- Customer reference, where permitted.
- Verification method.
- Verification result.
- Timestamp.
- Failure category.
- Related operation.
- Authorization outcome.
- Escalation reference, where applicable.

Do not record:

- Passwords.
- Authentication tokens.
- Secret credentials.
- Full payment-card information.
- Unnecessary sensitive customer information.

Logs must support authorized security review and operational investigation while following applicable access and retention controls.

## 15. Security and Privacy Requirements

- Collect only information required for the requested workflow.
- Use approved database verification.
- Restrict access to customer records.
- Validate authorization at the backend.
- Protect verification and session data.
- Apply appropriate rate limits.
- Avoid exposing account-existence information unnecessarily.
- Preserve traceability for security-sensitive actions.
- Escalate suspected fraud or account compromise.
- Follow the applicable privacy and data-retention requirements.

## 16. Human Escalation Conditions

Human review is required when:

- Customer ownership is disputed.
- A third party cannot establish authorization.
- Account compromise is suspected.
- Customer verification repeatedly fails.
- The database or verification service is unavailable and no approved alternative exists.
- A restricted operation is requested.
- A policy exception is required.
- The backend returns an inconsistent or uncertain authorization result.

The handoff must include the reason for escalation and relevant non-sensitive references. It must never include passwords or authentication tokens.

## 17. Compliance and Quality Checks

Verification workflows should be monitored using:

- Correct identification handling.
- Registered phone number validation.
- Customer ID validation.
- Correct database matching.
- Verification success and failure handling.
- Authorization enforcement.
- Record ownership validation.
- Rate-limit compliance.
- Third-party authorization handling.
- Verification-state expiry.
- Audit completeness.
- Sensitive-data minimization.
- Correct escalation.
- Prevention of unauthorized information disclosure.
- Compliance with the no-OTP and no-SMS verification policy.

---

**End of DOC-005 — Customer Verification Policy**