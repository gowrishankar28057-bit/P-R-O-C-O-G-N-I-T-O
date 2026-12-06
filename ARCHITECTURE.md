# Architecture

PROCOGNITO is a proposed modular database privacy gateway, owned by PARADOX ZERO for
ZENITH'26 BFSI-01. Phase 01 establishes boundaries and contracts. The only operational
surface is a diagnostic FastAPI application with unavailable readiness.

## System organization

The gateway is one deployable service with offline discovery/verification jobs. Component
names are fixed: PAX-X, SEC-X, PRISM, AEGIS, SENTINEL, VEIL, PHANTOM, APCC, EvidenceGraph
and LOCKDOWN. PostgreSQL and MySQL are the initial source targets. The frontend framework
and production infrastructure remain undecided. The owner's existing MIT licence is preserved.

Three workflows share versioned evidence rather than forming one sequential pipeline:

1. **Discovery:** PAX-X reads bounded metadata/samples; SEC-X records non-raw evidence;
   PRISM generates sensitivity labels and explicit unresolved states.
2. **Runtime:** verified identity/task/record scope feeds AEGIS; SENTINEL analyzes supported
   SQL; APCC binds capability/policy/catalogue versions; VEIL prepares masks; PHANTOM
   checks plan/output; durable EvidenceGraph events gate release.
3. **Verification:** independent reference/Pandas and cross-dialect tests validate contract
   families and invalidate/revalidate affected dependents after changes.

LOCKDOWN constrains all three through network isolation, verified workload identity,
restricted accounts, short-lived credentials and security-state validation. Audit schema
and trust assumptions must be designed early even though their full implementations have
later roadmap phases. No runtime release is authorized before those gates pass.

## Dependency rules

Shared enums, dataclasses and Protocol ports live in core. Components depend on these ports,
not concrete sibling engines. Services own orchestration; adapters own database details.
API handlers cannot connect directly to a database or choose authorization outcomes.
No generic public execute(raw_sql) adapter method exists in Phase 01.

Reference evaluators must not reuse compiler SQL, detector-derived ground truth or the same
policy traversal logic when testing those algorithms. Compiler optimizations cannot relax
security contracts. Unknown state, stale evidence and unsupported SQL are denial conditions.

## Detailed design index

| Contract | Document |
| --- | --- |
| Component boundaries and phase ownership | [Components](docs/architecture/components.md) |
| Shared ports and immutable types | [Interfaces](docs/architecture/interface_contracts.md) |
| Identity, role, purpose and records | [Authorization](docs/architecture/authorization.md) |
| Allowed SQL and dependency analysis | [SQL subset](docs/architecture/sql_subset.md) |
| Redaction, partial masks, keyed hashing | [Masking](docs/architecture/masking_semantics.md) |
| Semantic capability versions | [Capabilities](docs/architecture/capability_fingerprints.md) |
| Contract compilation and selective verification | [APCC](docs/architecture/apcc_verification.md) |
| Provenance and historical replay | [EvidenceGraph](docs/architecture/evidencegraph.md) |
| Chains, checkpoints and external anchors | [Audit integrity](docs/architecture/audit_integrity.md) |
| Acquisition and deterministic tagging | [Acquisition](docs/algorithms/acquisition.md), [Classification](docs/algorithms/classification.md) |
| Trust boundaries and residual risk | [Threat model](docs/threat_model/model.md), [LOCKDOWN](docs/threat_model/lockdown.md) |
| Rejected alternatives and scope | [Architecture decisions](docs/architecture/decisions.md) |
| Dependency compatibility | [Dependencies](docs/architecture/dependencies.md) |

The README and [workflow reference](docs/architecture/workflows.md) contain the target-design diagrams. No diagram implies implemented
integration or that all leakage channels can be prevented.
