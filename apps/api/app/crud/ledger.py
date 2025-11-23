from sqlalchemy.orm import Session
from sqlalchemy import and_
from datetime import datetime
from decimal import Decimal
from app.models.ledger import LedgerEntry
from app.schemas.ledger import LedgerCreate

def create_ledger(db: Session, data: LedgerCreate, ref_type=None, ref_id=None):
    entry = LedgerEntry(
        type=data.type,
        amount=data.amount,
        category=data.category,
        method=data.method,
        member_id=data.member_id,
        note=data.note,
        happened_at=data.happened_at or datetime.utcnow(),
        created_by=data.created_by or "system",
        ref_type=ref_type,
        ref_id=ref_id,
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry

def list_ledger(
    db: Session,
    from_dt: datetime | None,
    to_dt: datetime | None,
    type_: int | None,
    category: str | None,
    member_id: str | None,
):
    q = db.query(LedgerEntry)

    cond = []
    if from_dt:
        cond.append(LedgerEntry.happened_at >= from_dt)
    if to_dt:
        cond.append(LedgerEntry.happened_at <= to_dt)
    if type_:
        cond.append(LedgerEntry.type == type_)
    if category:
        cond.append(LedgerEntry.category == category)
    if member_id:
        cond.append(LedgerEntry.member_id == member_id)

    if cond:
        q = q.filter(and_(*cond))

    return q.order_by(LedgerEntry.happened_at.desc()).all()

def reverse_ledger(db: Session, entry: LedgerEntry, created_by="system"):
    # 冲正：生成一条 type=3 反向引用，金额相同
    rev = LedgerEntry(
        type=3,
        amount=entry.amount,
        category=entry.category,
        method=entry.method,
        member_id=entry.member_id,
        ref_type="REVERSE",
        ref_id=entry.id,
        note=f"reverse of {entry.id}",
        created_by=created_by,
        happened_at=datetime.utcnow(),
    )
    db.add(rev)
    db.commit()
    db.refresh(rev)
    return rev
