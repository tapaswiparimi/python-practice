'''def logger(func):
    def wrapper():
        print("Function is being called!")
        func()
    return wrapper
@logger
def say_hello():
    print("Hello!")
say_hello()'''

'''from time import time
def timer(func):
    def wrapper(n):
        t1 = time()
        result = func(n)
        t2 = time()
        print(t2 - t1)
        return result
    return wrapper
@timer
def sum_1m(n):
    sum = 0
    for i in range(1, n+1):
        sum += i
    return sum
a = sum_1m(1000000)
print(a)'''

'''class Employee:
    def __init__(self, salary):
        self._salary = salary
    @property
    def salary(self):
        return self._salary
    @salary.setter
    def salary(self, value):
        if(value<0):
            print("Hey please dont set the negative values for salary")
        else:
            self._salary = value
e = Employee(3422)
e.salary = 54352
print(e.salary)'''

'''class MathUtils:
    def __init__(self):
        pass
    @staticmethod
    def add(a, b):
        return a + b
    @classmethod
    def description(cls):
        print("This is a utility class for math operations.")
MathUtils.description()
print(MathUtils.add(32,52))'''

'''class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author 
    def __str__(self):
        return f"{self.title} by {self.author}"
    def __len__(self):
        return len(self.title)
b1 = Book("python in 1hr", "Harry")
print(b1)
print(len(b1))
b2 = Book("Java", "John Doe")
print(b2)
print(len(b2))'''

'''class NegativeNumberError(Exception):
    pass
try: 
    num = int(input("Enter a number: "))
    if num<0:
        raise NegativeNumberError("Number cannot be negative")
    result = 5434/num
    print(f"The result is {result}")
except ValueError:
    print("Error: Please enter a proper number")
except ZeroDivisionError:
    print("Error: Cannot divide by 0")
except NegativeNumberError as e:
    print(f"Error: {e}")'''

'''n = [1, 2, 3, 4, 5]
cube = lambda x: x**3
n1 = list(map(cube, n))
print(n1)'''

'''l = [10, 11, 12, 13, 14, 15]
f = lambda x: x%2==0
l1 = list(filter(f, l))
print(l1)'''

'''from functools import reduce
l = [1, 2, 3, 4]
product = lambda a,b: a*b
print(reduce(product, l))'''

'''while (text := input("Enter something: ")) != "quit":
    print(f"You entered {text}")'''

'''words = ["python", "rocks", "ai"]
lengths = [n for word in words if (n := len(word)) >= 4]
print(lengths)'''

'''def sum_all(*args):
    sum = 0
    for item in args:
        sum += item
    return sum
print(sum_all(2, 3, 4, 5, 6, 7, 8))'''

'''def print_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
print_details(name="Alice", age= 25, city= "Delhi")'''

'''from functools import wraps
def universal_decorator(func):
    @wraps(func)  # preserves function name and docstring
    def wrapper(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        print(f"Arguments: args={args}, kwargs={kwargs}")
        
        result = func(*args, **kwargs)   # call original function
        print(f"Result: {result}")
        return result
    return wrapper

# Example usage
@universal_decorator
def add(a, b):
    return a + b

@universal_decorator
def greet(name, msg="Hello"):
    return f"{msg}, {name}!"

print(add(3, 5))
print(greet("Harry"))
print(greet("Harry", msg="Good morning"))'''

'''class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


# Example usage
v1 = Vector(2, 3)
v2 = Vector(4, 5)
v3 = v1 + v2

print(v1)  # Vector(2, 3)
print(v2)  # Vector(4, 5)
print(v3)  # Vector(6, 8)'''


