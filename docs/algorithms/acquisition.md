# PAX-X acquisition algorithms

Status: proposed algorithms and measurement plan. Phase 01 contains no database acquisition implementation.

## Discovery and bounded scheduling

1. Obtain authorized source metadata through the restricted adapter. Snapshot relation/column identities, types, keys, constraints and approved statistics; never treat statistics as guaranteed complete truth.
2. Compute versioned structural fingerprints and compare with SEC-X. Reuse unchanged metadata only when its dependencies and freshness requirements remain valid.
3. Plan column batches per relation to avoid one query per detector or per column. Apply byte, row, time and connection budgets; a wide binary/text field can consume its byte budget before its row budget.
4. Schedule relation batches with a global semaphore and per-source limits. Cancellation and deadlines release connections. Bounded queues prevent producers from accumulating unbounded raw observations.
5. Evaluate shared predicates while sample values are transient; persist sanitized counts, coverage, detector evidence and provenance only. Do not log sample values on errors.

## Adaptive deterministic sampling

Prefer stable key-ordered or deterministic key-hash selection over arbitrary first-row sampling. Record key selection, snapshot, seed where relevant, sampled rows, non-NULL observations, estimated relation population, observed partitions and stopping reason. A table without a stable key requires an explicitly documented fallback and weaker reproducibility claim. A seeded random sampler is reproducible only with a stable population and implementation.

Adaptation is deterministic: acquire an initial budget; expand up to configured ceilings when coverage is insufficient, patterns conflict, rare-sensitive fixtures require broader coverage, or schema/relationship evidence is ambiguous. Escalation thresholds are versioned rule inputs, not confidence probabilities invented from a small sample. A detected format can trigger a label; a missing format match does not prove absence of sensitive rows.

Statistics and partitions can guide acquisition priority, but do not eliminate the unresolved state. Empty tables, all-NULL columns, unavailable statistics, permission failures and timeouts retain explicit uncertainty. Do not mark a column safe because discovery could not read it.

## Incremental invalidation

Changes to column types, constraints, relationships, rule versions, sampling strategy or source capabilities invalidate dependent evidence. Data changes can introduce sensitive values without schema changes, so a structural fingerprint alone cannot justify indefinite evidence reuse. Freshness policies require periodic or change-triggered reacquisition; unavailable change tracking is recorded as a limitation.

## Planned measurements

Compare serial per-column acquisition against batched bounded acquisition on identical synthetic snapshots. Record metadata calls, sample queries, rows/bytes read, server I/O counters where accessible, wall time, CPU, memory and pool occupancy. Hold classification rules and coverage objectives constant. Invocation reductions do not count as improvements if they reduce recall or silently omit required evidence.
