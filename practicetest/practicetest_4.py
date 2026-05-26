'''def greet():
    print("Hello, Python Learner!")
greet()

number = int(input("Enter the number "))
def square(num):
    return num*num
print(square(number))

def full_name(first, last):
    return f"{first} {last}"
print(full_name("Tapaswi", "Parimi"))

def calculate_area(length, width=10):
    return length*width
print(f"The area of the rectangle is {calculate_area(10)}")
print(calculate_area(43, 32))

add = lambda a, b : a + b
print(add(4,8))

l = [1, 2, 3, 4, 5]
square = lambda x: x*x
print(list(map(square, l)))

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n*factorial(n-1)
print(factorial(5))

def sum_of_digits(n):
    if n == 0:
        return 0
    return n%10 + sum_of_digits(n//10)
print(sum_of_digits(5468778))

import math
sqroot = math.sqrt(144)
print(sqroot)
ra = math.sin(math.radians(90))
print(ra)

import requests
a = requests.get("https://api.github.com/")
print(a.json())

def increment():
    counter = 0
    counter += 1
    print(counter)
increment()
increment()
increment()'''

def multiply(a, b):
    '''
    Multiply two numbers.

    Parameters:
    a(int or float): The first number
    b(int or float): The second number
    
    Returns:
    int or float: The product of a and b.
    '''
    return a*b
print(multiply(4,8))
print(multiply(3.4,4))
help(multiply)

'''def fibonacci(n):
    def fib(k):
        if k <= 1:
            return k
        return fib(k - 1) + fib(k - 2)
    for i in range(n):
        print(fib(i), end=" ")
fibonacci(10)

def safe_divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a/b
print(safe_divide(20, 10))
print(safe_divide(30, 0))

from my_utils import is_even
print(is_even(33))'''
    

