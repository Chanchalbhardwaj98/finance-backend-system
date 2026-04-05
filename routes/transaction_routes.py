from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models.transaction import Transaction
from schemas.transaction_schema import TransactionCreate

router = APIRouter()

# ✅ DB function
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ✅ ADD ROLE FUNCTION HERE 👇
def check_role(required_role: str, role: str):
    roles = ["viewer", "analyst", "admin"]

    if role not in roles:
        raise HTTPException(status_code=400, detail="Invalid role")

    if roles.index(role) < roles.index(required_role):
        raise HTTPException(status_code=403, detail="Not allowed")

# ✅ Then your APIs below 👇
@router.post("/transactions")
def create_transaction(
    data: TransactionCreate,
    db: Session = Depends(get_db),
    role: str = Header(...)
):
    check_role("admin", role)

    transaction = Transaction(**data.dict())
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction

@router.get("/summary")
def get_summary(db: Session = Depends(get_db)):
    transactions = db.query(Transaction).all()

    total_income = sum(t.amount for t in transactions if t.type == "income")
    total_expense = sum(t.amount for t in transactions if t.type == "expense")

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": total_income - total_expense
    }