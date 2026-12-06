# Threat model

Status: design review baseline for Phase 01. Controls below are planned unless explicitly identified as scaffold behavior; no penetration-testing result is asserted.

## Assets and trust boundaries

Assets include customer records, classification evidence, employee identity, task assignments, policy versions, source credentials, masking keys, signing keys, query plans and audit history. Boundaries separate the employee client, identity provider, mandatory gateway, private databases, Vault/key service, administrative control plane and independently retained audit checkpoints. Synthetic development data is separate from production data.

The intended attacker may be an authenticated employee exceeding an assigned task, a stolen employee session, a network adversary, a malicious query author, a user attempting direct database access, or an actor with access to one log/event store. Database administrators and host administrators are privileged residual adversaries; infrastructure cannot promise protection after full database-host compromise.

## Threats and planned responses

| Threat | Proposed controls | Required evidence |
|---|---|---|
| Excessive role access | AEGIS approved tasks, record scope and minimum disclosure | Role/task/record authorization matrix and deny tests |
| PII missed by sparse sampling | PRISM uncertainty, conservative protection, coverage and rare-PII fixtures | Recall and unresolved-coverage report |
| SQL injection or hidden dependencies | Bound parameters, AST allowlist, full lineage and no raw execution escape hatch | Dialect corpus, malformed/unsupported and adversarial tests |
| Predicate/join/order inference | Separate field-use authorization; initial subset exclusions; PHANTOM checks | Sensitive-use and protected-view equivalence tests |
| Gateway bypass | Private networks, gateway-only accounts, ACLs, mTLS and negative routing tests | Tests from an employee/unauthorized network identity |
| Stolen service credential | Short TTL, least privilege, revocation, network identity and rotation | Expiry/revocation and pool invalidation tests |
| Stale policy/capabilities | Pinned versions, dependency invalidation and drift gating | Change-triggered tests, including concurrent changes |
| Raw samples/results in logs | Transient buffers, allowlisted event schemas, response/log separation | Sentinel-value scans and failure-path tests |
| Audit tampering or omission | Lifecycle reconciliation, hash chain, signed external checkpoints | Tamper tests, truncation tests and crash recovery |
| Masking-key compromise/linkability | Vault boundary, domain separation, limited linkage purpose and rotation | Key isolation and rotation tests |
| Resource exhaustion | Time/row/byte/connection limits and cancellation | Bounded-load and cancellation measurements |

## Review triggers

Review this model before widening SQL support, adding a source dialect, enabling gateway-side raw-data masking, adopting a frontend, changing key management, exposing networks, modifying event retention or adding external services. [Residual risks](residual_risks.md) and [LOCKDOWN](lockdown.md) remain part of every release review.
