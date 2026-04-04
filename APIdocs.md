# Finance Data Processing API

A production-ready backend service for managing financial records with secure authentication and Role-Based Access Control.

---

## 🌐 Live Deployment

The API is deployed and ready to use:

- **Base URL:** https://finance-data-processing-api.onrender.com/
- **Swagger UI (Recommended):** https://finance-data-processing-api.onrender.com/docs  

### 🔥 Quick Testing (No Setup Needed)
1. Open the Swagger UI link above.
2. Use `POST /api/v1/auth/register` → create user with role `"Admin"`.
3. Click **Authorize 🔒** → login using credentials.
4. Test all APIs directly in browser.

---

## 🗺️ API Route Reference

### 🔐 Authentication

#### Register User
`POST /api/v1/auth/register`

Request:
```json
{
  "username": "aman_sharma",
  "email": "aman@example.com",
  "password": "strongpassword123",
  "role": "Admin"
}
```

Response:
```json
{
  "id": "uuid",
  "username": "aman_sharma",
  "email": "aman@example.com",
  "role": "Admin",
  "is_active": true
}
```

#### Login
`POST /api/v1/auth/login`

(Form Data)
```
username=aman_sharma
password=strongpassword123
```

Response:
```json
{
  "access_token": "jwt_token_here",
  "token_type": "bearer"
}
```

---

### 👥 Users

#### Get Current User
`GET /api/v1/users/me`

Response:
```json
{
  "id": "uuid",
  "username": "aman_sharma",
  "email": "aman@example.com",
  "role": "Admin",
  "is_active": true
}
```

#### Update Role
`PATCH /api/v1/users/{user_id}/role?new_role=Analyst`

---

### 💰 Financial Records

#### Create Record
`POST /api/v1/records/`

```json
{
  "amount": 45000.0,
  "transaction_type": "Income",
  "category": "Salary",
  "notes": "April salary"
}
```

#### Get Records
`GET /api/v1/records/?transaction_type=Expense&limit=5`

Response:
```json
[
  {
    "amount": 1500.0,
    "transaction_type": "Expense",
    "category": "Groceries",
    "notes": "Weekend shopping",
    "id": "uuid",
    "date": "2026-04-02T09:15:00"
  }
]
```

#### Update Record
`PUT /api/v1/records/{id}`

#### Delete Record (Soft Delete)
`DELETE /api/v1/records/{id}`

---

### 📊 Dashboard

#### Summary
`GET /api/v1/dashboard/summary`

```json
{
  "total_income": 45000.0,
  "total_expenses": 2000.0,
  "net_balance": 43000.0
}
```

#### Category Totals
`GET /api/v1/dashboard/category-totals?transaction_type=Expense`

```json
{
  "transaction_type": "Expense",
  "categories": [
    {
      "category": "Groceries",
      "total": 1500.0
    }
  ]
}
```

---

## 🚀 Tech Stack
- FastAPI
- SQLite
- SQLAlchemy 2.0
- Pydantic
- JWT Auth + Bcrypt

---

## 🏗️ Architecture
- `api/` → routes
- `core/` → config + security
- `models/` → DB models
- `schemas/` → validation

---

## 🔐 Features
- JWT Authentication
- RBAC (Admin / Analyst / Viewer)
- Soft Deletes
- DB-level Aggregations

---

## 🛠️ Local Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

---

## 🤔 Assumptions
- SQLite used for easy evaluation
- Dashboard restricted to Analyst/Admin
- Financial data uses soft delete

---

## ⭐ Final Note
This project is fully deployed and can be tested instantly via Swagger UI without any local setup.
