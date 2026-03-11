import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import bcrypt
from datetime import datetime, timezone


MONGO_URI = "mongodb://localhost:27017"
MONGO_DB_NAME = "expense_reimbursement_db"

USERS = [
    {
        "name": "Admin User",
        "email": "admin@test.com",
        "password": "Admin@123",
        "role": "admin",
    },
    {
        "name": "Finance Manager",
        "email": "manager@test.com",
        "password": "Manager@123",
        "role": "manager",
    },
    {
        "name": "John Employee",
        "email": "user@test.com",
        "password": "User@123",
        "role": "employee",
    },
]


async def seed():
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[MONGO_DB_NAME]

    # Seed users
    user_ids = {}
    for user_data in USERS:
        existing = await db.users.find_one({"email": user_data["email"]})
        if existing:
            print(f"  User '{user_data['email']}' already exists, skipping.")
            user_ids[user_data["role"]] = str(existing["_id"])
            continue
        now = datetime.now(timezone.utc)
        doc = {
            "name": user_data["name"],
            "email": user_data["email"],
            "password": bcrypt.hashpw(user_data["password"].encode("utf-8"), bcrypt.gensalt(rounds=12)).decode("utf-8"),
            "role": user_data["role"],
            "created_at": now,
            "updated_at": now,
        }
        result = await db.users.insert_one(doc)
        user_ids[user_data["role"]] = str(result.inserted_id)
        print(f"  Created user: {user_data['email']} / {user_data['password']}")

    # Seed expenses
    expenses = [
        {
            "expense_id": "EXP-20260301-0001",
            "title": "Flight to Mumbai for client meeting",
            "category": "travel",
            "amount": 12500.00,
            "currency": "INR",
            "description": "Round trip flight tickets for client presentation on March 5th.",
            "receipt_number": "RCP-FL-001",
            "expense_date": "2026-03-01",
            "status": "pending",
            "created_by": user_ids.get("employee", ""),
            "created_by_name": "John Employee",
            "version": 1,
        },
        {
            "expense_id": "EXP-20260301-0002",
            "title": "Team lunch with client delegates",
            "category": "client_entertainment",
            "amount": 4800.00,
            "currency": "INR",
            "description": "Lunch meeting at Taj Hotel with 4 client delegates and 3 team members.",
            "receipt_number": "RCP-ML-002",
            "expense_date": "2026-03-01",
            "status": "approved",
            "created_by": user_ids.get("employee", ""),
            "created_by_name": "John Employee",
            "version": 2,
        },
        {
            "expense_id": "EXP-20260302-0001",
            "title": "Hotel stay for 2-day training workshop",
            "category": "accommodation",
            "amount": 8200.00,
            "currency": "INR",
            "description": "Two night stay at Hyatt for mandatory compliance training workshop.",
            "receipt_number": "RCP-HT-003",
            "expense_date": "2026-03-02",
            "status": "paid",
            "created_by": user_ids.get("manager", ""),
            "created_by_name": "Finance Manager",
            "version": 3,
        },
        {
            "expense_id": "EXP-20260302-0002",
            "title": "Office stationery supplies for Q1",
            "category": "office_supplies",
            "amount": 1500.00,
            "currency": "INR",
            "description": "Printer cartridges, A4 paper, and pens for the finance department.",
            "receipt_number": "RCP-OS-004",
            "expense_date": "2026-03-02",
            "status": "rejected",
            "created_by": user_ids.get("employee", ""),
            "created_by_name": "John Employee",
            "version": 2,
        },
        {
            "expense_id": "EXP-20260303-0001",
            "title": "AWS Certification training course",
            "category": "training",
            "amount": 25000.00,
            "currency": "INR",
            "description": "Online AWS Solutions Architect certification preparation course.",
            "receipt_number": "RCP-TR-005",
            "expense_date": "2026-03-03",
            "status": "pending",
            "created_by": user_ids.get("employee", ""),
            "created_by_name": "John Employee",
            "version": 1,
        },
    ]

    for expense in expenses:
        existing = await db.expenses.find_one(
            {"expense_id": expense["expense_id"]}
        )
        if existing:
            print(f"  Expense '{expense['expense_id']}' already exists, skipping.")
            continue
        now = datetime.now(timezone.utc)
        expense["created_at"] = now
        expense["updated_at"] = now
        await db.expenses.insert_one(expense)
        print(f"  Created expense: {expense['expense_id']} — {expense['title']}")

    print("\n--- Seed Summary ---")
    print(f"Users: {await db.users.count_documents({})}")
    print(f"Expenses: {await db.expenses.count_documents({})}")
    print("Seed completed successfully.")

    client.close()


if __name__ == "__main__":
    asyncio.run(seed())
