"""Immutable boundary vocabulary and abstract ports, not functioning engines.

Identifiers are opaque, non-PII references. No protocol accepts raw samples for
persistence. Implementations must enforce the detailed documentation contracts.
"""

from dataclasses import dataclass, field
from typing import Protocol

from procognito.core.constants import (
    ClassificationState,
    DecisionEffect,
    SensitivityLabel,
    SourceDialect,
)


@dataclass(frozen=True, slots=True)
class ColumnRef:
    source_id: str
    column_id: str
    schema_version: str


@dataclass(frozen=True, slots=True)
class EvidenceRef:
    evidence_id: str
    rule_version: str
    coverage_version: str


@dataclass(frozen=True, slots=True)
class ColumnClassification:
    column: ColumnRef
    state: ClassificationState = ClassificationState.UNRESOLVED
    labels: frozenset[SensitivityLabel] = frozenset()
    evidence: tuple[EvidenceRef, ...] = ()


@dataclass(frozen=True, slots=True)
class QueryContext:
    actor_id: str
    role_ids: frozenset[str]
    task_id: str
    policy_version: str
    request_id: str


@dataclass(frozen=True, slots=True)
class AccessDecision:
    effect: DecisionEffect = DecisionEffect.DENY
    reason_codes: tuple[str, ...] = ("UNIMPLEMENTED",)
    evidence_ids: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class ContractRef:
    contract_id: str
    policy_version: str
    capability_version: str
    catalogue_version: str


@dataclass(frozen=True, slots=True)
class ProtectedPlanRef:
    plan_id: str
    contract: ContractRef
    dialect: SourceDialect


@dataclass(frozen=True, slots=True)
class VerificationResult:
    passed: bool = False
    reason_codes: tuple[str, ...] = ("NOT_VERIFIED",)


@dataclass(frozen=True, slots=True)
class AuditEvent:
    """Minimal draft event; only opaque IDs and allowlisted codes, never free text."""

    event_id: str
    request_id: str
    actor_id: str
    policy_version: str
    effect: DecisionEffect
    reason_codes: tuple[str, ...]
    evidence_ids: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class QueryRequest:
    """Ephemeral request only. repr omits SQL; logging/serialization still forbidden."""

    context: QueryContext
    sql: str = field(repr=False)


class AcquisitionPort(Protocol):
    async def discover(self, source_id: str) -> tuple[ColumnRef, ...]: ...


class CataloguePort(Protocol):
    async def get_classification(self, column: ColumnRef) -> ColumnClassification: ...


class ClassificationPort(Protocol):
    async def classify(self, column: ColumnRef) -> ColumnClassification: ...


class AuthorizationPort(Protocol):
    async def authorize(self, context: QueryContext) -> AccessDecision: ...


class QueryGuardPort(Protocol):
    async def examine(self, request: QueryRequest) -> tuple[ColumnRef, ...]: ...


class MaskingPort(Protocol):
    async def protect(self, contract: ContractRef) -> ProtectedPlanRef: ...


class LeakageValidationPort(Protocol):
    async def validate(self, plan: ProtectedPlanRef) -> VerificationResult: ...


class CompilationPort(Protocol):
    async def compile(self, contract: ContractRef, dialect: SourceDialect) -> ProtectedPlanRef: ...


class DatabaseAdapter(Protocol):
    """No generic execute(raw_sql) escape hatch in the public adapter port."""

    dialect: SourceDialect

    async def capability_version(self) -> str: ...


class AuditPort(Protocol):
    async def append(self, event: AuditEvent) -> None: ...


class SecurityStatePort(Protocol):
    async def validate_session(self, context: QueryContext) -> VerificationResult: ...
