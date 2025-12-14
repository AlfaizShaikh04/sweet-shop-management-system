from sqlalchemy import Column, Integer, String, Float
from app.database import Base


class SweetModel(Base):
    __tablename__ = "sweets"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)

role = Column(String, default="user")
