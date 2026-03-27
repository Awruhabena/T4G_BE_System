from sqlalchemy import Column, Integer, String 
from sqlalchemy.orm import relationship
from models.base import Base
from utils.uuid_generator import generate_uuid

from models.laptops_models import Laptop

class Students(Base):
    __tablename__ = "Students" #Table name
    id = Column(String(60), primary_key = True, default = generate_uuid())
    first_name = Column(String(50), nullable = False)
    last_name = Column(String(50), nullable = False)
    age = Column(Integer(), nullable = False)
    email = Column(String(50), unique = True)

    laptops = relationship("Laptop" , back_populates = "students") 
    # Back_populates ensures that if student is deleted or updated the chages must sync to laptop


