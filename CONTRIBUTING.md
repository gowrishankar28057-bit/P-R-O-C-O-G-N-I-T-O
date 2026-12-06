# Contributing

Start with README, ARCHITECTURE, AGENTS, SECURITY and the active ROADMAP phase. Preserve
the ten named boundaries and all four expected outcomes. Scope implementation changes
to the accepted phase; significant architectural changes require an explicit decision
record and owner approval. The frontend is undecided; preserve the existing MIT licence.

## Local workflow

Use Python 3.11–3.13 and a dedicated environment. Install with python -m pip install -e
".[dev]". Run the commands under README or make check. Windows contributors can invoke
the Python module commands directly without Make.

Before submitting: Ruff lint/format, strict mypy, pytest, the foundation link/structure
checker and a Git diff/secret review. Tests must exercise behavior/invariants, not mirror
implementation lines. An empty test directory is not a passing test suite. Integration,
property-based, security, differential and benchmark suites must be added with their
relevant phase; never report unrun checks as passed.

Use typed async boundaries, explicit timeouts/cancellation/load limits, immutable versioned
contracts and stable sanitized errors. Component imports should flow through core ports.
Use SQLGlot ASTs and allowlists in future SQL code, bound values rather than interpolation,
and read-only accounts. Do not log raw requests or database driver exceptions.

## Changes and review

Each contribution should state the concrete behavior, expected-outcome mapping, phase,
threat assumptions, validation commands/results and material limitations. Include doc
updates and independent expected outputs when semantics change. Increment relevant
policy/rule/contract versions and identify invalidated artifacts.

Use synthetic data with independent hand-reviewed labels, including ambiguous names,
rare PII, NULLs and format variations. Do not copy customer records even after superficial
masking. Avoid new dependencies without documented need and compatibility checks.

No contributor may select a licence, push, publish, configure a remote, change repository
settings or claim phase completion without the required authorization and evidence.
