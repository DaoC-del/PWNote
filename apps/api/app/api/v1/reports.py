from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import text
from datetime import datetime
from app.api.deps import get_db

router = APIRouter()

@router.get("/summary")
def summary(
    from_dt: datetime = Query(..., alias="from"),
    to_dt: datetime = Query(..., alias="to"),
    db: Session = Depends(get_db),
):
    sql = text("""
    select
      sum(case when type=1 then amount else 0 end) as income,
      sum(case when type=2 then amount else 0 end) as expense,
      sum(case when type=1 then amount else 0 end)
        - sum(case when type=2 then amount else 0 end) as gross
    from ledger_entries
    where happened_at between :from_dt and :to_dt
    """)
    row = db.execute(sql, {"from_dt": from_dt, "to_dt": to_dt}).mappings().first()
    return row or {"income": 0, "expense": 0, "gross": 0}

@router.get("/by-day")
def by_day(
    from_dt: datetime = Query(..., alias="from"),
    to_dt: datetime = Query(..., alias="to"),
    db: Session = Depends(get_db),
):
    sql = text("""
    select
      date_trunc('day', happened_at) as day,
      sum(case when type=1 then amount else 0 end) as income,
      sum(case when type=2 then amount else 0 end) as expense
    from ledger_entries
    where happened_at between :from_dt and :to_dt
    group by day
    order by day
    """)
    rows = db.execute(sql, {"from_dt": from_dt, "to_dt": to_dt}).mappings().all()
    return list(rows)
