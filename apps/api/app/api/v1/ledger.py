from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from datetime import datetime
from app.api.deps import get_db
from app.schemas.ledger import LedgerCreate, LedgerOut
from app.crud.ledger import create_ledger, list_ledger, reverse_ledger
from app.models.ledger import LedgerEntry

router = APIRouter()

@router.post("", response_model=LedgerOut)
def create(data: LedgerCreate, db: Session = Depends(get_db)):
    if data.type not in (1, 2):
        raise HTTPException(400, "type must be 1 or 2")
    if data.amount <= 0:
        raise HTTPException(400, "amount must be > 0")
    return create_ledger(db, data)

@router.get("", response_model=list[LedgerOut])
def list_(
    from_dt: datetime | None = Query(default=None),
    to_dt: datetime | None = Query(default=None),
    type_: int | None = Query(default=None, alias="type"),
    category: str | None = None,
    member_id: str | None = Query(default=None, alias="memberId"),
    db: Session = Depends(get_db),
):
    return list_ledger(db, from_dt, to_dt, type_, category, member_id)

@router.post("/{entry_id}/reverse", response_model=LedgerOut)
def reverse(entry_id: str, created_by: str = "system", db: Session = Depends(get_db)):
    entry = db.query(LedgerEntry).filter(LedgerEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(404, "ledger entry not found")
    return reverse_ledger(db, entry, created_by=created_by)
