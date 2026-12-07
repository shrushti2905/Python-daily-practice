# Create a Person class with name and age.
# Create an Employee class that inherits Person and adds salary.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Employee(Person):
    def __init__(self, name, age, salary):
        super().__init__(name, age)
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Salary:", self.salary)

e1 = Employee("Aman", 22, 30000)
e1.display()