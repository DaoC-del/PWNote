from sqlalchemy.orm import Session
from decimal import Decimal
from datetime import datetime
from app.models.member import Member
from app.models.recharge import MemberRecharge
from app.schemas.recharge import RechargeCreate
from app.schemas.ledger import LedgerCreate
from app.crud.ledger import create_ledger

def create_recharge(db: Session, data: RechargeCreate):
    member = db.query(Member).filter(Member.id == data.member_id).first()
    if not member:
        raise ValueError("member not found")
    if member.status == 1:
        raise ValueError("member is frozen")

    total_in = data.amount + data.bonus

    # 1) 写流水（收入）
    ledger = create_ledger(
        db,
        LedgerCreate(
            type=1,
            amount=total_in,
            category="会员充值",
            method=data.method,
            member_id=data.member_id,
            note=data.note,
            happened_at=data.happened_at or datetime.utcnow(),
            created_by=data.created_by,
        ),
        ref_type="RECHARGE",
    )

    # 2) 写充值记录
    r = MemberRecharge(
        member_id=data.member_id,
        amount=data.amount,
        bonus=data.bonus,
        method=data.method,
        ledger_id=ledger.id,
        note=data.note,
        happened_at=ledger.happened_at,
        created_by=data.created_by or "system",
    )
    db.add(r)

    # 3) 更新会员余额
    member.balance = (member.balance or Decimal("0")) + total_in
    member.total_recharge = (member.total_recharge or Decimal("0")) + data.amount

    db.commit()
    db.refresh(r)
    return r

def list_recharges(db: Session, member_id=None, from_dt=None, to_dt=None):
    q = db.query(MemberRecharge)
    if member_id:
        q = q.filter(MemberRecharge.member_id == member_id)
    if from_dt:
        q = q.filter(MemberRecharge.happened_at >= from_dt)
    if to_dt:
        q = q.filter(MemberRecharge.happened_at <= to_dt)
    return q.order_by(MemberRecharge.happened_at.desc()).all()
