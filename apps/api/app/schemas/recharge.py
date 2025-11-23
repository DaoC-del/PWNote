from pydantic import BaseModel
from decimal import Decimal
from typing import Optional
from datetime import datetime

class RechargeCreate(BaseModel):
    member_id: str
    amount: Decimal
    bonus: Decimal = 0
    method: str
    note: Optional[str] = None
    happened_at: Optional[datetime] = None
    created_by: Optional[str] = "system"

class RechargeOut(BaseModel):
    id: str
    member_id: str
    amount: Decimal
    bonus: Decimal
    method: str
    ledger_id: str
    note: Optional[str]
    happened_at: datetime
    created_by: str

    class Config:
        from_attributes = True
