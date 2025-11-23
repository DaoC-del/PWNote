import uuid
from sqlalchemy import Column, String, Numeric, DateTime, ForeignKey, func, Text
from app.core.database import Base
from app.models.base import TimestampMixin

class MemberRecharge(Base, TimestampMixin):
    __tablename__ = "member_recharges"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    member_id = Column(String, ForeignKey("members.id"), nullable=False)

    amount = Column(Numeric(12, 2), nullable=False)
    bonus = Column(Numeric(12, 2), nullable=False, default=0)
    method = Column(String, nullable=False)

    ledger_id = Column(String, ForeignKey("ledger_entries.id"), nullable=False)

    note = Column(Text, nullable=True)
    happened_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    created_by = Column(String, nullable=False, default="system")
