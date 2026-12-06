# Interface contracts

Status: Phase 01 specification. The Python scaffold defines foundational types and protocols; concrete engine operations remain unimplemented. The first section records the actual scaffold. Later sections describe required future behavior and must be reconciled with code before a later phase is accepted.

## Actual Phase 01 Python surface

The records in `src/procognito/core/interfaces.py` are frozen, slotted dataclasses with type annotations. They are transport vocabulary, not runtime validators, identity verification, policy evaluation, audit sanitization or proof of authorization. Python annotations do not stop a caller constructing invalid values. No executable enforcement service consumes these records in Phase 01.

| Record | Actual fields and defaults |
|---|---|
| `ColumnRef` | `source_id: str`, `column_id: str`, `schema_version: str` |
| `EvidenceRef` | `evidence_id: str`, `rule_version: str`, `coverage_version: str` |
| `ColumnClassification` | `column: ColumnRef`, `state=UNRESOLVED`, `labels: frozenset[SensitivityLabel]=frozenset()`, `evidence: tuple[EvidenceRef, ...]=()` |
| `QueryContext` | `actor_id: str`, `role_ids: frozenset[str]`, `task_id: str`, `policy_version: str`, `request_id: str` |
| `AccessDecision` | `effect=DENY`, `reason_codes: tuple[str, ...]=("UNIMPLEMENTED",)`, `evidence_ids: tuple[str, ...]=()` |
| `ContractRef` | `contract_id: str`, `policy_version: str`, `capability_version: str`, `catalogue_version: str` |
| `ProtectedPlanRef` | `plan_id: str`, `contract: ContractRef`, `dialect: SourceDialect` |
| `VerificationResult` | `passed: bool=False`, `reason_codes: tuple[str, ...]=("NOT_VERIFIED",)` |
| `AuditEvent` | `event_id: str`, `request_id: str`, `actor_id: str`, `policy_version: str`, `effect: DecisionEffect`, `reason_codes: tuple[str, ...]`, `evidence_ids: tuple[str, ...]=()` |
| `QueryRequest` | `context: QueryContext`, `sql: str` with `repr=False`; no bound-parameter field yet |

`QueryRequest.sql` is ephemeral sensitive input. Hiding it from `repr` does not protect explicit logging, serialization or exception messages. `AuditEvent` is a minimal draft; its string fields still need allowlist and opaque-ID validation in a concrete event writer. `ContractRef` is a reference, not the complete portable privacy contract specified for APCC.

All protocol methods below are `async`. Protocols contain signatures only and cannot perform discovery, authorize a query, mask a value, verify output, execute SQL or persist an event.

| Protocol | Actual method signature, omitting `self` |
|---|---|
| `AcquisitionPort` | `discover(source_id: str) -> tuple[ColumnRef, ...]` |
| `CataloguePort` | `get_classification(column: ColumnRef) -> ColumnClassification` |
| `ClassificationPort` | `classify(column: ColumnRef) -> ColumnClassification` |
| `AuthorizationPort` | `authorize(context: QueryContext) -> AccessDecision` |
| `QueryGuardPort` | `examine(request: QueryRequest) -> tuple[ColumnRef, ...]` |
| `MaskingPort` | `protect(contract: ContractRef) -> ProtectedPlanRef` |
| `LeakageValidationPort` | `validate(plan: ProtectedPlanRef) -> VerificationResult` |
| `CompilationPort` | `compile(contract: ContractRef, dialect: SourceDialect) -> ProtectedPlanRef` |
| `DatabaseAdapter` | `capability_version() -> str`; attribute `dialect: SourceDialect`; no execution method |
| `AuditPort` | `append(event: AuditEvent) -> None` |
| `SecurityStatePort` | `validate_session(context: QueryContext) -> VerificationResult` |

Later phases must add validated scope/parameter/plan models and authenticated construction boundaries before connecting an execution path. An application cannot treat a caller-created `ALLOW_PROTECTED` or `VerificationResult(passed=True)` as trusted security evidence.

## Planned semantic vocabulary

| Contract | Required meaning |
|---|---|
| `ColumnRef` | Opaque source, schema, relation and column identity; stable only within an explicitly versioned catalogue mapping |
| `EvidenceRef` | Opaque evidence identity and version, resolving to sanitized provenance and coverage |
| `SensitivityLabel` | `PII_HIGH` or `FINANCIAL_CONFIDENTIAL`; multiple labels may apply |
| `ClassificationState` | `UNRESOLVED` or `CLASSIFIED`; `CLASSIFIED` with no labels is a policy-reviewed catalogue assertion, never an automatic consequence of an empty sample |
| `SourceDialect` | `postgresql` or `mysql`; an unrecognized dialect is rejected |
| `QueryContext` | Verified `actor_id`, `role_ids`, `task_id`, pinned `policy_version`, opaque `request_id`; derived by trusted identity and policy services |
| `DecisionEffect` | `DENY` or `ALLOW_PROTECTED`; there is no implicit allow |
| `MaskingMode` | `REDACT`, `PARTIAL` or `HMAC_SHA256`; all require explicit output semantics |

Immutable records are preferred for cross-component values. IDs identify objects, not embedded raw values. A label is not an access grant. A successful policy decision is not a capability to bypass AST validation, output validation, or audit persistence.

## Planned service boundaries

| Boundary | Preconditions | Postcondition and failure behavior |
|---|---|---|
| Metadata acquisition | Authorized source, read-only account, concurrency and time budget | Versioned schema descriptors; source failures produce incomplete coverage, never a clean catalogue |
| Sampling | Explicit column batch, stable ordering strategy, row/byte/time limits | Ephemeral observations and coverage including strategy, snapshot and limitations |
| Classification | Complete required evidence versions or explicit uncertainty | Deterministic label set, state, detector version and evidence references; insufficient evidence stays protected |
| Authorization | Verified identity, authorized task and current policy | Record scope, permitted fields and masks, expiry and reasons; missing context denies |
| SQL analysis | One supported statement, dialect known, resolved catalogue | Fully resolved dependencies including predicates and aliases; unknown syntax/dependencies deny |
| Compilation | Valid privacy contract, current fingerprints and approved capabilities | Parameterized protected plan with output schema and validation artifact ID |
| Execution | Current validation, restricted connection, audit reservation | Bounded protected rows or no released response; cancellation closes/reclaims resources |
| Audit append | Allowlisted event payload, valid chain position and event version | Durable acknowledgement with event reference; failure blocks protected output release |

## Consistency and invalidation

A request pins policy, task, schema, catalogue, detector, compiler, adapter and capability versions. The execution gate compares these dependencies again before dispatch. A changed dependency invalidates the plan; it is not repaired by accepting a stale decision. Long-running discovery records snapshot identity and coverage; concurrent schema change causes retry or unresolved evidence.

Audit events must record the versions used, not whichever version is current when the event is viewed. Historical replay evaluates sanitized decisions against retained immutable policy artifacts; it does not re-execute historical sensitive SQL or recreate deleted customer values.

## Errors and cancellation

Planned externally stable categories are invalid request, authentication required, access denied, unsupported query, stale evidence/contract, unavailable dependency and internal failure. Exact enum/code strings belong to the implemented API contract. No error includes SQL literals, DSNs, tokens, raw samples or returned rows. Detailed internal events remain allowlisted. HTTP status mapping and public payload schemas require implementation tests before release.

All asynchronous I/O requires deadline, cancellation propagation, bounded concurrency and resource cleanup. Retries are bounded, only for classified transient failures, and never expand permissions. Discovery is resumable using sanitized checkpoints; query execution is not automatically retried after an uncertain database dispatch.
