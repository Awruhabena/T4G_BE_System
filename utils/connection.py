from sqlalchemy import create_engine
#To create a session
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv # Grabs everything from .env 
import os # Grabs exactly what is needed
from models.base import Base
from models.students_models import Students
from models.laptops_models import Laptop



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



#ONE TO MANY RELATIONSHIP
'''
CREATE
Base.metadata.create_all(engine)
hajira = Students(first_name = "Hajira", last_name = "Baffoe", age = 27, email = "hajira@gmail.com")

db_session.add(hajira)
db_session.commit()
print(f"First name : {hajira.first_name} , Last name : {hajira.last_name} , Age : {hajira.age}, Email : {hajira.email}")
 # Creates database if they do not exist
'''
#.env are used to keep files on local environment

#READ
#To read the whole table
'''
all_students = db_session.query(Students).all()
for student  in all_students :# Student is the iterator
    print(f"First name : {student.first_name}")
    print(f"Last name : {student.last_name}")
    print(f"Age : {student.age}")
    print(f"Email : {student.email}")
    print("==============================")
    '''

#To read only one
''''
nadia = db_session.query(Students).filter_by(id = "51d1f5c9-c638-4cb2-9323-15ed4e944e20").first() # .first()provides the first instance
print(f"First name : {nadia.first_name}")
print(f"Last name : {nadia.last_name}")
print(f"Age : {nadia.age}")
print(f"Email : {nadia.email}")
print("==============================")


hajira = db_session.query(Students).filter_by(email = "hajira@gmail.com").first() # .first()provides the first instance
print(f"First name : {hajira.first_name}")
print(f"Last name : {hajira.last_name}")
print(f"Age : {hajira.age}")
print(f"Email : {hajira.email}")
print("==============================")
'''

#UPDATING
'''
student_update = db_session.query(Students).filter_by(id = "6fd2fbad-fec3-4097-9529-3f38e35e75ca").first()
if student_update:
    student_update.age = 21
    db_session.commit()
    print(f"Updated details : {student_update.age}")
else:
    print("Student with id 6fd2fbad-fec3-4097-9529-3f38e35e75ca cannot be found ")
'''

#DELETE
'''
student_delete = db_session.query(Students).filter_by(id = "6fd2fbad-fec3-4097-9529-3f38e35e75ca").first()
if student_delete:
    db_session.delete(student_delete)
    db_session.commit()
    print("Student with id 6fd2fbad-fec3-4097-9529-3f38e35e75ca has been deleted")
else:
    print("Student with id 6fd2fbad-fec3-4097-9529-3f38e35e75ca cannot be found ")
'''

pamela = Students(first_name = "Pamela", last_name = "Carson", age = 25, email = "pamela@email.com")
db_session.add(pamela)
db_session.commit()
pamela_laptop = Laptop(laptop_name = "Dell", cpu = "Intel Core i7", version = "5516")
db_session.add()
db_session.commit()

print(f"Aditional Info: {pamela.id}")
