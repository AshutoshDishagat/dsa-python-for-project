import threading
import time
import datetime
import grade

class Student:

    def __init__(self,Roll_no,name):
        self.roll_no = Roll_no
        self.name = name
        self.marks = 0
        self.addmition_date = datetime.date.today()



    def display(self):
        print("Roll_no: ", self.roll_no)  
        print("Name: ", self.name)  
        print("Marks: ", self.marks)
        # print("Addmition Date: ", self.addmition_date)

    
        

    def set_marks(self, marks):
        
        if marks < 0 or marks > 100:
            raise ValueError("Marks should be between 0 and 100 ")
            # raise ValueError("Marks should be between 0 and 100")   
        self.marks = marks 

    def get_marks(self):
                return self.marks

    def greade_py(self):
         return grade.grade(self)

class merit(Student):
     def grade_py(self):
          if self.marks >= 85:
                return "A+"
          return super().grade_py()


class Department:

    def __init__(self, student):
        self.student = student
        self.student = []

    def add_student(self,student):
        self.student.append(student)

    def display_students(self):
        for student in self.student:
            student.display()        

s1 = Student(1,"Ashutosh")
s2 = Student(2,"Rohit")
# s1.display()

try: 
    s1.set_marks(86)
except ValueError as e:
    print(e)
except Exception as e:
    print(e)    

dept = Department("Computer Science")
dept.add_student(s1)
dept.add_student(s2)
dept.display_students()