'''def greet():
    print("Hello, Python Learner!")
greet()

def square(num):
    print(num * num)
square(5)

def full_name(first, last):
    return f"{first} {last}"
print(full_name("Tapaswi", "Parimi"))

def calculate_area(length, width=10):
    return length * width
print(f"The area of rectangle is {calculate_area(10, 20)}")
print(calculate_area(10))

sum = lambda a, b : a + b
print(sum(2,3))'''

'''square = lambda a : a * a
list1 = [1, 2, 3, 4, 5]
result = map(square, list1)
print(list(result))'''

'''def factorial(n):
    if(n == 0 or n == 1):
        return 1
    else:
        return n * factorial(n-1)
print(factorial(5))
'''
'''def sum_of_digits(n):
    if n == 0:
        return 0
    return(n % 10) + sum_of_digits(n // 10)
print("sum of digits =", sum_of_digits(567))'''

'''Explanation to above program
sum_of_digits(567)
(567%10) + sum_of_digits(567//10)
7 + sum_of_digits(56)            # 7 + 11 = 18

sum_of_digits(56)
(56%10) + sum_of_digits(56//10)
6 + sum_of_digits(5)             # 6 + 5 = 11

sum_of_digits(5)
(5%10) + sum_of_digits(5//10)
5 + sum_of_digits(0)             # 5 + 0 = 5 '''

'''import math
num = 144
print(math.sqrt(num))
# Calculate sin(90)
print(math.sin(math.radians(90)))'''

'''import requests
a = requests.get("https://api.github.com")
print(a.json())'''

'''def increment():
    counter = 0
    counter += 1
    print(counter) 
increment()
increment()
increment()'''


# def multiply(a, b):
#     '''Multiplying two numbers a and b
#       parameters:
#       a(int or float) is the first number and 
#       b(int or float) is the second number
#       returns :
#       the product of a and b
#     '''
#     return a * b

# print(multiply(3, 4))
# #help(multiply)
# print(multiply.__doc__)

'''def fibonacci(k):
    def fibonacci(n):
        if (n == 0 or n == 1):
         return 1
        return fibonacci(n-2) + fibonacci(n-1) 
    for i in range(k):
        print(fibonacci(i), end=" ")

fibonacci(10)'''

'''def safe_divide(a, b):
    if b == 0:
        return "Cannot divide by 0"
    return a / b
print(safe_divide(6, 0))
print(safe_divide(6, 2))'''

import my_utils
print(my_utils.is_even(3))