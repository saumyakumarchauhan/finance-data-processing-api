import uuid
from datetime import datetime
from sqlalchemy import String, Float, DateTime, ForeignKey, Enum, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from core.database import Base
from models.enums import TransactionTypeEnum

class FinancialRecord(Base):
    __tablename__ = "financial_records"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    amount: Mapped[float] = mapped_column(Float, nullable=False)
    transaction_type: Mapped[TransactionTypeEnum] = mapped_column(nullable=False)
    category: Mapped[str] = mapped_column(String, index=True, nullable=False)
    date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    notes: Mapped[str] = mapped_column(String, nullable=True)
    
    # Soft delete field
    is_deleted: Mapped[bool] = mapped_column(Boolean, default=False)

    # Foreign Key linking to User
    owner_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False)
    
    # Establish relationship to user
    owner: Mapped["User"] = relationship(back_populates="records")