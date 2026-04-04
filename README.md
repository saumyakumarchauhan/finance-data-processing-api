# Finance Data Processing API

A robust backend service for managing financial records and user roles, built as an assessment for backend engineering capabilities.
## The Api is Live at : [https://finance-data-processing-api.onrender.com/](https://finance-data-processing-api.onrender.com/)
## 🚀 Tech Stack
* **Framework:** FastAPI (Python)
* **Database:** SQLite (for zero-configuration review)
* **ORM:** SQLAlchemy 2.0
* **Validation:** Pydantic
* **Security:** JWT (JSON Web Tokens) & Passlib (Bcrypt)

## 🏗️ Architecture & Separation of Concerns
The project follows a clean, modular architecture:
* `api/`: Route controllers separated by domain (`auth.py`, `users.py`, `records.py`, `dashboard.py`).
* `core/`: Application configuration, database connection, and security utilities.
* `models/`: SQLAlchemy declarative models defining the database schema.
* `schemas/`: Pydantic models for strict input validation and response serialization.
* `api/deps.py`: Reusable dependency injection for database sessions and Role-Based Access Control (RBAC).

## ✨ Key Features & Implementation Details

1. **Role-Based Access Control (RBAC)**
   * Implemented using FastAPI Dependency Injection (`RoleChecker`).
   * Roles: `Admin` (Full access), `Analyst` (View records & dashboard), `Viewer` (View records only).
   * Unauthorized access returns strict `403 Forbidden` responses.

2. **Financial Records Management**
   * Full CRUD capabilities with pagination (`skip`/`limit`) and dynamic filtering (`category`, `transaction_type`).
   * **Soft Deletes:** Records are never permanently removed from the database (`is_deleted` flag) to maintain financial audit integrity.

3. **Dashboard Aggregations**
   * Computes Total Income, Total Expenses, and Net Balance.
   * Calculations are offloaded to the database engine using `sqlalchemy.func.sum` rather than in-memory Python calculations, ensuring high performance at scale.

4. **Security & Validation**
   * Passwords are hashed using `bcrypt` before storage.
   * Endpoints are protected via OAuth2 Bearer Tokens.
   * Pydantic enforces strict payload validation, returning detailed `422 Unprocessable Entity` errors for malformed requests.

## 🛠️ Local Setup Instructions

This project uses SQLite to ensure a frictionless review process. No external database installation is required.

1. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the server:**
   ```bash
   uvicorn main:app --reload
   ```

## 📖 API Documentation & Testing

FastAPI automatically generates interactive Swagger documentation.

Once the server is running, navigate to:
👉 http://127.0.0.1:8000/docs

### Quick Test Guide:
- Use `POST /api/v1/auth/register` to create a user with the role "Admin".
- Click the green **Authorize** padlock at the top right of the Swagger UI and log in.
- You now have access to all secure endpoints!

## 🤔 Assumptions Made

- **Database Choice:** Chose SQLite to provide a "plug-and-play" experience for the evaluator. The SQLAlchemy ORM allows this to be swapped to PostgreSQL with a single line change in `core/config.py`.
- **Dashboard Access:** Assumed that basic Viewers should only see raw individual records, while aggregated business insights (the dashboard) are restricted to Analysts and Admins.
- **Soft Deletes:** Assumed financial data should be immutable. Deleting a record hides it from API responses but preserves it in the database.
