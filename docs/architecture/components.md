# Component architecture

Status: Phase 01 design. Interfaces and documentation establish ownership; none of the enforcement engines is implemented or validated.

PROCOGNITO is one modular Python application with independent discovery, request enforcement, and verification workflows. Components communicate through typed contracts rather than importing each other's implementation internals. PostgreSQL and MySQL adapters expose SQLAlchemy Core operations and dialect capabilities; they never decide disclosure policy.

| Component | Owns | Inputs → outputs | Does not own |
|---|---|---|---|
| PAX-X | Parallel metadata retrieval, batched deterministic sampling, reuse, bounded reads, incremental acquisition | Source metadata and acquisition budget → transient observations and coverage | Classification decisions, arbitrary employee SQL |
| SEC-X | Compact column IDs, fingerprints, coverage, relationships, evidence versions and invalidation | Sanitized observations → versioned evidence catalogue | Persistent raw samples |
| PRISM | Structural analysis, shared predicates, routing, deterministic format/checksum detectors, relational evidence, incremental classification | Catalogue evidence → labels, state and evidence references | Probabilistic prediction or authorization |
| AEGIS | Verified actor, role, task, record scope and minimum disclosure under a versioned policy | QueryContext and classification → explicit disclosure decision | Inferring identity from caller-supplied role strings |
| SENTINEL | SQL AST parsing, dependency resolution, feature allowlist, sensitive-use restrictions | SQL, parameters, decision and catalogue → authorized dependency graph or rejection | Text substitution as a SQL security boundary |
| VEIL | Redaction, partial masking, HMAC-SHA256 and protected AST transformation | Authorized plan and mask specification → protected transformation | Unkeyed hashes or source updates |
| PHANTOM | Plan validation, output schema checks, indirect-use rules and protected-view equivalence checks | Protected plan and result metadata → validation or rejection | A claim of eliminating every side channel |
| APCC | Capability fingerprints, portable privacy contracts, dialect compilation, safe optimization, reference verification and selective revalidation | Policy and dependency versions → validated dialect-specific plan | Running every production request twice |
| EvidenceGraph | Linked decisions, classification provenance, policy relationships, masking records, replay metadata and audit integrity | Allowlisted event metadata → durable linked events and signed checkpoints | Query literals, PII, credentials or unmasked results |
| LOCKDOWN | Gateway network boundary, service identity, credentials, mTLS, drift detection and revocation | Approved deployment baseline → enforceable configuration and health decisions | Guaranteeing security after privileged host compromise |

## Dependency direction

`core` holds data contracts, constants and exceptions. Adapters depend on `core`; acquisition and engines depend on interfaces. Services orchestrate components. API routes depend on services, never directly on database drivers. EvidenceGraph is a shared event sink whose availability is checked before protected execution. Infrastructure validates the boundary around every workflow.

Discovery runs separately from ordinary requests: PAX-X → SEC-X → PRISM → catalogue versions. Runtime uses an existing valid catalogue: verified context → AEGIS and SENTINEL → validated APCC/VEIL plan → PHANTOM → restricted adapter → protected output. Events link all stages. Catalogue or policy changes invalidate dependent compiled artifacts before subsequent use.

Verification operates on synthetic fixtures and reviewed contracts. It compares PostgreSQL and MySQL compilation to an independent policy evaluator and a Pandas differential oracle. Validation evidence is reusable only while all recorded dependencies remain current.

## Ownership rules

No engine may silently authorize another engine's failure. The query service aborts when a required decision, capability, evidence version, audit reservation, or validation artifact is unavailable. Raw observations exist only within bounded acquisition memory; raw result fallback requires an explicit later threat-model decision. User-facing exceptions expose stable error codes and an opaque request ID.

See [interface contracts](interface_contracts.md), [APCC](apcc_verification.md), [LOCKDOWN](../threat_model/lockdown.md), and [architectural decisions](decisions.md).
