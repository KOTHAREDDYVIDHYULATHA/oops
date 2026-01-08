#multi level inheritence
class p1:
    a=10
    b=20
class p2(p1):
    c=30
    d=40
class p3(p2):
    e=50
    f=80
class p4(p3):
    A=143
    V=143
obj=p4()
print(obj.a,obj.b,obj.c,obj.d,obj.e,obj.f,obj.A,obj.V)

class A:
    name=input('enter the name:')
    age=int(input('enter the age:'))
    phno=int(input('enter the number:'))
class B(A):
    name=input('enter the mother name:')
    name=input('enter the father name:')
    village=input('enter the village name:')
class C(B):
    stream=input('enter the stream:')
    domain=input('enter the domain:')
    yop=int(input('enter the year:'))
obj=C()

class vehicle:
    print('vehicle detials')
    def __init__(self):
     self.person=input('enter the persons can travel:')
     self.millage=input('enter the millage of vehicle:')
    def display(self):
     print('self.person,self.millage')
class car(vehicle):
    def __init__(self):
        super().__init__()
        print('car details')
        self.person=input('enter the persons can travel:')
        self.millage=input('enter the millage of car:')
    def display1(self):
        super().display(self)
        print('self.person,self.millage')
class electric(car):
    def __init__(self):
        super().__init__()
        print('electric car details')
        self.person=input('enter the persons can travel:')
        self.millage=input('enter the millage of electric car:')
    def display2(self):
        super().display1(self)
        print('self.person,self.millage')
obj=electric()

class website:
    def __init__(self):
        self.sitename=input('enter the website name:')
        self.domain=input('enter the .com details:')
    def display(self):
        print(self.sitename,self.domain)
class user(website):
    def __init__(self):
        super().__init__()
        self.name=input('enter the name:')
        self.phno=int(input('enter the phno number:'))
        self.address=input('enter the address details:')
    def display1(self):
        super().display(self)
        print(self.name,self.phno,self.address)
class payment(user):
    def __init__(self):
        super().__init__()
        self.upi=input('enter the upi:')
        self.paytm=input('enter the payment:')
        self.card=input('enter the card:')
        self.cash=input('enter the cash:')
    def display2(self):
        super().display1(self)
        print(self.upi,self.cash,self.card,self.payment)
obj.website()


class Animal:
    def __init__(self):
        self.type=input("enter the animal type:")
        self.vnv=int(input("enter 0.veg\n 1.non-veg:"))
    def display(self):
        print(f"this is a {self.type} Animal:")
        if self.vnv==0:
            print("vegetarian:")
        else:
            print("non veg")
class person(Animal):
    def __init__(self):
        super().__init__()
        self.name=input("enter the name:")
        self.gender=input("enter the gender:")
        self.age=int(input("enter the age:"))
        self.phno=int(input("enter the number:"))
    def display(self):
        super().display()
        print("the basic details of the person")
        print(f"name:{self.name}")
        print(f"age:{self.age}")
        print(f"gender:{self.gender}")
class student(person):
    def __init__(self):
        super().__init__()
        self.id=input("enter the id")
        self.std=input("enter the class std")
        self.grade=input("enter the grade")
        self.schlname=input("enter the schlname")
    def display(self):
        super().display()
        print(f"{self.name}student details:")
        print(f"std:{self.std}")
        print(f"grade:{self.grade}")
        print(f"schoolname:{self.schlname}")
class employee(student):
    def __init__(self):
        super().__init__()
        self.eid=input("enter the employee id")
        self.cpname=input("enter the company name")
        self.job=input("enter the job")
        self.sal=input("enter the sal")
        self.deptno=input("enter the deptno:")
    def display(self):
        super().display()
        print(f"{self.name} as employee details:")
        print(f"eid:{self.eid}")
        print(f"compay name:{self.cpname}")
        print(f"salary{self.sal}")
obj=employee()
obj.display()
        

#bulit resume on multilevel

class persondetails():
    def __init__(self):
        self.name=input("enter the name:")
        self.location=input("enter the current location:")
        self.school=input("enter the school:")
        self.inter=input("enter the intermadiate:")
        self.btech=input("enter college name:")
    def display(self):
        print(f"name:{self.name}")
        print(f"location:{self.location}")
        print(f"school:{self.school}")
        print(f"inter:{self.inter}")
        print(f"btech college:{self.btech}")
class technicalskills(persondetails):
    def __init__(self):
        super().__init__()
        self.python=input("enter the language:")
        self.powerbi=input("enter the power bi:")
        self.sql=input("enter the database:")
        self.html=input("enter the web language:")
    def display(self):
        super().display()
        print(f"one languege:{self.python}")
        print(f"one analysis:{self.powerbi}")
        print(f"one database:{self.sql}")
        print(f"web:{self.html}")
class hobbies(technicalskills):
    def __init__(self):
        super().__init__()
        self.painting=input("enter the hobbie:")
        self.drawing=input("enter the drawing:")
        self.mandala=input("enter the mandala:")
    def display(self):
        super().display()
        print(f"hobie:{self.painting}")
        print(f"hobbie:{self.drawing}")
        print(f"hobbie:{self.mandala}")
obj=hobbies()
obj.display
        
        
