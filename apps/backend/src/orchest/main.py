from importlib.metadata import version
from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Orchest API", version=version("orchest"))


class HealthResponse(BaseModel):
    status: Literal["ok"]


@app.get("/api/v1/health")
async def get_health() -> HealthResponse:
    """Report that the API process can handle requests."""
    return HealthResponse(status="ok")
