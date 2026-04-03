import enum

class RoleEnum(str, enum.Enum):
    VIEWER = "Viewer"
    ANALYST = "Analyst"
    ADMIN = "Admin"

class TransactionTypeEnum(str, enum.Enum):
    INCOME = "Income"
    EXPENSE = "Expense"