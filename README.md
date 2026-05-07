# Paxos Sandbox API Exercise

## Overview

This project demonstrates end-to-end interaction with the Paxos Sandbox
API, including authentication, read operations, order execution, and
error handling.

------------------------------------------------------------------------

## What I Attempted

-   Authenticated using OAuth2 client credentials
-   Retrieved profile data using a read-only endpoint
-   Funded a sandbox profile
-   Executed a market buy order
-   Retrieved and validated the order lifecycle
-   Intentionally triggered and analyzed multiple API errors

------------------------------------------------------------------------

## Endpoints Used

### Authentication

-   POST /oauth2/token\
    Scope(s):
    -   funding:read_profile
    -   exchange:write_order
    -   exchange:read_order

### Read-Only

-   GET /v2/profiles\
    → Retrieved available profile IDs

### Sandbox Flow (Orders)

-   POST /v2/profiles/{profile_id}/orders\
    → Created market BUY order (ETHUSD)

-   GET /v2/profiles/{profile_id}/orders/{id}\
    → Retrieved order status and execution details

### Funding (Sandbox prerequisite)

-   Sandbox fiat deposit (via funding scope)

------------------------------------------------------------------------

## Key Observations

-   Paxos cleanly separates:
    -   Authentication errors (401)
    -   Authorization errors (403)
    -   Validation errors (400)
    -   Resource errors (404)
-   Error responses are structured and consistent:
    -   type, title, status, detail, and sometimes meta
-   Order lifecycle is fast in sandbox:
    -   PENDING_SUBMISSION → FILLED
-   Market orders default to IOC (Immediate or Cancel)

------------------------------------------------------------------------

## Error Testing & Customer Explanation

### Example Error: Insufficient Scopes (403)

Error: { "title": "Forbidden", "detail": "insufficient scopes: found
'funding:read_profile', required one of '\[exchange:write_order\]'" }

Customer Explanation:

-   Cause:\
    The access token was generated without the required permission
    (exchange:write_order).

-   Impact:\
    The request is authenticated but not authorized, so the API rejects
    the operation.

-   Resolution:\
    Regenerate the OAuth token including the required scope:
    exchange:write_order

------------------------------------------------------------------------

## Commands / Scripts Used

### Run Auth Test

python auth.py

### Run Full Order Flow

python sandbox_flow.py

### Run Error Tests

python error_tests.py

Note: All credentials are loaded via .env and are not included in this
repo.

------------------------------------------------------------------------

## Suggestions for Paxos (Technical Support → Product)

1.  Improve Error Messaging Consistency\
    Standardize the "type" field across all responses.

2.  Sandbox Funding Visibility\
    Provide clearer onboarding or auto-fund default profiles.

3.  Scope Discovery UX\
    Suggest required scopes directly in error responses.

4.  Order Lifecycle Visibility\
    Provide more granular intermediate order states.

5.  Developer Quickstart Flow\
    Include a full Create + Get Order example in docs.

------------------------------------------------------------------------

## Final Summary

This implementation demonstrates a complete Paxos API workflow: -
Authentication - Data retrieval - Trade execution - Error handling

It validates both successful and failure scenarios, showing readiness to
support real-world API integrations and customer issues.
