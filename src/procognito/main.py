"""Local diagnostic ASGI scaffold. No database or query execution endpoints."""

from fastapi import FastAPI
from fastapi.responses import JSONResponse

from procognito import __version__
from procognito.core.config import Settings


def create_app() -> FastAPI:
    settings = Settings()
    application = FastAPI(
        title=settings.service_name,
        version=__version__,
        description="Phase 01 diagnostic scaffold. Privacy enforcement is unavailable.",
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
        debug=False,
    )

    @application.get("/healthz", include_in_schema=False)
    async def health() -> dict[str, str]:
        return {"status": "alive", "phase": settings.development_phase}

    @application.get("/readyz", include_in_schema=False)
    async def readiness() -> JSONResponse:
        return JSONResponse(
            status_code=503,
            content={"status": "not_ready", "reason": "ENFORCEMENT_UNAVAILABLE"},
        )

    return application


app = create_app()
