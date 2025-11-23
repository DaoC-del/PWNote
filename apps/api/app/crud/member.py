from sqlalchemy.orm import Session
from app.models.member import Member
from app.schemas.member import MemberCreate, MemberUpdate

def create_member(db: Session, data: MemberCreate):
    m = Member(name=data.name, phone=data.phone)
    db.add(m)
    db.commit()
    db.refresh(m)
    return m

def list_members(db: Session):
    return db.query(Member).order_by(Member.created_at.desc()).all()

def get_member(db: Session, member_id: str):
    return db.query(Member).filter(Member.id == member_id).first()

def update_member(db: Session, member: Member, data: MemberUpdate):
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(member, k, v)
    db.commit()
    db.refresh(member)
    return member
