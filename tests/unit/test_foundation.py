"""Actual diagnostic behavior and conservative boundary defaults."""

import asyncio
from dataclasses import FrozenInstanceError

import httpx
import pytest

from procognito.core.constants import ClassificationState, DecisionEffect
from procognito.core.exceptions import EnforcementUnavailable, QueryRejected
from procognito.core.interfaces import (
    AccessDecision,
    ColumnClassification,
    ColumnRef,
    VerificationResult,
)
from procognito.main import create_app


async def request(method: str, path: str) -> httpx.Response:
    transport = httpx.ASGITransport(app=create_app())
    async with httpx.AsyncClient(transport=transport, base_url="http://foundation.test") as client:
        return await client.request(method, path, json={"sql": "synthetic-private-literal"})


def test_liveness_is_not_readiness() -> None:
    assert asyncio.run(request("GET", "/healthz")).json() == {"status": "alive", "phase": "01"}
    response = asyncio.run(request("GET", "/readyz"))
    assert response.status_code == 503
    assert response.json() == {
        "status": "not_ready",
        "reason": "ENFORCEMENT_UNAVAILABLE",
    }


@pytest.mark.parametrize("path", ["/query", "/discovery", "/policies", "/docs", "/openapi.json"])
@pytest.mark.parametrize("method", ["GET", "POST"])
def test_no_business_or_interactive_api_is_exposed(path: str, method: str) -> None:
    response = asyncio.run(request(method, path))
    assert response.status_code == 404
    assert "synthetic-private-literal" not in response.text


def test_unknown_boundary_state_has_no_authority() -> None:
    classification = ColumnClassification(ColumnRef("source-1", "column-1", "schema-1"))
    assert classification.state is ClassificationState.UNRESOLVED
    assert not classification.labels
    assert AccessDecision().effect is DecisionEffect.DENY
    assert not VerificationResult().passed
    with pytest.raises(FrozenInstanceError):
        classification.state = ClassificationState.CLASSIFIED


@pytest.mark.parametrize(
    ("error", "code"),
    [(EnforcementUnavailable(), "ENFORCEMENT_UNAVAILABLE"), (QueryRejected(), "QUERY_REJECTED")],
)
def test_public_errors_are_fixed_codes(error: Exception, code: str) -> None:
    assert str(error) == code
