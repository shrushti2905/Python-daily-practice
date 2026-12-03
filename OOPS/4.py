# Create a Person class and inherit it into Student class using single inheritance.

class Person:
    def display_person(self):
        print("I am a Person")

class Student(Person):
    def display_student(self):
        print("I am a Student")

s1 = Student()
s1.display_person()
s1.display_student()