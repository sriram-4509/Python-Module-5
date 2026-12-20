# Constructors: Welcome Message with Student Name

student_name = input("Enter the student name: ")

class Student:
    def __init__(self):
        self.a = student_name

    def show(self):
        print("This is non-parameterized constructor")
        print("Welcome,", self.a)

s = Student()
s.show()
