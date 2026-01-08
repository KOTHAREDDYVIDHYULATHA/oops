'''class testyantra:
    ceo='girish'
    loc='jayanagar'
    hr='nethra'
    def __init__(self):
        self.name=input("enter the name:")
        self.id=input("enter the id:")
        self.phno=int(input("enter the phno:"))
        self.sal=int(input("enter the sal:"))
    def display(self):
        print(f'ceo->{self.ceo}')
        print(f'loc->{self.loc}')
        print(f'hr->{self.hr}')'''

'''class A:
    a=10
    b=20
    c=80
    def __init__(self):
        self.p=100
        self.q=200
        self.r=300
    def display(self):
        print(self.a)
        self.a=30
        print(self.a)
        print(self.p)
obj=A()
print(obj.display())
print(A.a)
print(obj.p)'''

'''class details:
    name=input('enter the name:')
    father=input('enter the father name:')
    mother=input('enter the mother name:')
    def __init__(self):
        self.branch=input('enter the branch:')
        self.college=input('enter the college:')
        self.domain=input('enter the domain:')
    def display(self):
        print(self.name)
        self.college=stream
        print(self.college)
obj=details()
print(obj.display())'''
        
class sample:
    p=100
    q=200
    def __init__(self):
        self.r=100
        self.s=300
    @staticmethod
    def add(a,b):
        print(a+b)
        if a<b:
            a,b=b,a
            print(a-b)
        else:
            print(a-b)
    @classmethod
    def addition(cls):
        cls.add(cls.p,cls.q)
    def objaddition(self):
        self.add(self.r,self.s)
obj=sample()
sample.addition()#class method
obj.objaddition()#object method
obj.add(2,8)#static method
        
class sample:
    a=int(input('enter the number to reverse:'))
    def __init__(self):
        self.inp=int(input('enter the number to reverse the object:'))
    @staticmethod
    def rev(a):
        rev=0
        while a>0:
            rev=rev*10+a%10
            a//=10
        print(rev)
    @staticmethod
    def larsmal(a):
        s=a[0]
        b=a[0]
        i=0
        while i<len(a):
            if a[i]>b:
                b=a[i]
            if a[i]<s:
                s=a[i]
            i+=1
        print(b,s)
    @classmethod
    def clsmethod(cls):
        print('the reverse of class:')
        cls.rev(cls.n)
        cls.n=eval(input('enter the list values for class
    
