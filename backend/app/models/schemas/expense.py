from pydantic import BaseModel, Field
from typing import Optional


class ExpenseCreateSchema(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    category: str = Field(
        ...,
        pattern="^(travel|meals|accommodation|office_supplies|client_entertainment|training|other)$",
    )
    amount: float = Field(..., gt=0)
    currency: str = Field(default="INR", max_length=10)
    description: str = Field(..., min_length=1, max_length=2000)
    receipt_number: Optional[str] = Field(None, max_length=100)
    expense_date: str = Field(..., min_length=1)


class ExpenseUpdateSchema(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    category: Optional[str] = Field(
        None,
        pattern="^(travel|meals|accommodation|office_supplies|client_entertainment|training|other)$",
    )
    amount: Optional[float] = Field(None, gt=0)
    currency: Optional[str] = Field(None, max_length=10)
    description: Optional[str] = Field(None, min_length=1, max_length=2000)
    receipt_number: Optional[str] = Field(None, max_length=100)
    expense_date: Optional[str] = None
    status: Optional[str] = Field(
        None, pattern="^(pending|approved|rejected|paid)$"
    )
    version: int


class ExpenseListParams(BaseModel):
    page: int = Field(1, ge=1)
    limit: int = Field(10, ge=1, le=100)
    status: Optional[str] = None
    category: Optional[str] = None
    date_from: Optional[str] = None
    date_to: Optional[str] = None
    search: Optional[str] = None
