class Employee:
    money = 20
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name
        self.attendance=0
        print("\n""")

        
        
std1 = Employee("Saiyash", 17)
std2 = Employee("Chigga", 19)
std3 = Student("women", 98)

print(std1.name)
print(std1.age)
print(std2.name)
print(std2.age)
print(std3.name)
print(std3.age)
print(Employee.money)
print(Employee.num_emp)