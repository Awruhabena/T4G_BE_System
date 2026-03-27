from models.students_models import Students
from utils.connection import db_session

class StudentsServices:
    def __init__(self, session = db_session):
        self.session = session

    def create_students(self, firstname, lastname, age, email):
        new_student = Students(first_name = firstname,last_name = lastname, age = age , email = email )
        self.session.add(new_student)
        self.session.commit()
        return new_student
    
    def get_all_students(self):
        all_students = self.session.query(Students).all()
        for student in all_students:
           return f"First name : {student.first_name} , Last name : {student.last_name} , Age : {student.age}, Email : {student.email}"


    def get_one_student(self, student_id):
        found_student = self.session.query(Students).filter_by(id = student_id).first()
        if found_student:
            return f"First name : {found_student.first_name} , Last name : {found_student.last_name} , Age : {found_student.age}, Email : {found_student.email}"


    def update_student (self,student_id, first_name = None, last_name = None, age = None,email = None, ):
        found_student  = self.get_one_student(student_id)
        if not found_student:
            print("Student was not found")
        if found_student:
            found_student.first_name = first_name
        if found_student:
            found_student.last_name = last_name
        if found_student:
            found_student.age = age
        if found_student:
            found_student.email = email
        self.session.commit()
        return found_student
    
    def delete_student (self,student_id):
      found_student  = self.get_one_student(student_id)
      if found_student:
          self.session.delete(found_student)
          self.session.commit()

    