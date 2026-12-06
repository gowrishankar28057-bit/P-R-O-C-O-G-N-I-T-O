# Database capability fingerprints

Status: proposed APCC input; no database probes are implemented in Phase 01.

A capability fingerprint records the exact execution semantics on which a compiled privacy contract depends. It is separate from SEC-X's column structural fingerprint. Version strings alone are insufficient: server configuration, extensions, privileges and collations can change behavior without changing the product name.

## Required fields

Record dialect and exact server version; driver and SQLAlchemy versions; encoding; database and column collations; timezone; NULL behavior; numeric precision and decimal rounding; identifier quoting/case rules; string length/substring behavior; supported masking expressions; approved HMAC mechanism and key boundary; read-only transaction behavior; isolation options; statement timeout mechanism; relevant SQL modes; approved extension versions; and effective restricted-account privileges.

Each field records probe version, observation time, sanitized source ID and evidence ID. Record which fields were observed, configured or unverified. An unknown required capability is incompatible. Credentials, connection strings, host secrets and probe result values from real tables never enter the fingerprint.

## Probe method

Phase 02/06 probes will use temporary synthetic constants or dedicated test fixtures under the restricted account. No probe changes business records. Operators approve any extension installation separately. Probe failures, revoked privileges, disabled extensions, collation changes, failover to a different server and relevant configuration drift invalidate affected contracts.

The canonical fingerprint serialization is versioned and hashed. APCC stores the required field subset with a plan, rather than treating every unrelated setting as a universal invalidation. LOCKDOWN periodically rechecks the approved boundary and signals changes. A plan may execute only after dependency comparison succeeds.

## PostgreSQL and MySQL differences to test

Fixtures must cover decimal precision, timezone conversion, Unicode length, case-sensitive identifiers, trailing spaces, case/accent collation, empty strings, parameter typing, NULL equality and partial masking. Driver defaults and session SQL modes are explicit dependencies. A PostgreSQL-specific function cannot be emitted for MySQL merely because its result looks similar in one example.

See [masking semantics](masking_semantics.md) and [verification](apcc_verification.md).
