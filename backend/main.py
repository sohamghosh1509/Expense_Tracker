from fastapi import FastAPI, Header, HTTPException
from typing import Optional, List
from schemas import ExpenseCreate, ExpenseResponse
from crud import create_expense, get_expenses
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Expense Tracker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/expenses", response_model=ExpenseResponse)
async def create_expense_endpoint(
    expense: ExpenseCreate,
    idempotency_key: Optional[str] = Header(None),
):
    if not idempotency_key:
        raise HTTPException(
            status_code=400,
            detail="Idempotency-Key header is required",
        )

    doc = await create_expense(expense, idempotency_key)

    return {
        "id": doc["_id"],
        "amount": doc["amount"].to_decimal(),
        "category": doc["category"],
        "description": doc["description"],
        "date": doc["date"].date(),
        "created_at": doc["created_at"],
    }


@app.get("/expenses", response_model=List[ExpenseResponse])
async def list_expenses(
    category: Optional[str] = None,
    sort: Optional[str] = None,
):
    docs = await get_expenses(category, sort)

    return [
        {
            "id": d["_id"],
            "amount": d["amount"].to_decimal(),
            "category": d["category"],
            "description": d["description"],
            "date": d["date"].date(),
            "created_at": d["created_at"],
        }
        for d in docs
    ]
