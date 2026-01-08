'''class A:
    a=10
    b=20
    def __init__(self):
        self.p=100
        self.q=200
        self.r=300
class B(A):
    print (A.a)
    print (A.b)
    def __init__(self):
        self.s=400
obj=B()
print(obj.s)'''

#chaining method  #non parameterized constructor chaining

'''class A:
    a=10
    b=20
    def __init__(self):
        self.p=100
        self.q=200
        self.r=300
class B(A):
    print (A.a)
    print (A.b)
    def __init__(self):
        super().__init__()
        self.s=400
obj=B()
print(obj.p)'''

#parameterized constructor

'''class A:
    a=10
    b=20
    def __init__(self,a,b,c):
        self.a=a
        self.b=b
        self.c=c
class B(A):
    print (A.a)
    print (A.b)
    def __init__(self,a,b,c,p,q,r):
        super().__init__(a,b,c)
        self.p=p
        self.q=q
        self.r=r
obj=B(1,2,3,4,5,6)
print(obj.p)
print(obj.a,obj.b,obj.c)'''

#method

'''class pdetails:
    def __init__(self):
        self.name=input("enter the name:")
        self.phno=int(input("enter the phno:"))
        self.age=int(input("enter the age:"))
        self.gender=input("enter the gander:")
        self.add=input("enter the add:")
    def display1(self):
        print(self.name)
        print(self.phno)
        print(self.age)
        print(self.gender)
        print(self.add)
class edetails(pdetails):
    def __init__(self):
        super().__init__()
        self.stream=input("enter the stream:")
        self.domain=input("enter the doamin:")
        self.yop=input("enter the yop:")
    def display(self):
        super().display1()
        print(self.stream)
        print(self.domain)
        print(self.yop)
obj=edetails()
obj.display()'''

'''class A:
    def __init__(self):
        self.a=10
        self.b=20
        self.c=30
    def display(self):
        print("addition of numbers:")
        print(self.a+self.b+self.c)
class B(A):
    def __init__(self):
        super().__init__()
        self.p=100
        self.q=200
        self.r=300
    def display(self):
        super().display()
        print("multiplication of numbers:")
        print(self.p*self.q*self.r)
obj=B()
obj.display()'''
        

'''class sagar():
    car='BMW'
    bangla='sagar paraside'
    money='100cr'
    gold='50kg gold'
class seenu(sagar):
    bike='ninja'
    laptop='ipad'
    phone='17promax'
obj=seenu()
print(obj.car)
print(obj.money)
print(sagar.__dict__)
print(seenu.__dict__)
print(obj.__dict__)
print(sagar.bike)#error'''


'''but parent class cannot access child class attributes inheritence is classified into five types
>single level inheritance
>multi level inheritence
>multiple inheritence
>hirechical inheritance
>hybrid inheritence
 single level:
               it is a process of invoking properties of parent class to child class in single level'''
    

#to cheack whether it is prime or not,mathematical claculation,and to reverse a number
class A:
    def __init__(self):
        self.a=int(input('enter a value:'))
        self.b=int(input('enter the number:'))
        self.op=input('enter the opertor:')
    def calculator(self):
        if self.op=='+':
            print(self.a+self.b)
        elif self.op=='-':
            print(self.a-self.b)
        elif self.op=='*':
            print(self.a*self.b)
        elif self.op=='/':
            print(self.a/self.b)
    def reverse(self):
        self.n=int(input("enter the number reverse:"))
        self.rev=0
        while self.n>0:
            self.rev=self.rev*10+self.rev%10
            self.rev//=10
        print(self.rev)
    def prime(self):
        self.n=int(input('enter a avlue:'))
        self.ind=0
        self.i=2
        while self.i<self.n:
            if self.n%self.i==0:
                self.ind=1
            self.i+=1
        if self.ind==0:
            print(f'{self.n} is a prime number:')
        else:
            print(f'{self.n} is not a prime number:')
class c(A):
    pass
obj=c()
obj.calculator()
obj.reverse()
obj.prime()
            
        
