from sqlalchemy import create_engine, Column, String , Text, ForeignKey , Integer
#To create a session
from sqlalchemy.orm import sessionmaker,declarative_base, relationship
from uuid import uuid4
from dotenv import load_dotenv # Grabs everything from .env 
import os # Grabs exactly what is needed

load_dotenv()
connection_str = os.environ.get("DATABASE_URL")
engine = create_engine(connection_str , pool_pre_ping = True)

try:
    with engine.connect() as connection:
        print("Connection was successful")
        connection.close()
except Exception as e:
    print(f"Failed to connect: {e}")

#DATA BASE OPERATIONS
'''
Session: Equivalent to initializes git
'''
# Creating a session
session = sessionmaker(bind = engine)

db_session = session()

# A module in sql alchemy maps to a table
# this is the foundation of all database modules and allows to define tables and their relationships
# Columns are horizontal while Rows are vetical

Base = declarative_base()

#ONE TO MANY RELATIONSHIP

def generate_uuid(): #To generate uuid as a string
    return str(uuid4())

class Students(Base):
    __tablename__ = "Students" #Table name
    id = Column(String(60), primary_key = True, default = generate_uuid())
    first_name = Column(String(50), nullable = False)
    last_nmae = Column(String(50), nullable = False)
    age = Column(Integer(), nullable = False)
    email = Column(String(50), unique = True)

    laptops = relationship("Laptop" , back_populates = "Students") 
    # Back_populates ensures that if student is deleted or updated the chages must sync to laptop



class Laptop(Base):
    __tablename__ = "Laptop"
    id = Column(String(60), primary_key = True)
    laptop_name = Column(String(60), nullable = False)
    cpu = Column(String(30), nullable = False)
    version =Column(Integer(), nullable = False)
    student_id = Column(String(60), ForeignKey('Students.id'), nullable = False)

    students = relationship("Students", back_populates = "Laptop")

Base.metadata.create_all(engine)

#.emd are used to keep files on local environment