from fastapi import FastAPI
from core.database import engine, Base
from core.config import settings

# Import models so SQLAlchemy knows to build the tables
from models import user, record 

# Import API routers
from api import auth, users, records, dashboard

# Create the database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Backend assignment for managing financial records and access control.",
    version=settings.VERSION,
)

# Include Routers
app.include_router(auth.router, prefix=settings.API_V1_STR)
app.include_router(users.router, prefix=settings.API_V1_STR)
app.include_router(records.router, prefix=settings.API_V1_STR)
app.include_router(dashboard.router, prefix=settings.API_V1_STR) # <-- Added this line

@app.get("/")
def health_check():
    return {"status": "ok", "message": "Finance Backend is running!"}