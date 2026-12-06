# PROCOGNITO

**Currently under active development — Engineering privacy into every database query.**

*Privacy is not just about hiding data. It is about controlling what is revealed, to whom, and why.*

![Status: active development](https://img.shields.io/badge/status-active_development-orange)
![Phase: repository foundation](https://img.shields.io/badge/phase-01_foundation-blue)

**The architecture is established; implementation and validation of privacy enforcement are in progress.**
Phase 01 contains engineering documentation, component contracts and a local diagnostic API.
It does not yet protect a database. There are no measured accuracy, performance or security results.

**PARADOX ZERO · ZENITH'26 · BFSI-01 · Database Privacy Gateway**

## What is PROCOGNITO?

PROCOGNITO is a proposed privacy gateway between banking applications and their databases.
It is designed to help employees access the information needed for their work while
protecting customers' unrelated personal and financial details. It will discover sensitive
fields, check the employee's purpose and permissions, protect each supported request,
and record the reasons for access decisions. Original database records remain unchanged.

## The real-world problem

A customer reports a failed **₹50,000 transfer**. A customer support executive needs the
transaction amount, status and complaint context to investigate. They do not necessarily
need the customer's PAN, Aadhaar number or account balance. Broad database access can
expose all of these even when the employee is simply trying to help.

Three root causes guide the design:

- **P1:** Database differences and incomplete automation leave sensitive information undiscovered.
- **P2:** Employees can access more confidential information than their tasks require.
- **P3:** Database-specific masking and incomplete audit trails can leave exposure undetected.

## How protection is intended to work

1. **Discover sensitive information automatically** using schema metadata and bounded sample rows.
2. **Determine authorization** from verified identity, role, approved task and permitted records.
3. **Examine the database request** and reject unsupported or unauthorized use of sensitive fields.
4. **Mask information that is not needed** using redaction, partial masking or keyed hashing.
5. **Retrieve and return protected results** after plan and output checks.
6. **Record what happened and why**, linking decisions to versioned evidence and policy.

This is query-time protection: the source records are not overwritten. A sample that
contains no sensitive value does not prove the column is safe. Unresolved columns remain
protected. A task name typed by a caller is not sufficient authorization.

## Before and after: a support complaint

**Illustrative synthetic example — proposed policy, not actual system output.**
The identifiers below are fabricated, not validated identifiers or customer records.
The example assumes a verified complaint, authorized customer record and support role.
An organization must approve which digits and contact fields its staff actually need.

| Information | Ordinary broad access might reveal | Proposed task-specific disclosure |
| --- | --- | --- |
| PAN | SYNTHPAN01 | [REDACTED] |
| Aadhaar | 0000 0000 0000 | [REDACTED] |
| Account number | SYNTH-ACCOUNT-0042 | **************0042 |
| Transaction amount | ₹50,000 | ₹50,000 |
| Transaction status | Failed | Failed |
| Mobile number | +91 00000 00042 | ********0042 |

Account balance is outside this complaint's proposed disclosure. Masking does not grant
permission to filter, sort or join on the original value; those uses need separate approval.

## Official expected outcomes

| Requirement | Proposed solution | Responsible components | Planned verification | Current status |
| --- | --- | --- | --- | --- |
| **EO1:** Accurate automatic tagging from metadata and samples; PII_HIGH and FINANCIAL_CONFIDENTIAL | Deterministic rules, checksums, structural/relational evidence and explicit uncertainty | PAX-X, SEC-X, PRISM | Held-out synthetic truth; precision, recall, F1, rare-PII and unresolved coverage | Contracts documented; implementation pending Phase 03 |
| **EO2:** Role-based dynamic redaction, partial masking and hashing | Role/task/record decisions, typed masks and HMAC-SHA256 | AEGIS, SENTINEL, VEIL, PHANTOM | Role/task matrix, exact masking oracle, adversarial sensitive-use tests | Design documented; implementation pending Phases 04–05 |
| **EO3:** PostgreSQL and MySQL operation without stored-data changes | Versioned privacy contracts and dialect-specific verified plans | Adapters, APCC, VEIL | Independent reference and Pandas differential tests; snapshot SHA-256 before/after | Design documented; implementation pending Phases 02/06 |
| **EO4:** Complete access and masking audit trail | Evidence-linked events, hash chains and Ed25519 checkpoints | EvidenceGraph with every service | Required-event reconciliation, replay, tamper/deletion and failure tests | Event contracts documented; implementation pending Phase 07 |

## Architecture: separate workflows, shared evidence

All diagrams describe the **target design**, not integrated functionality. Ten finalized
components form one modular Python service. Discovery and verification run separately from
ordinary requests; there are no additional security engines or unnecessary microservices.

~~~mermaid
flowchart LR
  subgraph Offline["Offline discovery"]
    PAX["PAX-X: bounded acquisition"] --> SEC["SEC-X: evidence catalogue"]
    SEC <--> PRISM["PRISM: deterministic classification"]
  end
  subgraph Gateway["Runtime gateway"]
    AEGIS["AEGIS: authorization"] --> SENTINEL["SENTINEL: SQL dependencies"]
    SENTINEL --> APCC["APCC: contract and plan"]
    APCC --> VEIL["VEIL: masking expressions"]
    VEIL --> PHANTOM["PHANTOM: plan and output checks"]
  end
  Client["Banking application"] --> AEGIS
  DB[("PostgreSQL or MySQL")] --> PAX
  SEC --> SENTINEL
  SEC --> APCC
  PHANTOM <--> DB
  PHANTOM --> Client
  Gateway --> EG["EvidenceGraph: decision and audit evidence"]
  Offline --> EG
  LOCK["LOCKDOWN: trust, network and credentials"] -.-> Gateway
  LOCK -.-> DB
  VERIFY["Independent verification jobs"] <--> APCC
~~~

### Offline sensitivity discovery

~~~mermaid
flowchart LR
  DB[("Source: read-only access")] --> M["PAX-X metadata and statistics"]
  M --> S["Adaptive deterministic bounded sampling"]
  S --> E["Transient shared predicates and validators"]
  M --> C["SEC-X structure, versions and coverage"]
  E --> P["PRISM routed detectors and relational evidence"]
  C <--> P
  P --> T["PII_HIGH / FINANCIAL_CONFIDENTIAL"]
  P --> U["UNRESOLVED: continue protection"]
  T --> C
  U --> C
  E --> D["Discard raw samples; never persist"]
  Change["Schema, data or rule change"] --> I["Dependency-aware invalidation"]
  I --> M
~~~

### Runtime authorization and query enforcement

~~~mermaid
flowchart TD
  R["Request and verified identity"] --> L["LOCKDOWN session and security-state checks"]
  L --> A["AEGIS role, task and record scope"]
  A --> S["SENTINEL dialect AST, lineage and allowed uses"]
  C["SEC-X classification and policy versions"] --> S
  S --> P["APCC validated contract and capability-bound plan"]
  P --> V["VEIL protected SQL"]
  V --> F["PHANTOM plan validation"]
  F --> DB[("Source DB: constrained read-only account")]
  DB --> O["PHANTOM protected output validation"]
  O --> E["Durable EvidenceGraph release authorization event"]
  E --> Out["Protected response"]
  L -. "failure" .-> Deny["Deny; sanitized audit event"]
  A -. "failure" .-> Deny
  S -. "unsupported or unknown" .-> Deny
  P -. "stale or unverified" .-> Deny
  F -. "failure" .-> Deny
  O -. "failure" .-> Deny
  E -. "audit unavailable" .-> Deny
~~~

The initial planned SQL subset is intentionally small. Joins, ordering, aggregation,
subqueries and arbitrary functions remain rejected until explicitly supported and verified.
See the [SQL subset](docs/architecture/sql_subset.md).

### APCC verification and selective revalidation

~~~mermaid
flowchart LR
  Inputs["Policy, catalogue, SQL subset and capability versions"] --> Contract["Privacy contract"]
  Contract --> PG["PostgreSQL protected compilation"]
  Contract --> MY["MySQL protected compilation"]
  Contract --> Ref["Independent policy evaluator"]
  Data["Synthetic truth and fixed snapshots"] --> PG
  Data --> MY
  Data --> Ref
  PG --> Compare["Typed result and leakage-property comparison"]
  MY --> Compare
  Ref --> Compare
  Pandas["Independent Pandas verification"] --> Compare
  Compare --> Attest["Version-bound verification evidence"]
  Integrity["Before/after source SHA-256"] --> Attest
  Attest --> Cache["Eligible compiled contract cache"]
  Delta["Dependency change"] --> Invalidate["Invalidate affected contracts"]
  Invalidate --> Contract
~~~

Cross-database verification is a development and change-validation workflow. It does not
require running every production query twice. Unknown or invalidated dependencies must
block release until their required verification succeeds.

### EvidenceGraph decision relationships

~~~mermaid
flowchart LR
  Actor["Opaque employee reference"] --> Decision["Access decision"]
  Task["Verified task and record scope"] --> Decision
  Policy["Immutable policy version"] --> Decision
  Class["Classification evidence and coverage"] --> Decision
  SQL["Literal-free SQL dependency reference"] --> Decision
  Decision --> Mask["Masking actions and contract reference"]
  Mask --> Event["Allowlisted audit event"]
  Event --> Chain["Hash-chained ordered records"]
  Chain --> Checkpoint["Ed25519-signed checkpoint"]
  Checkpoint --> Anchor["Independent external anchor"]
  Policy --> Replay["Historical decision replay"]
  Class --> Replay
  Event --> Replay
~~~

The graph stores no raw PII, sensitive query literals, credentials or unmasked responses.
Hash chaining is tamper-evident under stated assumptions; external anchors are needed to
detect truncation, and key compromise remains a residual risk.

### LOCKDOWN security boundaries

~~~mermaid
flowchart LR
  subgraph Users["Application zone"]
    App["Employee application"]
  end
  subgraph Trusted["Controlled gateway zone"]
    G["PROCOGNITO workload"]
    Vault["Vault: leased credentials and key references"]
    Audit["Restricted audit store"]
    Drift["Configuration and revocation checks"]
  end
  subgraph Private["Private source network"]
    DB[("PostgreSQL / MySQL")]
  end
  App -->|"Authenticated employee session and workload mTLS"| G
  G -->|"Validated TLS and restricted DB account"| DB
  Vault -->|"Short-lived credential lease"| G
  G --> Audit
  Drift -.-> G
  Drift -.-> DB
  App -. "Direct route and source credentials denied" .-> Block["Network / account boundary"]
  Admin["Separately governed privileged administration"] --> DB
~~~

This diagram is a deployment requirement, not the current Compose topology. Privileged
administrator compromise and database-host compromise remain outside complete prevention.

## Proposed engineering contributions and measurements

Each item is a hypothesis requiring implementation and evidence.

| Contribution | Problem | Proposed mechanism | Expected benefit | Measurement |
| --- | --- | --- | --- | --- |
| Optimized parallel acquisition | Repeated serial scans waste I/O | Bounded async batches, metadata/statistics reuse, adaptive deterministic samples and incremental reads | Lower discovery cost under a fixed load budget | Metadata latency, DB I/O, rows scanned versus serial/full-rescan baselines |
| Deterministic classification | Names alone miss sensitive fields | Versioned format/checksum, structural and relational evidence; protect unresolved columns | Reproducible tagging with explicit uncertainty | Precision/recall/F1 by class and format; rare-PII misses and unresolved rate |
| Shared predicates and routing | Detectors repeat expensive checks | Compute shared predicates once and conservatively route candidates | Fewer detector calls without losing baseline detections | Call reduction and optimized-versus-exhaustive label agreement |
| Role, task and record enforcement | Broad grants exceed job needs | Verified task purpose, deny precedence and mandatory record scope | Minimum necessary disclosure | Full role/task/record truth matrix and negative cases |
| Query-aware leakage checks | Masked projections can leak through filters | AST lineage, sensitive-use restrictions, plan/output checks | Reject modeled indirect disclosures | Adversarial predicate, sort, join and aggregate tests; no universal leakage claim |
| APCC | Database semantics differ | Capability-bound privacy contracts and independent reference verification | Tested equivalent protected behavior | PostgreSQL/MySQL/reference agreement across NULL, text and type cases |
| Selective revalidation | Full rechecks are expensive | Dependency graph invalidation by policy/schema/rule/capability changes | Revalidate only affected artifacts safely | Invalidated-set correctness, missed invalidations and validation work versus full recheck |
| Evidence-linked auditing | Logs omit reasons and policy context | Decision provenance, replay, hash chains and signed checkpoints | Investigable and tamper-evident decisions | Event completeness, replay agreement and tamper/truncation detection |
| Mandatory gateway enforcement | Direct DB paths bypass policy | Private networks, restricted accounts, leased credentials, mTLS and drift checks | Enforce the intended trust boundary | Direct-path denial, lease expiry, drift recovery and revocation delay |

## Technology and implementation status

Python 3.11–3.13 is the declared foundation range; this session validates Python 3.11 only.
The local FastAPI diagnostic scaffold and standard-library contracts are integrated.
Ruff, mypy and pytest are development checks. Docker assets and GitHub Actions are prepared;
their presence is not evidence of a container build or hosted CI run.

Proposed for later phases: asyncio acquisition, SQLAlchemy Core with asyncpg/asyncmy,
SQLGlot, RE2-compatible rules, PostgreSQL, MySQL, Pandas, Hypothesis, Vault, mutual TLS,
HMAC-SHA256 and Ed25519. Only justified dependencies will be added at their implementation
gate. [Dependency review](docs/architecture/dependencies.md) records compatibility limits.
The frontend framework remains undecided.

## Try the foundation locally

Create and activate a virtual environment, then run from this directory:

~~~console
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
python -m ruff format --check .
python -m mypy
python scripts/check_foundation.py
python -m uvicorn procognito.main:app --host 127.0.0.1 --port 8000 --no-access-log
~~~

On Windows, activate with .venv\Scripts\Activate.ps1; on POSIX, use source .venv/bin/activate.
Create the environment first with python -m venv .venv. Make targets provide the same checks
where Make is installed. An optional future-rule syntax check is documented in the dependency review.

- GET /healthz: process liveness only.
- GET /readyz: HTTP 503, ENFORCEMENT_UNAVAILABLE.
- No discovery, query, policy-management or enforcement endpoint exists.

Docker users can run docker compose config --quiet, then docker compose up --build.
Only the diagnostic service is declared, with loopback publication. Database services,
Vault and mTLS provisioning are Phase 02 work. Do not connect customer data to this scaffold.

## Repository guide

| Area | Purpose |
| --- | --- |
| [src/procognito](src/procognito) | Diagnostic app, shared contracts and reserved component modules |
| [policies](policies) | Versioned role, task, classification and masking policy design |
| [datasets](datasets/README.md) | Planned synthetic-only schemas, generators and independent truth |
| [tests](tests/README.md) | Executable foundation checks and planned product test suites |
| [benchmarks](benchmarks/README.md) | Measurement methodology; no product results yet |
| [infra](infra/README.md) | Diagnostic image and future Vault/network/certificate requirements |
| [frontend](frontend) | Reserved without selecting a framework |
| [assets](assets/README.md) | Owner-supplied branding, diagrams and real screenshots later |
| [docs](docs/README.md) | Architecture, algorithms, threats, validation and deployment |

The [full repository tree](docs/architecture/repository_tree.txt) enumerates every tracked candidate.

## Competitive position

Oracle Data Safe, Oracle Data Redaction, SQL Server DDM, Snowflake DDM, DataSunrise,
IBM Guardium and Immuta offer overlapping capabilities. The [official-source review](docs/competitive_analysis/README.md)
distinguishes product features from wider platforms, records review dates and marks unknowns.
PROCOGNITO proposes to integrate efficient deterministic discovery, task-bound query protection,
cross-database privacy verification and explainable auditing. No superior speed, security,
accuracy or research novelty is established.

## Validation, limitations and next steps

The [validation methodology](docs/validation/methodology.md) defines classification quality,
mask correctness, disclosure tests, differential verification, source-data checksums, audit
completeness/tamper detection, drift recovery and bypass tests. The
[benchmark plan](docs/validation/benchmarks.md) separates proposed targets from results.
Actual foundation checks are recorded in the [Phase 01 report](docs/validation/phase01_report.md).

All ten engines, database adapters, identity integration, policy execution, masks, cryptographic
audit storage, synthetic generators and product benchmarks remain unimplemented. Sampling,
HMAC pseudonyms and restricted SQL do not by themselves establish universal privacy. See
[residual risks](docs/threat_model/residual_risks.md).

[ROADMAP](ROADMAP.md) defines ten acceptance-gated phases. **Phase 02 is next:** read-only
connectivity, private networking, service credential design and synthetic datasets.
Future phases are not complete merely because files or interfaces exist.

## Contributing and security

Read [CONTRIBUTING](CONTRIBUTING.md), [AGENTS](AGENTS.md), [ARCHITECTURE](ARCHITECTURE.md)
and [SECURITY](SECURITY.md) before changing security-sensitive behavior. Use synthetic
reproductions and sanitized reports. Do not post real PII, credentials or exploitable
customer deployment details in public issues.

**Licence:** [MIT](LICENSE), preserved unchanged from the owner's existing repository.
No new licence was selected during Phase 01.
