from database import expenses_collection, idempotency_collection
from models import expense_document
from datetime import datetime
from typing import Optional


async def create_expense(expense_data, idempotency_key: str):
    existing = await idempotency_collection.find_one(
        {"idempotency_key": idempotency_key}
    )
    if existing:
        return await expenses_collection.find_one(
            {"_id": existing["expense_id"]}
        )

    doc = expense_document(
        amount=expense_data.amount,
        category=expense_data.category,
        description=expense_data.description,
        date=datetime.combine(expense_data.date, datetime.min.time()),
    )

    await expenses_collection.insert_one(doc)

    await idempotency_collection.insert_one(
        {
            "idempotency_key": idempotency_key,
            "expense_id": doc["_id"],
            "created_at": datetime.utcnow(),
        }
    )

    return doc


async def get_expenses(category: Optional[str], sort: Optional[str]):
    query = {}
    if category:
        query["category"] = category

    cursor = expenses_collection.find(query)

    if sort == "date_desc":
        cursor = cursor.sort("date", -1)

    return await cursor.to_list(length=1000)
