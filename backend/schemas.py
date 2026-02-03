from pydantic import BaseModel, Field
from datetime import date, datetime
from typing import Optional
from decimal import Decimal


class ExpenseCreate(BaseModel):
    amount: Decimal = Field(
        ...,
        ge=0,
        description="Enter valid amount in rupees (e.g. 100.50)",
    )
    category: str
    description: Optional[str] = ""
    date: date


class ExpenseResponse(BaseModel):
    id: str
    amount: Decimal
    category: str
    description: str
    date: date
    created_at: datetime