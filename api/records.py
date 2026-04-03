from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from core.database import get_db
from models.record import FinancialRecord
from models.enums import TransactionTypeEnum
from schemas.record import RecordCreate, RecordResponse
from api.deps import require_admin, require_viewer

router = APIRouter(prefix="/records", tags=["Financial Records"])

@router.post("/", response_model=RecordResponse, status_code=status.HTTP_201_CREATED)
def create_record(
    record_in: RecordCreate,
    db: Session = Depends(get_db),
    current_user = Depends(require_admin) # Only Admins can create records
):
    """Create a new financial record. Admin only."""
    db_record = FinancialRecord(
        **record_in.model_dump(),
        owner_id=current_user.id
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

@router.get("/", response_model=List[RecordResponse])
def get_records(
    skip: int = Query(0, ge=0, description="Pagination offset"),
    limit: int = Query(100, ge=1, le=100, description="Pagination limit"),
    transaction_type: Optional[TransactionTypeEnum] = Query(None, description="Filter by Income or Expense"),
    category: Optional[str] = Query(None, description="Filter by category (e.g., Salary, Food)"),
    db: Session = Depends(get_db),
    current_user = Depends(require_viewer) # Viewers, Analysts, and Admins can all view
):
    """Retrieve financial records with optional filtering and pagination."""
    # Always filter out soft-deleted records!
    query = db.query(FinancialRecord).filter(FinancialRecord.is_deleted == False)
    
    if transaction_type:
        query = query.filter(FinancialRecord.transaction_type == transaction_type)
    if category:
        query = query.filter(FinancialRecord.category == category)
        
    records = query.offset(skip).limit(limit).all()
    return records

@router.put("/{record_id}", response_model=RecordResponse)
def update_record(
    record_id: str,
    record_in: RecordCreate,
    db: Session = Depends(get_db),
    current_user = Depends(require_admin) # Only Admins can update
):
    """Update an existing financial record. Admin only."""
    db_record = db.query(FinancialRecord).filter(
        FinancialRecord.id == record_id, 
        FinancialRecord.is_deleted == False
    ).first()
    
    if not db_record:
        raise HTTPException(status_code=404, detail="Record not found")
        
    for var, value in record_in.model_dump().items():
        setattr(db_record, var, value)
        
    db.commit()
    db.refresh(db_record)
    return db_record

@router.delete("/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_record(
    record_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(require_admin) # Only Admins can delete
):
    """Soft delete a financial record. Admin only."""
    db_record = db.query(FinancialRecord).filter(
        FinancialRecord.id == record_id, 
        FinancialRecord.is_deleted == False
    ).first()
    
    if not db_record:
        raise HTTPException(status_code=404, detail="Record not found")
        
    # We do NOT delete the row. We flip the boolean flag (Soft Delete)
    db_record.is_deleted = True 
    db.commit()
    return None