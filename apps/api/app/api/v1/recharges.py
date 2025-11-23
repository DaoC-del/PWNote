from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from datetime import datetime
from app.api.deps import get_db
from app.schemas.recharge import RechargeCreate, RechargeOut
from app.crud.recharge import create_recharge, list_recharges

router = APIRouter()

@router.post("", response_model=RechargeOut)
def create(data: RechargeCreate, db: Session = Depends(get_db)):
    try:
        return create_recharge(db, data)
    except ValueError as e:
        raise HTTPException(400, str(e))

@router.get("", response_model=list[RechargeOut])
def list_(
    member_id: str | None = Query(default=None, alias="memberId"),
    from_dt: datetime | None = Query(default=None),
    to_dt: datetime | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return list_recharges(db, member_id, from_dt, to_dt)
