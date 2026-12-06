# Authorization model

Status: proposed; no identity verification or policy evaluator is implemented in Phase 01.

AEGIS combines a verified employee identity, organizational roles, an approved business task, record scope, sensitivity labels and a pinned policy version. Every request begins denied. A policy may grant protected disclosure only when every required condition is satisfied; role membership alone cannot authorize a business task or all customer records.

## Decision inputs

Identity comes from a trusted issuer and mTLS service boundary, with issuer, audience, expiry and revocation checks. Roles are resolved from trusted claims or a policy store. The employee supplies a task reference, not an unrestricted purpose string; the service verifies that the actor is assigned that task and that it is active. A complaint task may scope access to one complaint, its customer and associated transaction records.

Record scope is represented as a validated predicate over allowlisted columns. The compiler injects this scope and combines it with any permitted user predicate using explicit AST conjunction. A caller cannot weaken scope through `OR`, aliases, subqueries or NULL behavior. Unsupported scope expressions deny instead of approximating authorization.

## Policy result

A decision identifies the allowed relation, columns, permitted use of each column, required masks, record scope, task, reason codes, policy version and expiry. Uses are separate: permission to project a masked field does not permit filtering, joining, ordering, grouping, aggregating or applying functions to its unmasked value.

When multiple rules apply, explicit deny wins; mask composition must select a demonstrably no-more-disclosing transformation or deny. There is no implicit ordering in which keyed hashing is always safer than partial masking. Unresolved columns are treated as protected and denied or fully redacted under explicit policy. A zero-label catalogue entry still requires authorization.

## Example policy intention

A support employee assigned a failed-transfer complaint may receive transaction amount and status for that complaint. PAN and Aadhaar may be fully redacted; an account number or mobile number may expose only an approved suffix. Balance is excluded. This describes an illustrative future policy, not executable policy syntax or observed product behavior.

## Acceptance evidence

Phase 04 must test missing/forged/expired identity, unassigned/closed task, wrong customer, record-scope injection, policy revocation, conflicting rules, unknown sensitivity, stale catalogue and policy races. All denial paths must release no protected rows and create sanitized decision events. Authentication and policy deployment must pass LOCKDOWN integration checks before an external query route is enabled.
