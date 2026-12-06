"""Stable vocabulary; absence of evidence never implies non-sensitive data."""

from enum import StrEnum


class SensitivityLabel(StrEnum):
    PII_HIGH = "PII_HIGH"
    FINANCIAL_CONFIDENTIAL = "FINANCIAL_CONFIDENTIAL"


class ClassificationState(StrEnum):
    UNRESOLVED = "UNRESOLVED"
    CLASSIFIED = "CLASSIFIED"


class SourceDialect(StrEnum):
    POSTGRESQL = "postgresql"
    MYSQL = "mysql"


class DecisionEffect(StrEnum):
    DENY = "DENY"
    ALLOW_PROTECTED = "ALLOW_PROTECTED"


class MaskingMode(StrEnum):
    REDACT = "REDACT"
    PARTIAL = "PARTIAL"
    HMAC_SHA256 = "HMAC_SHA256"
