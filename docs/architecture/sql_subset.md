# SQL security restrictions

Status: design allowlist for the first implementation. Phase 01 exposes no query execution route. SQLGlot parsing is proposed; successful parsing alone will never imply authorization.

## Initial subset: `select-v0`

The first supported grammar is exactly one `SELECT` from one explicitly named base relation, with a nonempty list of explicit column references. Aliases must be unique and resolve unambiguously. The only user predicate considered initially is an allowlisted equality comparison between an authorized nonprotected field and a bound parameter; task and record predicates are independently injected by the compiler. Only a compiler-owned bounded row limit is accepted. Parameters are separate from SQL text.

All other syntax is rejected until an extension has its own dependency resolver, privacy rules, dialect fixtures and APCC verification evidence. Initial rejections include:

- Multiple statements, comments used to hide statement boundaries, DDL, DML, transactions, session commands and `SELECT INTO`.
- `*`, catalog introspection, unresolved names, duplicate output names, views without approved lineage and cross-database references.
- User functions, expressions, casts, operators other than the approved equality form, volatile functions and server file/network functions.
- Joins, subqueries, CTEs, unions/set operations, lateral relations, recursive queries and windows.
- User-controlled ordering, offset, grouping, distinct, aggregation, arbitrary limits, query hints and locking clauses.

The exact AST node allowlist must be versioned and tested against both dialects before Phase 04 acceptance. Textual filtering, regex SQL rewriting and parse-error fallback are prohibited. A parser upgrade invalidates applicable verification artifacts.

## Dependency analysis and future extensions

SENTINEL must resolve every source dependency, not just visible output columns. Future joins, predicates, order keys, aggregates and expressions require authorization for those uses. Masking a projection cannot make a sensitive `WHERE`, `ORDER BY`, join or count safe. Future aggregate releases need explicit small-group and repeated-query rules; they are outside the initial subset.

Record-scope injection and masking transform a parsed AST. The protected AST is revalidated, compiled for a fingerprinted dialect and checked by PHANTOM before execution. No raw query is sent after a compiler failure. Bound parameter values remain ephemeral and are absent from audit events, traces and exception text.

## Limits of the boundary

The subset deliberately restricts exposure but does not prove noninterference against timing, availability, collusion, external knowledge or arbitrarily repeated allowed requests. Rate limits, task scoping, result limits and investigation logs are supporting controls. Residual risks remain documented in the [threat model](../threat_model/model.md).
