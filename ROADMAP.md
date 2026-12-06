# Development roadmap

PROCOGNITO · PARADOX ZERO · ZENITH'26 · BFSI-01

Phase 01 established the architecture and development tools. Implementation starts with
Phase 02. The four required outcomes remain sensitivity tagging, dynamic masking,
PostgreSQL/MySQL source preservation and a complete access/masking audit trail.

| Phase | Dependencies | Implementation | Acceptance evidence |
| --- | --- | --- | --- |
| 01 — Repository foundation | Project brief | Component boundaries, interfaces, documentation, packaging and CI | Import/build, diagnostics, lint/types, links and configuration checks |
| 02 — Connectivity and datasets | 01 | Async PostgreSQL/MySQL adapters, bounded pools, private networking, verified TLS, short-lived service credentials and seeded banking fixtures | Both real databases; wrong identity/certificate/credentials rejected; SELECT-only grants; reproducible fixtures and unchanged source data |
| 03 — PAX-X, SEC-X and PRISM | 02 | Batched metadata, deterministic sampling, versioned evidence, shared predicates, routing and sensitivity rules | Held-out precision/recall/F1, rare/NULL/ambiguous cases, routing baseline agreement, invocation/I/O counts and invalidation |
| 04 — AEGIS and SENTINEL | 03 and trusted identity/task context | Role/task/record authorization, SQL AST resolution and the select-v0 allowlist | Permission matrix; forged/expired grants; all unsupported or unresolved SQL rejected before dispatch |
| 05 — VEIL and PHANTOM | 04 | Typed redaction, partial masks, domain-separated HMAC, protected rewrites and plan/output validation | Exact mask oracles, key/NULL/Unicode cases, seeded disclosure faults and source-integrity checks |
| 06 — APCC | 05 and versioned capabilities | Dialect compilation, independent reference/Pandas evaluation and selective revalidation | PostgreSQL/MySQL/reference agreement, mutation tests, capability changes and complete dependency invalidation |
| 07 — EvidenceGraph | Decision contracts from 03–06 | Durable lifecycle events, provenance, replay, hash chains and externally anchored Ed25519 checkpoints | Event reconciliation, storage/crash failures, tampering/truncation/signature tests and historical replay |
| 08 — LOCKDOWN | 02 and 07; stable runtime interfaces | Mandatory gateway, lease/session revocation, mTLS, configuration drift and recovery | Direct bypass denial, expired/revoked identities, changed grants/routes and measured recovery/revocation bounds |
| 09 — Integration and benchmarks | 06–08 | End-to-end adversarial testing, fault injection and repeatable workload benchmarks | EO1–EO4 on both engines; seeded failures detected; published measurements, environment and residual risks |
| 10 — Dashboard and deployment | 09 and approved frontend choice | Dashboard, synthetic demonstration, operational runbooks and deployment packaging | Authorized UI flows, accessibility, install/rollback/restore, real screenshots and deployment boundary tests |

## Release gates

Private source networking, restricted identities and transport verification begin in
Phase 02. Experiments use isolated synthetic data. Fixture provisioning uses a separate
setup identity; gateway accounts cannot alter business records.

Business readiness remains unavailable until durable audit, complete LOCKDOWN and
integrated adversarial validation pass. Missing policy/identity, stale evidence, unresolved
dependencies, unsupported SQL and required-audit failure prevent result release.

Each phase needs executable evidence against its acceptance criteria. Record failures
and unsupported cases alongside results. Performance targets must be set before evaluation;
empty suites and unmeasured claims do not count as completion.

The frontend remains undecided. Preserve the existing MIT licence. Privileged administrator,
database-host and gateway-runtime compromise remain residual risks.
