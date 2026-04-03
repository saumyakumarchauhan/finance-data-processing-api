from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from core.database import get_db
from models.record import FinancialRecord
from models.enums import TransactionTypeEnum
from schemas.dashboard import DashboardSummaryResponse, CategoryTotalsResponse, CategoryTotal
from api.deps import require_analyst # Viewers cannot see these insights!

router = APIRouter(prefix="/dashboard", tags=["Dashboard Insights"])

@router.get("/summary", response_model=DashboardSummaryResponse)
def get_dashboard_summary(
    db: Session = Depends(get_db),
    current_user = Depends(require_analyst)
):
    """Get total income, total expenses, and net balance."""
    
    # Calculate Total Income directly in the database
    total_income = db.query(func.sum(FinancialRecord.amount)).filter(
        FinancialRecord.transaction_type == TransactionTypeEnum.INCOME,
        FinancialRecord.is_deleted == False
    ).scalar() or 0.0

    # Calculate Total Expenses directly in the database
    total_expenses = db.query(func.sum(FinancialRecord.amount)).filter(
        FinancialRecord.transaction_type == TransactionTypeEnum.EXPENSE,
        FinancialRecord.is_deleted == False
    ).scalar() or 0.0

    net_balance = total_income - total_expenses

    return DashboardSummaryResponse(
        total_income=total_income,
        total_expenses=total_expenses,
        net_balance=net_balance
    )

@router.get("/category-totals", response_model=CategoryTotalsResponse)
def get_category_totals(
    transaction_type: TransactionTypeEnum = TransactionTypeEnum.EXPENSE,
    db: Session = Depends(get_db),
    current_user = Depends(require_analyst)
):
    """Get spending or income grouped by category."""
    
    results = db.query(
        FinancialRecord.category, 
        func.sum(FinancialRecord.amount).label("total")
    ).filter(
        FinancialRecord.transaction_type == transaction_type,
        FinancialRecord.is_deleted == False
    ).group_by(
        FinancialRecord.category
    ).all()

    categories_list = [CategoryTotal(category=r.category, total=r.total) for r in results]

    return CategoryTotalsResponse(
        transaction_type=transaction_type,
        categories=categories_list
    )