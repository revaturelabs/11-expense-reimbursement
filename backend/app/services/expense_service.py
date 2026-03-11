from app.dao.expense_dao import ExpenseDAO
from app.exceptions import (
    ResourceNotFoundException,
    ConflictException,
    ValidationException,
    ForbiddenException,
)
from app.models.domain.expense import VALID_STATUS_TRANSITIONS
from app.utils.id_generator import generate_expense_id
from app.utils.date_utils import utc_now
from app.logger import get_logger

logger = get_logger(__name__)


class ExpenseService:
    def __init__(self, dao: ExpenseDAO):
        self.dao = dao

    async def create_expense(self, data: dict, user: dict) -> dict:
        logger.info(f"Creating expense | user={user['_id']} title={data['title']}")
        expense_id = generate_expense_id()
        while await self.dao.find_by_expense_id_exists(expense_id):
            expense_id = generate_expense_id()

        now = utc_now()
        expense_doc = {
            "expense_id": expense_id,
            "title": data["title"],
            "category": data["category"],
            "amount": data["amount"],
            "currency": data.get("currency", "INR"),
            "description": data["description"],
            "receipt_number": data.get("receipt_number"),
            "expense_date": data["expense_date"],
            "status": "pending",
            "created_by": user["_id"],
            "created_by_name": user.get("name", ""),
            "version": 1,
            "created_at": now,
            "updated_at": now,
        }
        result = await self.dao.create(expense_doc)
        logger.info(f"Expense created | expense_id={expense_id}")
        return self._serialize(result)

    async def get_expense(self, expense_obj_id: str) -> dict:
        logger.info(f"Fetching expense | id={expense_obj_id}")
        expense = await self.dao.find_by_id(expense_obj_id)
        if not expense:
            logger.warning(f"Expense not found | id={expense_obj_id}")
            raise ResourceNotFoundException("Expense", expense_obj_id)
        return self._serialize(expense)

    async def list_expenses(
        self,
        page: int,
        limit: int,
        user: dict,
        status: str | None = None,
        category: str | None = None,
        date_from: str | None = None,
        date_to: str | None = None,
        search: str | None = None,
    ) -> tuple[list[dict], int]:
        logger.info(f"Listing expenses | page={page} limit={limit} status={status}")
        filter_dict: dict = {}

        # Employees can only see their own expenses; manager/admin see all
        if user.get("role") == "employee":
            filter_dict["created_by"] = user["_id"]

        if status:
            filter_dict["status"] = status
        if category:
            filter_dict["category"] = category
        if date_from or date_to:
            date_filter = {}
            if date_from:
                date_filter["$gte"] = date_from
            if date_to:
                date_filter["$lte"] = date_to
            if date_filter:
                filter_dict["expense_date"] = date_filter
        if search:
            filter_dict["$or"] = [
                {"title": {"$regex": search, "$options": "i"}},
                {"expense_id": {"$regex": search, "$options": "i"}},
                {"description": {"$regex": search, "$options": "i"}},
            ]

        skip = (page - 1) * limit
        expenses = await self.dao.find_many(filter_dict, skip, limit)
        total = await self.dao.count(filter_dict)
        return [self._serialize(e) for e in expenses], total

    async def update_expense(self, expense_obj_id: str, data: dict, user: dict) -> dict:
        logger.info(f"Updating expense | id={expense_obj_id} user={user['_id']}")
        version = data.pop("version")
        existing = await self.dao.find_by_id(expense_obj_id)
        if not existing:
            logger.warning(f"Expense not found for update | id={expense_obj_id}")
            raise ResourceNotFoundException("Expense", expense_obj_id)

        if "status" in data and data["status"]:
            current_status = existing["status"]
            new_status = data["status"]
            allowed = VALID_STATUS_TRANSITIONS.get(current_status, [])
            if new_status not in allowed:
                msg = f"Cannot transition from '{current_status}' to '{new_status}'"
                logger.warning(f"Invalid status transition | {msg}")
                raise ValidationException(msg)

        if "amount" in data and data["amount"] is not None:
            if data["amount"] <= 0:
                raise ValidationException("Amount must be greater than 0")

        update_data = {k: v for k, v in data.items() if v is not None}
        update_data["updated_at"] = utc_now()

        result = await self.dao.update(expense_obj_id, version, update_data)
        if not result:
            logger.warning(f"Concurrent edit conflict | id={expense_obj_id}")
            raise ConflictException(
                "Record was modified by another user. Please refresh and try again."
            )
        logger.info(f"Expense updated | id={expense_obj_id}")
        return self._serialize(result)

    @staticmethod
    def _serialize(doc: dict) -> dict:
        doc["_id"] = str(doc["_id"])
        if doc.get("created_at"):
            doc["created_at"] = doc["created_at"].isoformat()
        if doc.get("updated_at"):
            doc["updated_at"] = doc["updated_at"].isoformat()
        return doc
