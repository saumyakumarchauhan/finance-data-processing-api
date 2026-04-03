from pydantic import BaseModel
from typing import List

class DashboardSummaryResponse(BaseModel):
    total_income: float
    total_expenses: float
    net_balance: float

class CategoryTotal(BaseModel):
    category: str
    total: float

class CategoryTotalsResponse(BaseModel):
    transaction_type: str
    categories: List[CategoryTotal]