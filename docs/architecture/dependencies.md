# Dependencies

The installable package and development extras are declared in [pyproject.toml](../../pyproject.toml).
Python 3.11–3.13 is covered by CI. Application dependencies are currently FastAPI and
minimal Uvicorn; pytest/httpx, Ruff, mypy, build and PyYAML are development tools.

| Technology | Purpose | Integration |
| --- | --- | --- |
| FastAPI / Uvicorn | Diagnostic ASGI application | Implemented |
| SQLAlchemy Core + asyncpg / asyncmy | Parameterized PostgreSQL/MySQL operations and async pooling | Next connectivity milestone |
| SQLGlot | Dialect AST analysis and the explicit SQL subset | Planned with SENTINEL |
| google-re2 | Deterministic pattern syntax | Optional rules extra; two disabled shape candidates compile |
| Pandas / Hypothesis | Independent differential and generated invariant tests | Planned with executable evaluators |
| Vault / mTLS | Leased credentials and verified workload identity | Connectivity/infrastructure work |
| HMAC-SHA256 / Ed25519 | Keyed masks and signed audit checkpoints | Planned with VEIL/EvidenceGraph |

SQLAlchemy documents the [asyncpg](https://docs.sqlalchemy.org/en/20/dialects/postgresql.html#module-sqlalchemy.dialects.postgresql.asyncpg)
and [asyncmy](https://docs.sqlalchemy.org/en/20/dialects/mysql.html#module-sqlalchemy.dialects.mysql.asyncmy)
dialects. Driver TLS, cancellation, decimal/NULL and session behavior require tests against
both real database engines. Parser or driver upgrades invalidate affected verification evidence.

## RE2 compatibility

[RE2 syntax](https://github.com/google/re2/blob/main/doc/syntax.txt) excludes backreferences
and lookaround assertions. Unsupported expressions must be rejected without a Python re
fallback. Binary wheel availability depends on platform and Python version; see the
[official binding](https://pypi.org/project/google-re2/).

~~~console
python -m pip install -e ".[rules]"
python scripts/check_re2_rules.py
~~~

The candidates use ASCII character classes and bounded repetition. They are disabled
format fixtures, not a classifier or proof of identity. PAN/Aadhaar checksums, relational
evidence and rare-value coverage remain separate validation requirements.

Deployment needs reviewed dependency locks and image digests. Declared ranges do not
establish compatibility with every possible combination. No SQLite, Firebase, probabilistic
classifier, blockchain or extra microservice is part of the architecture.
