# PRISM deterministic classification rules

Status: rule specification; detectors, routing and validators are not implemented in Phase 01.

PRISM produces a label set containing `PII_HIGH`, `FINANCIAL_CONFIDENTIAL`, both, or neither, together with an explicit classification state and evidence references. Metadata, samples, structural fingerprints and relationship evidence jointly inform the result. The catalogue must distinguish unresolved evidence from a reviewed classification. Sampling never proves a column has no sensitive data.

## Evidence and rule stages

| Stage | Proposed operation | Security condition |
|---|---|---|
| Metadata | Normalize identifiers and type/constraint descriptors into versioned structural features | Names are hints; misleading names and opaque identifiers are tested |
| Shared predicates | Compute reusable length, character-class, NULL and delimiter features once per value | Reuse never changes predicate semantics across detectors |
| Routing | Select candidate detectors from type, structure and policy | Ambiguous cases enter a conservative fallback; routing must not silently drop positives |
| Format validation | RE2-compatible anchored patterns for candidate shapes | Match size and input length are bounded; patterns have no backreferences/lookarounds |
| Checksum/semantic validation | Deterministic checks where applicable | Valid format/checksum is evidence, not proof of identity or document authenticity |
| Relational reasoning | Propagate constrained evidence through approved key relationships | Joinability alone does not establish equivalent sensitivity or authorization |
| Decision | Apply versioned explicit precedence rules and record provenance | Conflicting/insufficient evidence remains protected and unresolved |

## Initial label intentions

PAN, Aadhaar, personal contact numbers and other approved identity/contact identifiers are candidates for `PII_HIGH`. Account identifiers, balances, transaction amounts and related financial attributes may require `FINANCIAL_CONFIDENTIAL` depending on policy and context. A transaction status can be confidential even without a recognizable text pattern. A column can receive both labels.

Identifiers with familiar formats can occur in benign text; checksum-valid synthetic examples can be false positives. Conversely, encrypted, tokenized, malformed, embedded or very rare PII may evade format detection. Rules must declare their applicable types, normalization, predicates, validators, positive conditions, negative examples, limitations and evidence requirements.

## Pattern portability

Proposed regex rules must pass compilation with the actual RE2-compatible runtime before adoption. Do not validate using Python's more permissive regex engine and assume portability. No backreferences, lookbehind, lookahead, recursive patterns or unsupported Unicode constructs are allowed. Complex validation belongs in explicit bounded deterministic code. RE2 dependency/platform availability is an adoption gate, not an already-integrated feature.

## Evaluation gates

Use synthetic column-level ground truth plus row-level rare-sensitive cases. Compare an exhaustive detector baseline against routed/shared-predicate evaluation with identical rule versions. Count detector calls and predicate calls separately. Report precision, recall, F1, false-negative examples, unresolved coverage and sensitivity-label breakdown. Routing is acceptable only if it preserves baseline decisions for the test corpus and passes adversarial tests; finite tests do not prove complete real-world detection.
