from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import SweetModel


def _get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class Sweet:
    def __init__(self, id: int, name: str, category: str, price: float, quantity: int):
        self.id = id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity


def add_sweet(name: str, category: str, price: float, quantity: int):
    db: Session = next(_get_db())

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


def list_sweets():
    db: Session = next(_get_db())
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
