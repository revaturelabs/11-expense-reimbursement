from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId
from pymongo import ReturnDocument


class ExpenseDAO:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db.expenses

    async def create(self, data: dict) -> dict:
        result = await self.collection.insert_one(data)
        data["_id"] = result.inserted_id
        return data

    async def find_by_id(self, expense_id: str) -> dict | None:
        return await self.collection.find_one({"_id": ObjectId(expense_id)})

    async def find_by_expense_id(self, expense_id: str) -> dict | None:
        return await self.collection.find_one({"expense_id": expense_id})

    async def update(self, expense_id: str, version: int, data: dict) -> dict | None:
        return await self.collection.find_one_and_update(
            {"_id": ObjectId(expense_id), "version": version},
            {"$set": data, "$inc": {"version": 1}},
            return_document=ReturnDocument.AFTER,
        )

    async def find_many(self, filter_dict: dict, skip: int, limit: int) -> list[dict]:
        cursor = (
            self.collection.find(filter_dict)
            .sort("created_at", -1)
            .skip(skip)
            .limit(limit)
        )
        return await cursor.to_list(length=limit)

    async def count(self, filter_dict: dict) -> int:
        return await self.collection.count_documents(filter_dict)

    async def find_by_expense_id_exists(self, expense_id: str) -> bool:
        doc = await self.collection.find_one(
            {"expense_id": expense_id}, {"_id": 1}
        )
        return doc is not None
