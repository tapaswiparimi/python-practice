'''
def logger(func):
    def wrapper():
        print("Function is being called")
        func()
    return wrapper

@logger
def say_hello():
    print("Hello!")
say_hello()

from time import time
def timer(func):
    def wrapper(n):
        t1 = time()
        result = func(n)
        t2 = time()
        print(t2-t1)
        return result
    return wrapper

@timer
def sum_1m(n):
    sum = 0
    for i in range(1, n+1):
        sum += i
    return sum
print(sum_1m(1000000))

class Employee:
    def __init__(self, salary):
        self._salary = salary
    @property
    def salary(self):
        return self._salary
    @salary.setter
    def salary(self, value):
        if(value<0):
            print("hey please don't set a negative value for salary")
        else:
            self._salary = value
e = Employee(542352)
e.salary = -6363
print(e.salary)

class MathUtils:
    def __init__(self):
        pass

    @staticmethod
    def add(a, b):
        return a + b
    
    @classmethod 
    def description(cls):
        print("This is a utility class for math operations.")

# a = MathUtils
# print(a.add(3, 54))
# a.description()

MathUtils.description()
print(MathUtils.add(4, 6))

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    def __str__(self):
        return f"{self.title} by {self.author}"
    def __len__(self):
        return len(self.title)
b1 = Book("Python in an hr", "Harry")
print(b1)
print(len(b1))
b2 = Book("Java", "John Doe")
print(b2)
print(len(b2))

class NegativeNumberError(Exception):
    pass
try:
    num = int(input("Enter a number: "))
    if num<0:
        raise NegativeNumberError("Number cannot be negative")
    result = 45/num
    print(f"The result is {result}")
except ValueError:
    print("Error: Please enter a proper number")
except ZeroDivisionError:
    print("Error: Cannot divide by 0")
except NegativeNumberError as e:
    print(f"Error: {e}")

list1 = [1, 2, 3, 4, 5]
cube = lambda x: x**3
list2 = list(map(cube, list1))
print(list2)

l = [10, 11, 12, 13, 14] 
evenn = lambda x: x%2==0
l1 = list(filter(evenn, l))
print(l1)

from functools import reduce
l =  [1, 2, 3, 4] 
product = lambda a, b: a*b
print(reduce(product, l))

while (text := input("Enter something: ")) != "quit":
    print(f"You entered {text}")

words = ["Python", "rocks", "AI"]
lengths = [n for word in words if(n := len(word))>=4]
print(lengths)

def sum_all(*args):
    sum = 0
    for i in args:
        sum += i
    return sum
print(sum_all(2, 4, 64, 56, 4, 9))

def print_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}")

print_details(name = "Alice", age = 25, city = "Delhi")'''