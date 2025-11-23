from alembic import op
import sqlalchemy as sa

revision = '0001_init'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        "members",
        sa.Column("id", sa.String, primary_key=True),
        sa.Column("name", sa.String, nullable=False),
        sa.Column("phone", sa.String),
        sa.Column("balance", sa.Numeric(12,2), nullable=False, server_default="0"),
        sa.Column("total_recharge", sa.Numeric(12,2), nullable=False, server_default="0"),
        sa.Column("total_spend", sa.Numeric(12,2), nullable=False, server_default="0"),
        sa.Column("status", sa.SmallInteger, nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
    )

    op.create_table(
        "ledger_entries",
        sa.Column("id", sa.String, primary_key=True),
        sa.Column("type", sa.SmallInteger, nullable=False),
        sa.Column("amount", sa.Numeric(12,2), nullable=False),
        sa.Column("category", sa.String, nullable=False),
        sa.Column("method", sa.String, nullable=False),
        sa.Column("member_id", sa.String, sa.ForeignKey("members.id")),
        sa.Column("ref_type", sa.String),
        sa.Column("ref_id", sa.String),
        sa.Column("note", sa.Text),
        sa.Column("happened_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String, nullable=False, server_default="system"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
    )

    op.create_table(
        "member_recharges",
        sa.Column("id", sa.String, primary_key=True),
        sa.Column("member_id", sa.String, sa.ForeignKey("members.id"), nullable=False),
        sa.Column("amount", sa.Numeric(12,2), nullable=False),
        sa.Column("bonus", sa.Numeric(12,2), nullable=False, server_default="0"),
        sa.Column("method", sa.String, nullable=False),
        sa.Column("ledger_id", sa.String, sa.ForeignKey("ledger_entries.id"), nullable=False),
        sa.Column("note", sa.Text),
        sa.Column("happened_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String, nullable=False, server_default="system"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
    )

def downgrade():
    op.drop_table("member_recharges")
    op.drop_table("ledger_entries")
    op.drop_table("members")
