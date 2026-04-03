from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional
from models.enums import TransactionTypeEnum

class RecordCreate(BaseModel):
    amount: float
    transaction_type: TransactionTypeEnum
    category: str
    notes: Optional[str] = None

class RecordResponse(RecordCreate):
    id: str
    date: datetime
    owner_id: str

    model_config = ConfigDict(from_attributes=True)