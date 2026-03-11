from fastapi import APIRouter, Depends, HTTPException, Query
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional
from app.database import get_db
from app.utils.auth import get_current_user
from app.controllers.expense_controller import ExpenseController
from app.models.schemas.expense import ExpenseCreateSchema, ExpenseUpdateSchema, ExpenseListParams

router = APIRouter(prefix="/expenses", tags=["Expenses"])


@router.post("")
async def create_expense(
    body: ExpenseCreateSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = ExpenseController(db)
    return await controller.create_expense(body, current_user)


@router.get("")
async def list_expenses(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    status: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    date_from: Optional[str] = Query(None),
    date_to: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    params = ExpenseListParams(
        page=page,
        limit=limit,
        status=status,
        category=category,
        date_from=date_from,
        date_to=date_to,
        search=search,
    )
    controller = ExpenseController(db)
    return await controller.list_expenses(params, current_user)


@router.get("/{expense_id}")
async def get_expense(
    expense_id: str,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = ExpenseController(db)
    return await controller.get_expense(expense_id, current_user)


@router.put("/{expense_id}")
async def update_expense(
    expense_id: str,
    body: ExpenseUpdateSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = ExpenseController(db)
    return await controller.update_expense(expense_id, body, current_user)


# --- UC-03 Stub: Approve/Reject Expense ---
@router.post("/{expense_id}/approve")
async def approve_expense(expense_id: str):
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )


@router.post("/{expense_id}/reject")
async def reject_expense(expense_id: str):
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )


# --- UC-04 Stub: Reimbursement Summary Report ---
@router.get("/reports/summary")
async def reimbursement_summary():
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )
