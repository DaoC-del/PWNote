from fastapi import APIRouter
from app.api.v1 import members, ledger, recharges, reports

api_router = APIRouter()
api_router.include_router(members.router, prefix="/members", tags=["members"])
api_router.include_router(ledger.router, prefix="/ledger", tags=["ledger"])
api_router.include_router(recharges.router, prefix="/recharges", tags=["recharges"])
api_router.include_router(reports.router, prefix="/reports", tags=["reports"])
