from sqlalchemy import Column, Integer, String
from app.database.db import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(
        String(20),
        unique=True,
        nullable=False
    )

    full_name = Column(
        String(100),
        nullable=False
    )

    department = Column(String(50))

    status = Column(
        String(20),
        default="Active"
    )