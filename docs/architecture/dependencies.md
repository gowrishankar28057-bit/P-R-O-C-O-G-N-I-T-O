# Dependency compatibility and integration status

Reviewed 2026-12-06. Dependency declarations are in pyproject.toml. A successful resolver
and foundation test run establish the tested environment only; they are not a vulnerability
audit, licence approval for the project, or proof that all allowed version combinations work.
No proposed database or security integration is claimed complete.

## Integrated foundation

| Dependency | Purpose and constraint | Actual verification scope |
| --- | --- | --- |
| Python | Standard-library immutable records, enums and async Protocol ports; >=3.11,<3.14 | Windows x64 Python 3.11.4; 3.12/3.13 are CI targets, not locally verified |
| FastAPI | Diagnostic-only ASGI app; >=0.135,<1 | Resolved 0.165.2 with Starlette 1.10.0 and Pydantic 2.14.4; no business endpoints |
| Uvicorn | Minimal local ASGI server; >=0.34,<1 | Resolved 0.55.0; no standard extra or reload daemon required |
| pytest / httpx | Development behavioral checks with direct ASGI transport | 9.2.0 / 0.29.0; no real source connections |
| Ruff / mypy | Lint/format and strict source types | 0.17.6 / 1.20.2 |
| build / Hatchling | Distribution build frontend/backend | build 1.6.1; Hatchling 1.33.0 used for local distribution verification |
| PyYAML | Development syntax checks for Compose and GitHub YAML | 6.0.4; YAML parsing alone is not Compose semantic validation |
| google-re2 (optional rules extra) | Compile disabled design candidates with genuine RE2 | 1.1.20251105 binary wheel installed on Windows x64 CPython 3.11 |

FastAPI declares its Python/Pydantic requirements in its
[maintainer manifest](https://github.com/fastapi/fastapi/blob/master/pyproject.toml) and
[PyPI metadata](https://pypi.org/project/fastapi/). Minimal Uvicorn avoids its optional
native/websocket/reload dependencies. [Uvicorn packaging](https://pypi.org/project/uvicorn/)
documents those extras. Resolved versions are preserved in
[environment evidence](../validation/environment-win-py311.txt).

The first test run used Starlette TestClient and emitted a deprecation warning for the
httpx integration. The final tests use httpx.AsyncClient with ASGITransport directly;
no warning suppression or additional test-client dependency was introduced.

Declared lower bounds are not a separately tested minimum-version environment. Ranges
permit reviewed updates; a portable locked application environment and image digests are
Phase 02 prerequisites for shared deployment. The Windows evidence file is an observed
environment snapshot, not a portable hash-locked requirements file.

## Proposed later dependencies

| Technology | Justification / gate | Compatibility status |
| --- | --- | --- |
| asyncio | Bounded acquisition and connection lifecycle | Standard library; acquisition not implemented |
| SQLAlchemy Core | Parameterized dialect compilation and async pools | Official docs describe [asyncpg](https://docs.sqlalchemy.org/en/20/dialects/postgresql.html#module-sqlalchemy.dialects.postgresql.asyncpg) and [asyncmy](https://docs.sqlalchemy.org/en/20/dialects/mysql.html#module-sqlalchemy.dialects.mysql.asyncmy); Phase 02 must pin/test actual driver/server versions |
| asyncpg / asyncmy | PostgreSQL / MySQL async transport | Not installed or integrated; TLS, cancellation, decimal/NULL/session behavior require real-engine tests |
| SQLGlot | Dialect AST parsing and dependency traversal | Not installed; Phase 04 must verify node allowlist and parser-version invalidation |
| PostgreSQL / MySQL | Initial source databases | No server version selected or claimed tested; choose supported versions in Phase 02 capability matrix |
| Pandas | Independent typed reference/differential evaluation | Not installed; Phase 06 must specify nullable and decimal semantics; never use float for money |
| Hypothesis | Generated invariant and AST/contract cases | Not installed; add when executable property tests exist |
| HashiCorp Vault | Dynamic service credentials and isolated key references | Not deployed; auth/lease/revocation/API/version/licensing review required |
| mTLS | Verified workload transport and identity | Not configured; CA issuance, hostname/identity, expiry and revocation must be tested |
| HMAC-SHA256 | Keyed domain-separated pseudonymization | Proposed; standard-library reference possible; no secret-handling or SQL function assumed portable |
| Ed25519 | Signed audit checkpoints | Proposed; select a maintained cryptographic library and verify vectors/key custody in Phase 07 |
| Docker / Compose | Reproducible diagnostic and later integration topology | Files prepared; Docker unavailable locally; no container execution claim |
| GitHub Actions | Hosted Linux/Python matrix | Workflow prepared; not run remotely; official [checkout](https://github.com/actions/checkout) and [setup-python](https://github.com/actions/setup-python) actions |

No Firebase, SQLite, probabilistic classifiers, blockchain or extra microservices are
included. The frontend has no dependency manifest because its framework is undecided.

## RE2 rules and platform limits

RE2 excludes backreferences and lookaround assertions; unsupported patterns must be
rejected, never silently evaluated by Python's backtracking engine. See the
[official syntax](https://github.com/google/re2/blob/main/doc/syntax.txt) and
[design rationale](https://github.com/google/re2/blob/main/README.md).

The proposed candidates in policies/sensitivity/rule_candidates.json use only explicit
ASCII character classes and bounded repetition. They are disabled design fixtures,
not a detector registry or a claim of PAN/Aadhaar validation. A twelve-digit shape is
ambiguous; checksum, semantic, relational and coverage evidence still need implementation.

To verify them after installing the optional extra:

~~~console
python -m pip install -e ".[rules]"
python scripts/check_re2_rules.py
~~~

The [official Python binding](https://pypi.org/project/google-re2/) notes native build
requirements and platform limitations. Binary wheel availability must be checked for the
chosen Python/platform; the successful CPython 3.11 Windows wheel install does not validate
all platforms. CI includes a separate Linux syntax job. Failure to install RE2 must leave
the rule validation unavailable; it never enables an alternative engine.
