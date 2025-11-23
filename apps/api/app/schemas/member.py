from pydantic import BaseModel
from typing import Optional
from decimal import Decimal

class MemberCreate(BaseModel):
    name: str
    phone: Optional[str] = None

class MemberUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    status: Optional[int] = None

class MemberOut(BaseModel):
    id: str
    name: str
    phone: Optional[str]
    balance: Decimal
    total_recharge: Decimal
    total_spend: Decimal
    status: int

    class Config:
        from_attributes = True
