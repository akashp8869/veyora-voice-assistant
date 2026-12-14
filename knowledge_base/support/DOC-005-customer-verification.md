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

This policy defines how Veyora identifies customers, authenticates their identity and validates authorization before providing protected account information or performing customer-related operations.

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
2. Verification requirements must match the sensitivity of the requested information or action.
3. A customer identifier alone does not prove identity.
4. Authentication does not automatically authorize every operation.
5. Backend systems must enforce authorization independently of the AI assistant.
6. OTP values and authentication secrets must never be exposed in conversational responses or ordinary logs.
7. Verification results must be traceable without storing unnecessary sensitive information.
8. Verification must be repeated when the security context requires it.
9. Failed or uncertain verification must not be bypassed.
10. Human support must handle exceptional verification cases.

## 4. Identification, Authentication and Authorization

### 4.1 Identification

Identification determines which customer or account is being referenced.

Permitted identifiers may include:

- Registered mobile number.
- Customer ID.
- Order reference.
- Service request reference.
- Another approved customer identifier.

An identifier is used to locate the relevant account or record. It does not independently establish that the person providing it owns or controls that account.

### 4.2 Authentication

Authentication establishes that the person interacting with support is authorized to access the relevant customer account.

Authentication may use an approved verification mechanism such as an OTP challenge sent through a registered channel.

### 4.3 Authorization

Authorization determines whether the authenticated person is permitted to access specific information or perform a particular operation.

Authorization must be checked by the backend for every protected operation.

For example, a customer may be authenticated but still not be authorized to:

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

**Purpose:** Identify the customer or locate a relevant record before initiating an approved verification process.

Examples:

- Locating an order reference.
- Identifying a registered product.
- Starting a warranty enquiry.
- Finding an existing service reference.

Requirements:

- Collect an approved identifier.
- Use it only for the intended lookup or verification workflow.
- Do not disclose protected information solely because the identifier was supplied.
- Complete additional authentication when required.

### Level 2 — Customer Authentication

**Purpose:** Confirm that the person is permitted to access protected customer-specific information.

Examples:

- Viewing protected order details.
- Accessing registered product information.
- Checking customer-specific warranty details.
- Accessing protected service history.
- Retrieving customer-specific payment or delivery information.

Requirements:

- Complete an approved authentication challenge.
- Validate the result through the backend authentication service.
- Confirm that the authentication result is valid and applicable to the requested account.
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

- Complete the required customer authentication.
- Validate authorization for the specific operation.
- Check current business status and eligibility.
- Explain relevant consequences and charges.
- Obtain customer confirmation where required.
- Execute only through an authorized backend operation.
- Verify the resulting transaction status.

Some operations may require additional human approval. Customer authentication and confirmation do not replace that approval.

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

## 6. OTP Verification Controls

### 6.1 OTP Generation

OTP generation must be handled by an approved authentication service.

The AI assistant must not generate its own OTP values or treat a language-model response as an authentication result.

### 6.2 OTP Delivery

OTP delivery must use the customer's registered and approved verification channel.

The assistant may communicate that a verification code has been sent when the backend confirms the delivery or request status.

### 6.3 OTP Validation

OTP validation must be performed by the authentication backend.

The backend must validate:

- Whether the OTP is associated with the correct verification challenge.
- Whether the OTP is valid.
- Whether it has expired.
- Whether it has already been used.
- Whether the attempt limit has been exceeded.
- Whether the challenge is associated with the intended customer or account.

### 6.4 OTP Confidentiality

The assistant must never:

- Ask the customer to disclose an OTP to the conversational model.
- Repeat an OTP aloud.
- Store OTP values in conversation memory.
- Include OTP values in application logs.
- Include OTP values in human handoff summaries.
- Expose OTP values to unrelated tools or agents.

The verification workflow must be completed through the approved authentication mechanism.

### 6.5 OTP Expiry and Retry

If an OTP expires or validation fails:

- Inform the customer that verification was not completed.
- Follow the backend's resend and retry rules.
- Respect configured attempt limits and cooldown periods.
- Do not bypass lockout or rate-limiting controls.
- Escalate when the customer cannot complete the approved process.

Exact OTP validity periods, attempt limits and cooldown durations must be configured by the authentication system rather than invented by the AI assistant.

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

Before accessing or modifying customer-specific records, the system must establish that the requested record belongs to the authenticated customer or that the customer has another valid authorization.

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

- Incorrect OTP.
- Expired OTP.
- Too many attempts.
- Unavailable registered mobile number.
- Customer-record mismatch.
- Authentication service failure.
- Suspected account compromise.
- Unclear or disputed ownership.

When verification fails:

1. Do not disclose protected information.
2. Do not perform the requested protected operation.
3. Communicate the failure in simple language.
4. Follow the authentication backend's retry rules.
5. Avoid revealing unnecessary details about the account or security configuration.
6. Offer the approved alternative verification or support process.
7. Escalate suspected fraud, ownership disputes or repeated failures.

### 10.1 Authentication Service Unavailable

If the authentication service is unavailable:

- Do not treat the customer as verified.
- Do not bypass the verification requirement.
- Avoid performing protected operations.
- Communicate that verification cannot currently be completed.
- Retry only according to the configured operational policy.
- Route the case to the appropriate support process.

## 11. AI Assistant Restrictions

The Veyora AI assistant must not:

- Treat a customer's name or mobile number as sufficient authentication.
- Reveal protected information before required verification.
- Decide customer ownership using conversational assumptions.
- Accept an OTP value as verified without backend validation.
- Generate or fabricate authentication success.
- Bypass failed verification.
- Override account authorization.
- Modify authentication or security settings without an authorized workflow.
- Expose OTPs, passwords, access tokens or other credentials.
- Approve restricted financial or warranty operations.
- Claim an operation succeeded without backend confirmation.

The AI assistant may:

- Explain the verification process.
- Collect permitted identifiers.
- Trigger an approved authentication challenge.
- Retrieve verification status.
- Continue when the backend confirms the required verification.
- Request human assistance for exceptional cases.

## 12. Backend Responsibilities

The backend authentication and business systems are responsible for enforcing verification and authorization.

They must provide:

- Customer-to-account association.
- Authentication challenge creation.
- OTP delivery integration.
- OTP validation.
- Expiry and attempt-limit enforcement.
- Session or verification-state management.
- Role and permission checks where applicable.
- Record ownership validation.
- Operation-level authorization.
- Rate limiting and abuse prevention.
- Security event recording.
- Appropriate failure responses.

The AI service must consume these results through authorized APIs.

The language model must not independently determine whether a customer is authenticated or authorized.

## 13. Verification State and Session Handling

Verification state must be maintained by the trusted authentication or backend service.

The system must consider:

- Customer identity.
- Verification method.
- Verification result.
- Verification timestamp.
- Applicable session or challenge.
- Permitted scope.
- Expiry or invalidation.
- Relevant security events.

A previous successful verification must not be assumed to authorize every future request.

The backend must determine whether the verification is still valid for the requested operation.

## 14. Audit and Logging Requirements

The system must record relevant verification events, including:

- Interaction reference.
- Customer reference, where permitted.
- Verification challenge reference.
- Verification method.
- Verification result.
- Timestamp.
- Failure category.
- Related operation.
- Authorization outcome.
- Escalation reference, where applicable.

Do not record:

- Plaintext OTP values.
- Passwords.
- Authentication tokens.
- Secret credentials.
- Full payment-card information.
- Unnecessary sensitive customer information.

Logs must support authorized security review and operational investigation while following applicable access and retention controls.

## 15. Security and Privacy Requirements

- Collect only information required for the requested workflow.
- Use approved authentication channels.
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
- Authentication repeatedly fails.
- The authentication service is unavailable and no approved alternative exists.
- A restricted operation is requested.
- A policy exception is required.
- The backend returns an inconsistent or uncertain authorization result.

The handoff must include the reason for escalation and relevant non-sensitive references. It must never include OTP values, passwords or authentication tokens.

## 17. Compliance and Quality Checks

Verification workflows should be monitored using:

- Correct identification handling.
- Authentication success and failure handling.
- Authorization enforcement.
- Record ownership validation.
- OTP confidentiality.
- Rate-limit compliance.
- Third-party authorization handling.
- Verification-state expiry.
- Audit completeness.
- Sensitive-data minimization.
- Correct escalation.
- Prevention of unauthorized information disclosure.

---

**End of DOC-005 — Customer Verification Policy**