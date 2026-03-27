from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship 
from models.base import Base
from utils.uuid_generator import generate_uuid

class Laptop(Base):
    __tablename__ = "Laptop"
    id = Column(String(60), primary_key = True, default = generate_uuid())
    laptop_name = Column(String(60), nullable = False)
    cpu = Column(String(30), nullable = False)
    version =Column(Integer(), nullable = False)
    student_id = Column(String(60), ForeignKey('Students.id'), nullable = False)

    students = relationship("Students", back_populates = "laptops")