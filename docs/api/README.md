# API scope and future contracts

Phase 01 implements only a local diagnostic FastAPI application in
[main.py](../../src/procognito/main.py). It connects to no source and exposes no
privacy enforcement, discovery, policy administration or dashboard operations.

| Method / path | Implemented response | Meaning |
| --- | --- | --- |
| GET /healthz | 200 with status=alive, phase=01 | Process liveness only |
| GET /readyz | 503 with status=not_ready, reason=ENFORCEMENT_UNAVAILABLE | Privacy enforcement is unavailable |

Interactive documentation and OpenAPI routes are disabled. Unknown routes return the
framework's 404 response. The diagnostic surface has no employee authentication because
it has no business operation and is intended for local inspection. It must not be promoted
to a public data service. Follow [deployment requirements](../deployment/requirements.md).

## Planned business API gates

Future versioned operations need authenticated/authorized employee and workload context,
verified task evidence, pinned policy/source versions, bounded request size and explicit
response schemas. A role/task header or request string cannot confer authority.

Query parameters must be separate from SQL text with explicit types. Caller SQL and values
remain ephemeral and absent from audit/log/error payloads. Only the documented SQL subset
is eligible. Unknown dependencies or unsupported capabilities reject before dispatch.
No API handler may call a generic database execution method or bypass service ports.

Discovery operations need administrative scope, bounded asynchronous job contracts,
cancellation and sanitized progress/coverage, never raw samples. Policy changes require
separate authorization, immutable versioning, dependent invalidation and audit.
These are requirements, not endpoints currently available.

## Error and release contracts

Current core exceptions expose fixed codes ENFORCEMENT_UNAVAILABLE and QUERY_REJECTED;
their full business HTTP mapping remains future work. Public errors must never reveal SQL,
literals, DSNs, credentials, source rows or driver tracebacks. Reason codes are allowlisted.

An accepted future response needs current authorization, verified plan/output and required
durable audit acknowledgement before release. An audit write failure cannot silently
degrade into unaudited success. Request IDs support idempotency and lifecycle reconciliation;
an uncertain delivery must not be reported as confirmed client receipt.

Full record-scope, bound-parameter, output-schema and proof-carrying execution contracts
must expand the Phase 01 draft Python records before business routes are implemented.
See [interfaces](../architecture/interface_contracts.md) and [SQL restrictions](../architecture/sql_subset.md).
