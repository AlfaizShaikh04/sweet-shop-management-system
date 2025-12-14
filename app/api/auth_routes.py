from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.auth.service import register_user, login_user

router = APIRouter()


class RegisterRequest(BaseModel):
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/register")
def register(data: RegisterRequest):
    try:
        user = register_user(data.email, data.password)
        return {"message": "User registered successfully"}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login")
def login(data: LoginRequest):
    try:
        return login_user(data.email, data.password)
    except ValueError:
        raise HTTPException(status_code=401, detail="Invalid credentials")
