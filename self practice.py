

'''#object method and class method,static method
class sample:
    a=int(input('enter the value:'))
    b=int(input('enter the value:'))
def __init__(self):
    print('this is object attributes')
    self.p=int(input('enter the value:'))
    self.q=int(input('enter the value:'))
@static method
def add(r,s):
    return r'''

'''class Employee:
    company_name = "TechCorp"

    def __init__(self):
        self.name = name
        self.salary = salary

    def display_info(self):
        print(f"Employee Name: {self.name}")
        print(f"Salary: {self.salary}")
        print(f"Company: {Employee.company_name}")

    @classmethod
    def change_company_name(cls):
        cls.company_name = new_name
        print(f"Company name changed to: {cls.company_name}")

    @staticmethod
    def is_valid_salary(salary):
        return salary > 0

obj.display_info()    
obj.cls()'''

class Employee:

    company_name = "TechCorp"

    def __init__(self):
        
        self.name = name
        self.salary = salary


    def display_info(self):
        print(f"Employee Name: {self.name}")
        print(f"Salary: {self.salary}")
        print(f"Company: {Employee.company_name}")


    @classmethod
    def change_company_name(cls):
        cls.company_name = new_name
        print(f"Company name changed to: {cls.company_name}")

    @staticmethod
    def is_valid_salary(salary):
        return salary > 0


obj=Employee()

# Calling instance method
obj.display_info()
# Output:
# Employee Name: Alice
# Salary: 70000
# Company: TechCorp

# Calling class method to change company name
Employee.change_company_name("InnovateTech")
# Output:
# Company name changed to: InnovateTech

# Calling instance method again to see updated company name

# Output:
# Employee Name: Alice
# Salary: 70000
# Company: InnovateTech

# Calling static method to validate salary
print(Employee.is_valid_salary(50000))  # Output: True
print(Employee.is_valid_salary(-1000))  # Output: False
