from uuid import UUID

from sqlalchemy import create_engine, text

from orchest.config import get_database_url

DEFAULT_POLICY_ID = UUID("0d9d2f5e-cafc-42d3-bf65-24fb55a9a655")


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
    finally:
        engine.dispose()

    if inserted_id is None:
        print("Default security policy already exists.")
    else:
        print("Default security policy created.")


if __name__ == "__main__":
    main()
