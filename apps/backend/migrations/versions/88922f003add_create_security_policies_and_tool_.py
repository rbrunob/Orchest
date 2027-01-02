"""create security policies and tool permissions

Revision ID: 88922f003add
Revises: ff4a9813b0e0
Create Date: 2027-01-01 21:12:04.737297

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "88922f003add"
down_revision: str | Sequence[str] | None = "ff4a9813b0e0"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Create security policies and their tool permissions."""
    op.create_table(
        "security_policies",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("max_execution_seconds", sa.Integer(), nullable=False),
        sa.Column("max_workflow_steps", sa.Integer(), nullable=False),
        sa.Column("max_tool_calls", sa.Integer(), nullable=False),
        sa.Column("max_agent_iterations", sa.Integer(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name="pk_security_policies"),
        sa.UniqueConstraint("name", name="uq_security_policies_name"),
        sa.CheckConstraint(
            "max_execution_seconds > 0",
            name="ck_security_policies_max_execution_seconds_positive",
        ),
        sa.CheckConstraint(
            "max_workflow_steps > 0",
            name="ck_security_policies_max_workflow_steps_positive",
        ),
        sa.CheckConstraint(
            "max_tool_calls > 0",
            name="ck_security_policies_max_tool_calls_positive",
        ),
        sa.CheckConstraint(
            "max_agent_iterations > 0",
            name="ck_security_policies_max_agent_iterations_positive",
        ),
    )

    op.create_table(
        "policy_tools",
        sa.Column("policy_id", sa.Uuid(), nullable=False),
        sa.Column("tool_id", sa.Uuid(), nullable=False),
        sa.ForeignKeyConstraint(
            ["policy_id"],
            ["security_policies.id"],
            name="fk_policy_tools_policy_id",
        ),
        sa.ForeignKeyConstraint(
            ["tool_id"],
            ["tools.id"],
            name="fk_policy_tools_tool_id",
        ),
        sa.PrimaryKeyConstraint("policy_id", "tool_id", name="pk_policy_tools"),
    )


def downgrade() -> None:
    """Drop tool permissions and security policies."""
    op.drop_table("policy_tools")
    op.drop_table("security_policies")
