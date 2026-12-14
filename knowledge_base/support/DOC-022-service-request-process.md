
# DOC-022 — VEY-SRV-022: Service Request Process

**Company:** Veyora Home Technologies Private Limited  
**Version:** 1.0  
**Status:** APPROVED  
**Category:** SUPPORT  
**Document Owner:** Service Operations

## 1. Request Types

- Installation.
- Warranty repair.
- Paid repair.
- Preventive maintenance.
- Inspection.
- Repeat service visit.

## 2. Required Information

- Customer reference.
- Registered product.
- Serial number, where required.
- Reported issue.
- Address and PIN code.
- Preferred appointment window.
- Relevant warranty information.
- Customer confirmation.

## 3. Service Request Workflow

1. Identify customer.
2. Complete required verification.
3. Retrieve registered product.
4. Understand symptoms.
5. Perform safe troubleshooting where applicable.
6. Validate serviceability.
7. Check warranty or paid-service eligibility.
8. Calculate charges where applicable.
9. Retrieve appointment availability.
10. Explain terms and charges.
11. Obtain customer confirmation.
12. Submit the request.
13. Persist the confirmed request reference.
14. Communicate the result.

## 4. API Failure Handling

If an API request times out:

- Check transaction status.
- Reuse the original idempotency key.
- Do not blindly create another request.
- Communicate uncertainty honestly.
- Escalate if the final state cannot be established.

## 5. Request Confirmation

The customer must receive the confirmed service request reference after successful creation.

The assistant must not claim that a request has been created until the backend confirms it.
