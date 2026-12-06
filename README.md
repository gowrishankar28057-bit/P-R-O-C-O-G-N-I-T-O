# PROCOGNITO

**Currently under active development — Engineering privacy into every database query.**

*Privacy is not just about hiding data. It is about controlling what is revealed, to whom, and why.*

**PARADOX ZERO · ZENITH'26 · BFSI-01 · Database Privacy Gateway**

PROCOGNITO is a database privacy gateway for banking applications. Its design combines
sensitivity discovery with role-, task- and record-based access decisions, query analysis,
dynamic masking and an explainable audit trail. Stored customer records remain unchanged.

## The problem

A customer reports a failed **₹50,000 transfer**. Support needs the transaction amount,
status and complaint context; broad database access may also reveal the customer's PAN,
Aadhaar number and balance.

The project addresses three causes: **P1**, sensitive fields missed by inconsistent discovery;
**P2**, access broader than the employee's task; and **P3**, exposure missed by fragmented
masking controls and audit logs.

The intended workflow is to discover sensitive fields, verify the employee's task and record
permissions, examine the SQL request, apply permitted masks, validate the result and record
the decision. Unknown classifications and unsupported queries remain protected or rejected.

### Example disclosure policy

**Illustrative synthetic data; this is a policy example, not system output.**

| Field | Broad access | Support complaint policy |
| --- | --- | --- |
| PAN | SYNTHPAN01 | [REDACTED] |
| Aadhaar | 0000 0000 0000 | [REDACTED] |
| Account | SYNTH-ACCOUNT-0042 | **************0042 |
| Amount | ₹50,000 | ₹50,000 |
| Status | Failed | Failed |
| Mobile | +91 00000 00042 | ********0042 |

The employee must also be authorized for the complaint and customer record. Masking a
projection does not authorize filtering or sorting on its original value.

## Required outcomes

| Outcome | Design | Verification |
| --- | --- | --- |
| EO1: automatic PII_HIGH and FINANCIAL_CONFIDENTIAL tagging from metadata and samples | PAX-X acquisition, SEC-X evidence and deterministic PRISM rules | Held-out synthetic truth; precision, recall, F1 and rare-PII coverage |
| EO2: role-based redaction, partial masking and hashing | AEGIS task/record scope, SENTINEL SQL checks, VEIL masks and PHANTOM validation | Role/task matrix, mask oracles and adversarial query cases |
| EO3: PostgreSQL/MySQL operation without changing source records | Adapters and APCC privacy contracts | Independent reference/Pandas comparison and snapshot SHA-256 checks |
| EO4: complete access and masking audit | EvidenceGraph provenance, hash chains and signed checkpoints | Lifecycle reconciliation, replay and tampering tests |

## Architecture

Discovery, runtime enforcement and verification are separate workflows sharing versioned
evidence. The components form a modular Python service.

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

[Architecture and contracts](ARCHITECTURE.md) · [Detailed workflows](docs/architecture/workflows.md)

The design uses bounded acquisition, shared deterministic predicates, verified task/record
scope, restricted SQL, typed masks, capability-bound compilation, selective revalidation,
evidence-linked audits and private database access. Proposed benefits will be measured through
detector calls, database I/O, classification quality, output equivalence, query latency,
audit completeness and bypass tests. No comparative performance advantage has been established.

## Implementation status

The repository currently provides a diagnostic FastAPI application, shared types/interfaces,
packaging and CI checks. Database adapters and privacy engines are not implemented yet.
The next milestone is database connectivity and synthetic datasets.

- GET /healthz returns process liveness.
- GET /readyz returns HTTP 503 while enforcement is unavailable.
- There is no query execution or policy-management endpoint.

Python 3.11–3.13 is supported by the foundation CI. Later components will use SQLAlchemy Core,
asyncpg/asyncmy, SQLGlot, RE2-compatible rules, Pandas, Hypothesis and Vault where required.
The frontend framework is undecided.

## Development

Create and activate a virtual environment, then run from the repository root:

~~~console
python -m venv .venv
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
python -m ruff format --check .
python -m mypy
python scripts/check_foundation.py
python -m uvicorn procognito.main:app --host 127.0.0.1 --port 8000 --no-access-log
~~~

Activate with .venv/Scripts/Activate.ps1 on Windows or source .venv/bin/activate on POSIX.
Make targets provide the same checks. Compose currently starts the diagnostic service only.

## Technical evaluation

- [Component and interface contracts](ARCHITECTURE.md)
- [SQL restrictions](docs/architecture/sql_subset.md) and [masking semantics](docs/architecture/masking_semantics.md)
- [Threat model](docs/threat_model/model.md) and [residual risks](docs/threat_model/residual_risks.md)
- [Validation methodology](docs/validation/methodology.md) and [benchmark protocol](docs/validation/benchmarks.md)
- [Official-source competitive review](docs/competitive_analysis/README.md)
- [Development roadmap](ROADMAP.md) and [deployment requirements](docs/deployment/requirements.md)
- [GitHub Actions](https://github.com/gowrishankar28057-bit/P-R-O-C-O-G-N-I-T-O/actions)

The competitive review covers Oracle Data Safe, Oracle Data Redaction, SQL Server DDM,
Snowflake DDM, DataSunrise, IBM Guardium and Immuta. The proposed differentiation is their
integration with deterministic discovery, task-bound query protection, cross-database
verification and explainable auditing. Existing products have overlapping capabilities.

Sampling does not prove absence of sensitive data. HMAC is pseudonymization, and the design
does not eliminate every inference channel or privileged administrator/host compromise.
Use synthetic data during development.

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT licence](LICENSE)
