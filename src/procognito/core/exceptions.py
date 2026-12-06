"""Stable sanitized errors; never embed SQL, literals, credentials or source rows."""


class ProcognitoError(Exception):
    """Base for future gateway errors with a public non-sensitive error code."""

    code = "PROC_ERROR"

    def __init__(self) -> None:
        super().__init__(self.code)


class EnforcementUnavailable(ProcognitoError):
    """Required enforcement/verification dependency is unavailable."""

    code = "ENFORCEMENT_UNAVAILABLE"


class QueryRejected(ProcognitoError):
    """Query is outside the supported and authorized SQL subset."""

    code = "QUERY_REJECTED"
