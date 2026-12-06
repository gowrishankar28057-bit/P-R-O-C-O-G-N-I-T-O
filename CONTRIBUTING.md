# Contributing

Use Python 3.11–3.13 and install the development dependencies with:

~~~console
python -m pip install -e ".[dev]"
make check
~~~

Without Make, use the equivalent Python commands in README. Changes should include
behavioral tests and updates to the affected technical specification.

Keep the component boundaries in [ARCHITECTURE](ARCHITECTURE.md). Shared contracts belong
in core, database-specific operations in adapters, and orchestration in services. The
frontend framework is undecided.

Use typed interfaces, bounded asynchronous I/O, parameter binding and stable sanitized
errors. Unknown authorization, unsupported SQL or stale verification must fail closed.
Do not add a public raw-SQL execution path or write access for operational source accounts.

Tests and examples use synthetic data. Keep raw PII, query literals, credentials, keys and
unmasked responses out of Git, logs and audit events. Cryptographic keys have separate
purposes and custody; preserve HMAC domain/key versions and checkpoint verification history.

Before submitting, run lint/format, strict types, tests, packaging and the foundation
checker. Describe the changed behavior, actual validation, supported scope and limitations.
Update dependency/version invalidation when policy or database semantics change.

Security reports follow [SECURITY](SECURITY.md). This project uses the existing [MIT licence](LICENSE).
