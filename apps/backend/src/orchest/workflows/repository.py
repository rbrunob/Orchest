from functools import cache
from uuid import UUID, uuid4

from sqlalchemy import Engine, RowMapping, create_engine, text

from orchest.config import DEFAULT_POLICY_ID, get_database_url


@cache
def get_engine() -> Engine:
    return create_engine(get_database_url())


def create_workflow(name: str, description: str | None) -> RowMapping:
    statement = text("""
        INSERT INTO public.workflows (id, name, description, security_policy_id)
        VALUES (:id, :name, :description, :security_policy_id)
        RETURNING id, name, description, security_policy_id
    """)
    values = {
        "id": uuid4(),
        "name": name,
        "description": description,
        "security_policy_id": DEFAULT_POLICY_ID,
    }

    with get_engine().begin() as connection:
        return connection.execute(statement, values).mappings().one()


def get_workflow(workflow_id: UUID) -> RowMapping | None:
    statement = text("""
        SELECT id, name, description, security_policy_id
        FROM public.workflows
        WHERE id = :id
    """)

    with get_engine().connect() as connection:
        return (
            connection.execute(statement, {"id": workflow_id}).mappings().one_or_none()
        )
