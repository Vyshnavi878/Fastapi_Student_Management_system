from sqlalchemy import Column, String, Integer
from database import Base

class Student(Base): #Base changes student class into database table.
    __tablename__ = "students"
    id = Column(String(50), primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    course = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
