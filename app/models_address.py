from app.database import Base
from sqlalchemy import Column, BigInteger, String

class Address(Base):
    __tablename__ = "Address"

    id = Column(BigInteger, primary_key=True, index=True)
    address_details = Column("addressDetails", String(45), nullable=True)
    city = Column("city", String(45), nullable=True)
    state = Column("state", String(45), nullable=True)

    def __repr__(self):
        return f"<Address(id={{self.id}}, city={{self.city}})>"