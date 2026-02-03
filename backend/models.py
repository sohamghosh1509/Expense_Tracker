from datetime import datetime
from uuid import uuid4
from bson.decimal128 import Decimal128
from decimal import Decimal

def expense_document(
    amount: Decimal,
    category: str,
    description: str,
    date: datetime,
):
    return {
        "_id": str(uuid4()),
        "amount": Decimal128(amount),
        "category": category,
        "description": description,
        "date": date,
        "created_at": datetime.utcnow(),
    }