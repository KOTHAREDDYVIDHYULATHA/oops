#abstract method
#shapes of circle,triangle,square,rectangle of their area and perimeter
from abc import ABC,abstractmethod
class shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
    def sides(self):
        pass
class circle(shape):
    def __init__ (self):
        self.r=float(input("enter the radius:"))
    def area(self):
        print(f'The area of the circle is {(22/7)*self.r**2}')
        return self
    def perimeter(self):
        print(f'the perimeter of the circle is {2*(22/7)*self.r}')
class square(shape):
    def __init__ (self):
        self.s=float(input("enter the square:"))
    def area(self):
        print(f'The area of the square {self.s*2}')
        return self
    def perimeter(self):
        print(f'the perimeter of the square is {4*self.s}')
        return self
    def sides(self):
        print('this is square')
        print('it has 4 sides')
        return self
class rectangle(shape):
    def __init__ (self):
        self.l=float(input("enter the lenght:"))
        self.w=float(input("enter the width:"))
    def area(self):
        print(f'The area of the rectangle{self.l*self.w}')
        return self
    def perimeter(self):
        print(f'the perimeter of the rectangle is {2*self.l+self.w}')
        return self
    def sides(self):
        print('this is rectangle')
        print('it has 4 sides')
        return self
class triangle(shape):
    def __init__ (self):
        self.b=float(input("enter the lenght:"))
        self.h=float(input("enter the width:"))
        self.a=int(input("enter a value:"))
        self.c=int(input("enter a value:"))
    def area(self):
        print(f'The area of the triangle{0.5*self.b*self.h}')
        return self
    def perimeter(self):
        print(f'the perimeter of the triangle{self.a+self.b+self.c}')
        return self
    def sides(self):
        print('this is triangle')
        print('it has 3 sides')
        return self
obj=circle()
obj.area().perimeter()
obj1=square()
obj1.area().perimeter().sides()
obj2=rectangle()
obj2.area().perimeter().sides()
obj3=triangle()
obj3.area().perimeter().sides()

#based on bank details of RBI
from abc import ABC,abstractmethod
class RBI(ABC):
    @abstractmethod
    def basic_details(self):
        pass
    @abstractmethod
    def place(self):
        pass
    @abstractmethod
    def ATM(self):
        pass
    @abstractmethod
    def customers(self):
        pass
    @abstractmethod
    def employees(self):
        pass
    def loan(self):
        pass
    def credit(self):
        pass
class HDFC(RBI):
    def basic_details(self):
        self.name=input("enter the name:")
        self.adhaar=int(input("enter the adhar:"))
        self.pan=int(input("enter the pan:"))
        self.phno=int(input("enter the phno:"))
        return self
    def place(self):
        print("place must have 500fts")
        return self
    def ATM(self):
        print("one atm must have")
        return self
    def customers(self):
        print("customers need to come to bank")
        return self
    def employees(self):
        print("1000 above employees should be in each branch")
        return self
obj=HDFC()
print("hdfc bank details")
obj.basic_details().place().ATM().customers().employees()
                      

def reverse():
    inp =int(input('Enter the value: '))
    if 0 <= inp <= 9:
        print(inp)
    elif 10 <= inp <= 99:
        print(f'{inp % 10}{inp // 10}')
    elif 100 <= inp <= 999:
        print(f'{inp % 10}{(inp // 10) % 10}{inp // 100}')
    else:
        print(f'{inp} is more than three digits number')
reverse()

def reverse():
    inp=input('enter a value:')
    if inp.isdigit():
        print(inp[::-1])
    else:
        print('enter the positive integer values')
reverse()
    

a=int(input('enter the value:'))

rev=0
temp=a
while temp > 0:
    digit= temp % 10
    rev= rev * 10 + digit
    temp//=10
print(rev)

def palindrome():
    inp=input('enter a value:')
    if inp==inp[::-1]:
        print('it is palindrome')
    else:
        print('it is not a palindrome')
palindrome()

a=int(input('enter a value:'))
temp=a
rev=0
while temp>0:
    digit=temp%10
    rev=rev*10+digit
    temp//=10
if rev==a:
    print('it is palindrome')
else:
    print('it is not palindrome')
    

def palindrome():
    inp=input('enter a value:')
    if inp==inp[::-1]:
        print('it is palindrome')
    else:
        print('it is not a palindrome')
palindrome()
    

