# PROCOGNITO engineering roadmap

Team **PARADOX ZERO** · ZENITH'26 · BFSI-01 · Database Privacy Gateway

This roadmap defines acceptance gates rather than delivery-date promises. **Phase 01 foundation is complete; see the recorded checks and limitations in [the execution report](docs/validation/phase01_report.md). Phases 02–10 are planned.** A directory, protocol, proposal or passing scaffold test does not establish a working privacy control. Each completed phase must have a reviewable implementation, recorded commands/results, limitations and evidence against every acceptance criterion.

## Dependency and release rules

The principal implementation path is **01 → 02 → 03 → 04 → 05 → 06 → 09 → 10**. EvidenceGraph implementation in Phase 07 depends on the Phase 01 event contracts and integrates the decisions from Phases 03–06. Complete LOCKDOWN enforcement in Phase 08 depends on Phase 02 infrastructure and the resulting runtime/verification/audit interfaces. Phase 09 depends on Phases 06, 07 and 08. Work can overlap only when its prerequisite contracts are stable.

Some security work deliberately starts early:

- Phase 01 establishes deny/unresolved defaults, opaque identifiers, minimal audit contracts and the public adapter boundary before execution exists.
- Phase 02 establishes private networking, account separation, credential isolation and verified transport before source connectivity is used.
- Phases 03–06 use isolated synthetic fixtures. Any experimental query execution must be clearly gated and must not expose a production endpoint.
- Production readiness and protected data release remain blocked until complete audit integrity in Phase 07, complete LOCKDOWN enforcement in Phase 08 and adversarial/integration acceptance in Phase 09 are satisfied.
- Phase 10 adds a dashboard and demonstration to accepted controls; a UI does not substitute for those gates.

EO1–EO4 remain mandatory: automatic sensitivity tagging, role-based dynamic masking, PostgreSQL/MySQL operation without source alteration, and complete access/masking audit trails. There is no phase that waives an expected outcome.

## Phase 01 — Repository architecture and documentation

**Dependencies:** approved project brief; complete inspection of existing repository content.

**Implementation tasks:** preserve existing useful work; establish the Python src-layout and named component boundaries; create immutable vocabulary and protocol interfaces; reserve future modules with explicit scope; document architecture, SQL restrictions, masking, threat model, validation and deployment; research official competitor documentation; define dependencies and CI/check commands.

**Deliverables:** complete target repository structure, README diagrams, AGENTS.md, architecture decisions, engineering contracts, roadmap, inert diagnostic ASGI scaffold, development configuration and reproducible foundation checks. `/healthz` means only that the process is alive; `/readyz` returns 503 because enforcement is unavailable.

**Tests:** check import/package construction, deny/unresolved boundary defaults, diagnostics/readiness, Python syntax/types/lint, local Markdown links, Mermaid where tooling permits, configuration syntax, repository structure and accidental secrets. Record missing tooling explicitly.

**Acceptance criteria:** required directories and meaningful reservations exist; documentation distinguishes implemented scaffolding from proposals; all four outcomes and all finalized component responsibilities are preserved; configured foundation checks pass or limitations are explicitly reported; changes are reviewed; no database execution route or fictional engine behavior exists.

**Security considerations:** no raw datasets, credentials, private keys or certificates committed; preserve the owner's existing MIT licence; publication requires explicit authorization (subsequently granted for this foundation); avoid treating health checks as enforcement assurance. Complete only after final checks and report.

## Phase 02 — Database connectivity, private networking, service credentials and synthetic datasets

**Dependencies:** Phase 01 adapter/security interfaces, data model and threat boundaries.

**Implementation tasks:** implement PostgreSQL and MySQL async connectivity using SQLAlchemy Core and justified drivers; introduce bounded pools, cancellation and timeouts; provision isolated private networks and separate discovery/query/setup accounts; retrieve short-lived credentials through Vault; validate TLS identity and intended mTLS boundaries. Generate seeded synthetic banking schemas with ground truth, ambiguous fields, relational keys, NULLs, rare PII and format variations.

**Deliverables:** tested adapters, capability-discovery skeleton, isolated integration environment, credential lifecycle integration and deterministic dataset generator/manifest. Fixture setup writes belong to a separate provisioning identity; operational accounts must not modify customer data.

**Tests:** real connections to both engines; timeout/cancellation and pool exhaustion; invalid/revoked credentials; failed certificate/hostname checks; network isolation and employee-to-database denial; reproducible generation; ground-truth consistency; read-only account enforcement.

**Acceptance criteria:** both databases are reachable only through intended service paths in the test topology; accounts possess reviewed minimum privileges; credentials are excluded from logs/files; each supported transport is verified; both fixtures have known schema/data versions and checksums; no production request execution is enabled.

**Security considerations:** development Compose is not production hardening. No shared administrator credentials, exposed database ports or permissive transport fallback. Full drift/revocation coverage remains a Phase 08 gate.

## Phase 03 — PAX-X, SEC-X and PRISM

**Dependencies:** Phase 02 adapters, transport/account controls and labeled fixtures; Phase 01 evidence contracts.

**Implementation tasks:** retrieve metadata concurrently under explicit I/O limits; acquire batched bounded deterministic samples; reuse stable metadata/statistics and invalidate by dependencies; construct compact catalogue references, coverage, fingerprints and relationships without persisting samples; implement shared predicates, deterministic routing and RE2-compatible detectors/checksums; label PII_HIGH and FINANCIAL_CONFIDENTIAL; implement incremental reclassification.

**Deliverables:** discovery service, versioned evidence catalogue, documented rule registry and incremental invalidation workflow.

**Tests:** per-label precision/recall/F1; rare/ambiguous/all-NULL and adversarial format cases; deterministic reruns; optimized-versus-exhaustive detector equivalence; detector invocation counts; rows scanned/I/O/latency; schema-change invalidation and cancellation cleanup; sample-retention inspection.

**Acceptance criteria:** reproducible predictions and evidence references on both engines; unresolved state remains protected; sample absence never establishes nonsensitivity; optimized routing preserves required detector coverage; bounds and coverage are observable; results report denominators, label imbalance and unmeasured cases. Accuracy/performance targets are agreed before evaluation and actual results are published without tuning on held-out cases.

**Security considerations:** raw samples are ephemeral; crash traces and telemetry must not retain values. Data-only changes must invalidate or expire evidence appropriately, even when schema fingerprints are unchanged.

## Phase 04 — AEGIS and SENTINEL

**Dependencies:** Phase 03 versioned classifications; Phase 02 verified identities/security state; stable task and policy vocabulary.

**Implementation tasks:** bind authenticated employees to roles and validated task grants; express minimum disclosure and record scope; evaluate immutable policy versions; implement SQLGlot parsing for the documented subset, name resolution, column dependencies and restrictions on projection/filter/join/order/aggregation; reject unknown constructs and ambiguous bindings.

**Deliverables:** role/task/record policy evaluator, query guard, versioned decision model and negative SQL corpus. Prototypes remain isolated from production release.

**Tests:** forged/expired task grants; role escalation; wrong record scope; unresolved columns; unauthorized usage outside SELECT projection; comments, multiple statements, dialect edge cases, aliasing and unsupported expressions; identity/policy revocation races.

**Acceptance criteria:** every accepted query resolves all dependencies under a specific source schema/policy version; unsupported or unauthorized requests fail closed; record scope derives from trusted context; user-provided role/task claims cannot confer access; all denials produce safe reason codes and draft audit events.

**Security considerations:** parsing is not authorization. Never execute user SQL directly, concatenate policy predicates from user text, trust headers as identity, or treat a mask in the projection as sufficient protection for other clauses.

## Phase 05 — VEIL and PHANTOM

**Dependencies:** Phase 04 authorized dependencies and record scope; Phase 03 catalogue; Phase 02 database semantics.

**Implementation tasks:** implement full redaction, explicit partial masking and domain-separated HMAC-SHA256; define NULL/type/Unicode/decimal behavior; transform protected plans; push masking into databases only when semantics and key handling are safe; validate plans and outputs; check supported indirect leakage cases and protected-view equivalence.

**Deliverables:** masking implementations, protected-plan representation, security-constrained rewrite path and leakage/output validation suite.

**Tests:** masking correctness; key separation/rotation; short/empty/Unicode/NULL values; raw-value canaries; protected predicates and joins; unauthorized ordering/aggregation; malformed output; rejected plans and safe error handling; source-data checksums before/after isolated executions.

**Acceptance criteria:** required mask modes behave according to a single written specification on each supported dialect path; PHANTOM failures block result release; unknown capabilities cause rejection; tests detect seeded disclosure regressions; no raw-value fallback is permitted.

**Security considerations:** HMAC is pseudonymization with equality/frequency leakage, not anonymization. Partial masking reveals defined fragments. PHANTOM covers stated channels and cannot establish elimination of every inference or side channel.

## Phase 06 — APCC and cross-database differential verification

**Dependencies:** Phase 05 mask/plan semantics; Phase 04 policies; versioned Phase 02 capabilities and Phase 03 catalogue dependencies.

**Implementation tasks:** fingerprint relevant database version/settings/functions/collations; define database-independent privacy contracts; compile PostgreSQL/MySQL plans; build an independent reference-policy evaluator and Pandas differential harness; canonicalize outputs explicitly; implement selective revalidation and contract invalidation; verify source integrity.

**Deliverables:** dialect compilers, capability registry, reference evaluator, fixture matrix, dependency graph and revalidation records.

**Tests:** PostgreSQL/MySQL/reference output equivalence; NULLs, numeric precision, Unicode/collations, ordering and duplicates; property-generated contracts/queries; deliberately mutated compilers; capability/policy/schema/key changes; SHA-256 integrity checks against fixed synthetic snapshots.

**Acceptance criteria:** the reference does not reuse compiler decisions or masking rewrites; accepted contract/capability combinations pass the defined matrix; mismatches block affected contracts; selective revalidation matches exhaustive revalidation on test changes; results disclose unsupported combinations. Evidence links bind policy, catalogue, capability and implementation versions.

**Security considerations:** differential agreement alone is not a security proof. Verification uses offline/predeployment and change-triggered fixtures, without duplicating every production query. Concurrent legitimate source writes require snapshot-aware integrity methodology.

## Phase 07 — EvidenceGraph and audit integrity

**Dependencies:** Phase 01 minimal audit interfaces and event vocabulary; decision/provenance dependencies from Phases 03–06; Phase 02 secure persistence and key custody.

**Implementation tasks:** connect classification, authorization, query dependencies, masking and verification through opaque evidence identifiers; define versioned canonical events; record attempted/denied/allowed/failed activities; implement hash-chain ordering, atomic append, Ed25519-signed checkpoints and external anchoring; retain policy artifacts for historical replay; apply retention/access controls.

**Deliverables:** durable EvidenceGraph store, event schemas, audit writer/verifier, replay tooling, checkpoint procedure and investigation examples using synthetic data.

**Tests:** completeness across all request outcomes; concurrent appends; crash recovery; unavailable audit storage; insertion/deletion/reordering/modification and suffix-truncation scenarios; signature/key rotation; deterministic historical replay; forbidden literal/value/credential detection.

**Acceptance criteria:** protected results cannot be released without the required durable audit acknowledgement; chain/checkpoint validation detects stated tampering cases; externally retained checkpoints expose covered truncation; past decisions can be explained against preserved versions; no audit field contains raw PII, sensitive SQL literals, credentials or unmasked responses.

**Security considerations:** hash chains alone cannot prevent an administrator rewriting the entire log or truncating an unanchored suffix. Separate signer/storage privileges and independent checkpoint retention are required. This phase alone does not enable production release.

## Phase 08 — Complete LOCKDOWN enforcement and configuration drift handling

**Dependencies:** Phase 02 private topology/account/credential prerequisites; Phase 07 audit acknowledgement; stable policy/compiler/runtime interfaces from Phases 04–06.

**Implementation tasks:** enforce mandatory gateway paths; complete mTLS identity validation and short-lived credential handling; isolate Vault/HMAC/signing keys; revalidate security configuration and database grants; detect drift; revoke sessions/credentials; invalidate dependent contracts; implement closed-state recovery and separately authorized break-glass operations.

**Deliverables:** enforceable deployment configuration, drift baselines and checks, revocation procedure, recovery/runbooks and boundary evidence.

**Tests:** direct database bypass from each actor/network; revoked identity/session/credential; expired certificates; unexpected grants/ports/policies/functions/collations; unavailable Vault/audit; stale capability caches; recovery after restoring trusted configuration.

**Acceptance criteria:** ordinary employee and application paths cannot bypass the gateway in the test topology; drift blocks affected execution until validated recovery; revocation meets a documented measured bound; configuration checks bind the active contract; privileged exceptions are auditable and isolated. Phase 09 must still validate the integrated deployment.

**Security considerations:** database-host, privileged administrator and gateway-runtime compromise remain residual risks. Document trust assumptions rather than promising absolute bypass prevention.

## Phase 09 — Integration, adversarial security testing and performance benchmarking

**Dependencies:** accepted Phases 06, 07 and 08; all component gates satisfied and test environments reproducible.

**Implementation tasks:** integrate the complete runtime and discovery paths; run independent adversarial reviews; exercise failure/recovery; benchmark discovery/classification/query/verification separately; test drift and audit integrity end to end; freeze demonstration/release scope.

**Deliverables:** versioned evaluation dataset, environment manifest, raw non-sensitive measurements, correctness/security report, benchmark report and prioritized residual-risk register.

**Tests:** complete EO1–EO4 matrix; unauthorized disclosure and SQL leakage corpus; cross-engine equivalence; source integrity; audit completeness/tampering; direct bypass; fault injection; concurrency; bounded memory/I/O and latency distributions under documented loads.

**Acceptance criteria:** every mandatory outcome has evidence for both supported databases; seeded failures are detected; unresolved security defects that violate invariants block release; targets and actual measurements remain separate; comparisons use equivalent configurations and uncertainty; reviewed residual risks and supported SQL/capability scope are published.

**Security considerations:** no testing on real customer data. Do not trade required enforcement for latency. Successful tests establish only the tested scope and cannot be presented as security certification.

## Phase 10 — Dashboard, demonstration and deployment

**Dependencies:** Phase 09 acceptance; approved dashboard requirements/framework decision; reviewed deployment/runbooks and operational ownership.

**Implementation tasks:** choose the frontend explicitly with the owner; build minimum necessary dashboard views for discovery, policies, evidence and health; prepare synthetic banking demonstration; package deployment; document operational checks, restore/revocation and incident response; prepare authentic screenshots and branding when available.

**Deliverables:** dashboard, accessible demonstration flow, deployment artifacts, operator guide and clearly scoped release notes.

**Tests:** end-to-end role/task flows; dashboard authorization; sensitive-data/logging review; keyboard/accessibility checks; installation/rollback/restore; live readiness versus process liveness; demo reproducibility; production-boundary smoke tests.

**Acceptance criteria:** the UI exposes only authorized protected content; demo accurately reflects implemented behavior; readiness requires all enforcement/audit/infrastructure prerequisites; deployment is reproducible and operator-reviewed; unresolved limitations accompany the release. Publishing, remote settings and licence selection require separate owner authorization.

**Security considerations:** no fake application screenshots, fabricated results or public secrets. Deployment does not widen the accepted SQL subset or relax private network restrictions. Public demonstration uses only synthetic records.
