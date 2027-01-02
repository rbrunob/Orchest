from uuid import UUID, uuid4

from sqlalchemy import Connection, bindparam, create_engine, text
from sqlalchemy.dialects.postgresql import JSONB

from orchest.config import get_database_url

DEFAULT_POLICY_ID = UUID("0d9d2f5e-cafc-42d3-bf65-24fb55a9a655")


def seed_text_trim(connection: Connection) -> bool:
    text_schema = {
        "type": "object",
        "properties": {
            "text": {"type": "string", "maxLength": 2048},
        },
        "required": ["text"],
        "additionalProperties": False,
    }

    statement = text("""
        INSERT INTO public.tools (
            id, key, name, description, version,
            input_schema, output_schema, is_active
        )
        VALUES (
            :id, :key, :name, :description, :version,
            :input_schema, :output_schema, FALSE
        )
        ON CONFLICT (key) DO NOTHING
        RETURNING id
    """).bindparams(
        bindparam("input_schema", type_=JSONB()),
        bindparam("output_schema", type_=JSONB()),
    )

    tool = {
        "id": uuid4(),
        "key": "text.trim",
        "name": "Trim Text",
        "description": "Remove leading and trailing whitespace from text.",
        "version": "1.0.0",
        "input_schema": text_schema,
        "output_schema": text_schema,
    }
    inserted_id = connection.execute(statement, tool).scalar_one_or_none()
    return inserted_id is not None


def main() -> None:
    statement = text("""
        INSERT INTO public.security_policies (
            id, name, description, max_execution_seconds,
            max_workflow_steps, max_tool_calls, max_agent_iterations
        )
        VALUES (
            :id, :name, :description, :max_execution_seconds,
            :max_workflow_steps, :max_tool_calls, :max_agent_iterations
        )
        ON CONFLICT (id) DO NOTHING
        RETURNING id
    """)
    policy = {
        "id": DEFAULT_POLICY_ID,
        "name": "Default",
        "description": "Default policy with no tool permissions.",
        "max_execution_seconds": 60,
        "max_workflow_steps": 20,
        "max_tool_calls": 5,
        "max_agent_iterations": 3,
    }

    engine = create_engine(get_database_url())
    try:
        with engine.begin() as connection:
            inserted_id = connection.execute(statement, policy).scalar_one_or_none()
            tool_created = seed_text_trim(connection)
    finally:
        engine.dispose()

    if inserted_id is None:
        print("Default security policy already exists.")
    else:
        print("Default security policy created.")

    if tool_created:
        print("Text trim tool created.")
    else:
        print("Text trim tool already exists.")


if __name__ == "__main__":
    main()
