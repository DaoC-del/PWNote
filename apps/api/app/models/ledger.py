import uuid
from sqlalchemy import Column, String, Numeric, SmallInteger, DateTime, ForeignKey, Text, func
from app.core.database import Base
from app.models.base import TimestampMixin

class LedgerEntry(Base, TimestampMixin):
    __tablename__ = "ledger_entries"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    type = Column(SmallInteger, nullable=False)  # 1收入 / 2支出 / 3冲正
    amount = Column(Numeric(12, 2), nullable=False)  # 永远正数

    category = Column(String, nullable=False)
    method = Column(String, nullable=False)

    member_id = Column(String, ForeignKey("members.id"), nullable=True)

    ref_type = Column(String, nullable=True)  # ORDER/RECHARGE/ADJUST
    ref_id = Column(String, nullable=True)

    note = Column(Text, nullable=True)

    happened_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    created_by = Column(String, nullable=False, default="system")
