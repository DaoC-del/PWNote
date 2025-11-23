from pydantic import BaseModel
from typing import Optional
from decimal import Decimal
from datetime import datetime

class LedgerCreate(BaseModel):
    type: int  # 1收入 / 2支出
    amount: Decimal
    category: str
    method: str
    member_id: Optional[str] = None
    note: Optional[str] = None
    happened_at: Optional[datetime] = None
    created_by: Optional[str] = "system"

class LedgerOut(BaseModel):
    id: str
    type: int
    amount: Decimal
    category: str
    method: str
    member_id: Optional[str]
    ref_type: Optional[str]
    ref_id: Optional[str]
    note: Optional[str]
    happened_at: datetime
    created_by: str

    class Config:
        from_attributes = True
