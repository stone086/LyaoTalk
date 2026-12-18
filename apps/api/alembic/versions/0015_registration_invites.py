from alembic import op
import sqlalchemy as sa

revision = "0015_registration_invites"
down_revision = "0014_one_push_per_account"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "registration_invites",
        sa.Column("digest", sa.String(64), primary_key=True),
        sa.Column("issuer_id", sa.String(), sa.ForeignKey("accounts.id", ondelete="CASCADE"), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("registration_invites")
