import uuid
from sqlalchemy import String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from core.database import Base
from models.enums import RoleEnum

class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    username: Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    email: Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String, nullable=False)
    role: Mapped[RoleEnum] = mapped_column(default=RoleEnum.VIEWER, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Establish relationship to financial records
    records: Mapped[list["FinancialRecord"]] = relationship(back_populates="owner")