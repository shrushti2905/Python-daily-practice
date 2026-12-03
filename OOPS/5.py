# Create Grandparent, Parent and Child classes to demonstrate multilevel inheritance.

class Grandparent:
    def show1(self):
        print("Grandparent Class")

class Parent(Grandparent):
    def show2(self):
        print("Parent Class")

class Child(Parent):
    def show3(self):
        print("Child Class")

c1 = Child()
c1.show1()
c1.show2()
c1.show3()