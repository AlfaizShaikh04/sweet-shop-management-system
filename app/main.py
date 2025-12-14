from fastapi import FastAPI
from app.api.auth_routes import router as auth_router
from app.api.sweet_routes import router as sweet_router

app = FastAPI(title="Sweet Shop Management System")

app.include_router(auth_router, prefix="/api/auth", tags=["Auth"])
app.include_router(sweet_router, prefix="/api/sweets", tags=["Sweets"])
