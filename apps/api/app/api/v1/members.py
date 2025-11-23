from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.member import MemberCreate, MemberUpdate, MemberOut
from app.crud.member import create_member, list_members, get_member, update_member

router = APIRouter()

@router.post("", response_model=MemberOut)
def create(data: MemberCreate, db: Session = Depends(get_db)):
    return create_member(db, data)

@router.get("", response_model=list[MemberOut])
def list_(db: Session = Depends(get_db)):
    return list_members(db)

@router.get("/{member_id}", response_model=MemberOut)
def get_(member_id: str, db: Session = Depends(get_db)):
    m = get_member(db, member_id)
    if not m:
        raise HTTPException(404, "member not found")
    return m

@router.patch("/{member_id}", response_model=MemberOut)
def patch(member_id: str, data: MemberUpdate, db: Session = Depends(get_db)):
    m = get_member(db, member_id)
    if not m:
        raise HTTPException(404, "member not found")
    return update_member(db, m, data)
