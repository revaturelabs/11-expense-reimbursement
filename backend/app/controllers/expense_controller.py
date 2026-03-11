from motor.motor_asyncio import AsyncIOMotorDatabase
from app.services.expense_service import ExpenseService
from app.dao.expense_dao import ExpenseDAO
from app.models.schemas.expense import ExpenseCreateSchema, ExpenseUpdateSchema, ExpenseListParams
from app.utils.response_utils import success_response, paginated_response
from app.logger import get_logger

logger = get_logger(__name__)


class ExpenseController:
    def __init__(self, db: AsyncIOMotorDatabase):
        dao = ExpenseDAO(db)
        self.service = ExpenseService(dao)

    async def create_expense(self, data: ExpenseCreateSchema, user: dict) -> dict:
        logger.info(f"Controller: create_expense | user={user['_id']}")
        expense = await self.service.create_expense(data.model_dump(), user)
        return success_response(expense, "Expense claim created successfully")

    async def get_expense(self, expense_id: str, user: dict) -> dict:
        logger.info(f"Controller: get_expense | id={expense_id} user={user['_id']}")
        expense = await self.service.get_expense(expense_id)
        return success_response(expense)

    async def list_expenses(self, params: ExpenseListParams, user: dict) -> dict:
        logger.info(f"Controller: list_expenses | user={user['_id']} page={params.page}")
        expenses, total = await self.service.list_expenses(
            page=params.page,
            limit=params.limit,
            user=user,
            status=params.status,
            category=params.category,
            date_from=params.date_from,
            date_to=params.date_to,
            search=params.search,
        )
        return paginated_response(expenses, total, params.page, params.limit)

    async def update_expense(
        self, expense_id: str, data: ExpenseUpdateSchema, user: dict
    ) -> dict:
        logger.info(f"Controller: update_expense | id={expense_id} user={user['_id']}")
        expense = await self.service.update_expense(expense_id, data.model_dump(), user)
        return success_response(expense, "Expense claim updated successfully")
