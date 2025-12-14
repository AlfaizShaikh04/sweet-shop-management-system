from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models import SweetModel, Base
from dataclasses import dataclass
from app.auth.jwt import create_access_token


@dataclass
class Sweet:
    id: int
    name: str
    category: str
    price: float
    quantity: int


def _reset_sweets():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def add_sweet(name: str, category: str, price: float, quantity: int):
    db = SessionLocal()
    try:
        sweet = SweetModel(
            name=name,
            category=category,
            price=price,
            quantity=quantity
        )
        db.add(sweet)
        db.commit()
        db.refresh(sweet)

        return Sweet(
            id=sweet.id,
            name=sweet.name,
            category=sweet.category,
            price=sweet.price,
            quantity=sweet.quantity
        )
    finally:
        db.close()


def list_sweets():
    db = SessionLocal()
    try:
        sweets = db.query(SweetModel).all()
        return [
            Sweet(
                id=s.id,
                name=s.name,
                category=s.category,
                price=s.price,
                quantity=s.quantity
            )
            for s in sweets
        ]
    finally:
        db.close()


def purchase_sweet(sweet_id: int):
    db = SessionLocal()
    try:
        sweet = db.query(SweetModel).filter(SweetModel.id == sweet_id).first()

        if not sweet:
            raise ValueError("Sweet not found")

        if sweet.quantity <= 0:
            raise ValueError("Sweet out of stock")

        sweet.quantity -= 1
        db.commit()
        db.refresh(sweet)

        return Sweet(
            id=sweet.id,
            name=sweet.name,
            category=sweet.category,
            price=sweet.price,
            quantity=sweet.quantity
        )
    finally:
        db.close()


def search_sweets(
    name: str | None = None,
    category: str | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
):
    db = SessionLocal()
    try:
        query = db.query(SweetModel)

        if name:
            query = query.filter(SweetModel.name.ilike(f"%{name}%"))
        if category:
            query = query.filter(SweetModel.category.ilike(f"%{category}%"))
        if min_price is not None:
            query = query.filter(SweetModel.price >= min_price)
        if max_price is not None:
            query = query.filter(SweetModel.price <= max_price)

        sweets = query.all()

        return [
            Sweet(
                id=s.id,
                name=s.name,
                category=s.category,
                price=s.price,
                quantity=s.quantity
            )
            for s in sweets
        ]
    finally:
        db.close()

def login_user(email: str, password: str):
    db = SessionLocal()
    try:
        user = db.query(UserModel).filter(UserModel.email == email).first()

        if not user:
            raise ValueError("Invalid credentials")

        if not pwd_context.verify(password, user.password_hash):
            raise ValueError("Invalid credentials")

        token = create_access_token(
            data={
                "sub": user.email,
                "role": user.role
            }
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }
    finally:
        db.close()
