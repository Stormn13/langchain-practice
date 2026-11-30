from pydantic import BaseModel, Field
from typing import Optional

class Student(BaseModel):
    name: str = "akshat"
    age: Optional[int] = None
    cgpa: float = Field(gt=0, lt=10)

new_student = {'age':1, 'cgpa': 9}
student = Student(**new_student)

print(dict(student))