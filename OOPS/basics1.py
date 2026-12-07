# Create a Student class with name, roll number and marks.
# Create a method to display student details.

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)

s1 = Student("Aman", 1, 85)
s1.display()