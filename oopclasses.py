class Student:
    name=""
    rollno=0
    
    def display(self):
        print("name:",self.name)
        print("rollno:",self.rollno)

s1=Student()
s1.display()
s1.name="amit"
s1.rollno=101
s1.display()

class Employee:
    name=""
    employeno=0
    
    def display(self):
        print("Name:",self.name)
        print("Employee No.:",self.employeno)

s2=Employee()
s2.display()
s2.name="Pajeet"
s2.employeno=101
s2.display()


