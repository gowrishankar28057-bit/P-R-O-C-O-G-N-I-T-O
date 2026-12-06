# Benchmark methodology

Status: proposed evaluation program. No product benchmark, latency, F1 score or comparative
speedup has been measured. No numerical performance target has been adopted in Phase 01.
Agree budgets and acceptance thresholds before tuning/evaluating each implementation phase.

## Workloads and baselines

| Workload | Controlled comparison | Metrics |
| --- | --- | --- |
| Metadata acquisition | Serial per-column versus bounded batched retrieval on identical snapshots | Wall time, round trips, database I/O, rows/bytes scanned, source load |
| Adaptive/incremental discovery | Full rescan versus version-aware reacquisition at equal coverage objectives | Read work, invalidation completeness, freshness, recovery cost |
| Classification | Exhaustive detectors versus shared predicates/routing on identical evidence | TP/FP/FN, precision/recall/F1, abstentions, invocations, CPU/memory |
| Runtime protection | Equivalent accepted queries/policies with and without each instrumented cost center | p50/p95/p99 latency, throughput, errors, pool wait, memory and audit delay |
| Cross-database verification | Both real dialects and independent reference/Pandas evaluators | Typed agreement, unsupported cases, validation time and source integrity |
| Selective revalidation | Dependency-driven versus exhaustive revalidation after the same changes | Affected-set agreement, work/time avoided, missed invalidations |
| Security-state recovery | Controlled drift/revocation/fault injection | Detection, closure, session revocation and verified recovery delay |

A no-protection query is a cost reference, not a security-equivalent competing solution.
Performance comparisons require equal result bounds, disclosure semantics, source snapshots,
masking modes, audit durability and failure behavior. Optimizations may not skip required checks.

## Reproducible experiment protocol

Publish CPU/RAM/storage/OS, Python and dependency versions, server versions/settings,
container limits, network placement, fixture schema/seed/size/distribution, rule/policy/
contract versions, connection bounds, concurrency and timeouts. Declare warm versus cold
cache, preparation cost, warm-up procedure, repetitions and stopping conditions in advance.

Scale independent axes: table/column counts, relation width, row counts, label prevalence,
rare-PII frequency, NULL fraction, skew, number of roles/tasks, accepted query shapes and
concurrent sessions. Synthetic scale does not imply representative production banking load.

Record all trials, including timeouts, denials and failures. Do not discard slow/error
trials silently. Randomize or counterbalance trial order, isolate competing background load,
report medians/tails and uncertainty, and avoid confident tail claims from inadequate samples.
Measure acquisition, classification, compilation, execution, validation and auditing separately
as well as end-to-end. Include setup/verification amortization assumptions.

## Target register versus measured results

| Target category | Planned gate | Measured result |
| --- | --- | --- |
| Classification quality | Predeclared per-label recall/precision and unresolved coverage thresholds | Not measured |
| Routing optimization | Preserve required exhaustive-baseline detections while reducing detector work | Not measured |
| Source load | Stay within agreed connection/I/O/row/time budgets | Not measured |
| Masking/disclosure | Exact contract outputs; no observed forbidden release in the agreed corpus | Not measured |
| Dialect equivalence | Accepted combinations agree with independent reference under fixed semantics | Not measured |
| Audit | Required lifecycle evidence durable before release; seeded tampering detected within anchor scope | Not measured |
| Drift/bypass | Unauthorized paths denied and recovery/revocation bounds agreed then measured | Not measured |
| Latency/throughput | Numerical budgets set from a declared workload and baseline before optimization | Not measured |

Persist raw non-sensitive trial metrics and manifests in ignored benchmark-results/;
commit only reviewed aggregate results and reproducible generators when they exist.
Never publish raw rows, query literals, source credentials or low-entropy PII fingerprints.
No competitor performance claim is authorized by a documentation comparison. Any future
vendor evaluation must disclose edition, licensing/configuration, equivalent semantics
and test scope. [Validation methodology](methodology.md) defines correctness prerequisites.
