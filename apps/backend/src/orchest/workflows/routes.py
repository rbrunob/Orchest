from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, StringConstraints

from orchest.workflows import repository

router = APIRouter(prefix="/api/v1/workflows", tags=["workflows"])


class WorkflowCreate(BaseModel):
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    description: str | None = None


class WorkflowResponse(BaseModel):
    id: UUID
    name: str
    description: str | None
    security_policy_id: UUID


@router.post("", status_code=status.HTTP_201_CREATED)
def create_workflow(payload: WorkflowCreate) -> WorkflowResponse:
    row = repository.create_workflow(payload.name, payload.description)
    return WorkflowResponse.model_validate(row)


@router.get("/{workflow_id}")
def get_workflow(workflow_id: UUID) -> WorkflowResponse:
    row = repository.get_workflow(workflow_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Workflow not found")

    return WorkflowResponse.model_validate(row)
