from typing import Any

import redis.asyncio as redis
from fastapi import APIRouter, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine

from app.core.config import get_settings

router = APIRouter(prefix="/health", tags=["Health"])
settings = get_settings()


@router.get("", status_code=status.HTTP_200_OK)
async def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "service": settings.app_name,
        "version": settings.app_version,
    }


@router.get("/ready", status_code=status.HTTP_200_OK)
async def readiness_check() -> dict[str, Any]:
    checks: dict[str, str] = {"database": "unknown", "redis": "unknown"}

    engine = create_async_engine(settings.database_url, pool_pre_ping=True)
    try:
        async with engine.connect() as connection:
            await connection.execute(text("SELECT 1"))
        checks["database"] = "healthy"
    except Exception:
        checks["database"] = "unhealthy"
    finally:
        await engine.dispose()

    redis_client = redis.from_url(settings.redis_url, decode_responses=True)
    try:
        await redis_client.ping()
        checks["redis"] = "healthy"
    except Exception:
        checks["redis"] = "unhealthy"
    finally:
        await redis_client.aclose()

    overall_status = (
        "ready" if all(value == "healthy" for value in checks.values()) else "not_ready"
    )
    return {"status": overall_status, "checks": checks}
