import uuid
from sqlalchemy import Column, String, Numeric, SmallInteger
from app.core.database import Base
from app.models.base import TimestampMixin

class Member(Base, TimestampMixin):
    __tablename__ = "members"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    phone = Column(String, nullable=True)

    balance = Column(Numeric(12, 2), nullable=False, default=0)
    total_recharge = Column(Numeric(12, 2), nullable=False, default=0)
    total_spend = Column(Numeric(12, 2), nullable=False, default=0)

    status = Column(SmallInteger, nullable=False, default=0)  # 0正常/1冻结
