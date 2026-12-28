from pydantic import BaseModel;

class Student(BaseModel):
    name: str

student_one = {'name': 'Aayush'};

student = Student(**student_one)
print(type(student))