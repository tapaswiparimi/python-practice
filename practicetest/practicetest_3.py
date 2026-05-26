'''name = "Tapaswi Parimi"
print(name[0])
print(name[-1])
print(len(name))

str1 = "Hello"
str2 = "World"
print(str1 + " " + str2)

text = "Python Programming"
print(text[0:7])
print(text[-6:])
print(text[::2])
print(text[::-1])

text = " i love python programming "
print(text.strip())
print(text.title())
print(text.count("o"))

text = "123abc"
print(text.isalnum())

name = "John"
age = 25
print("My name is {} and I am {} years old.".format(name, age))
print(f"My name is {name} and I am {age} years old.")

sentence = "Coding in Python is fun"
print(sentence.replace("fun","awesome"))
print(sentence.index("Python"))
print(sentence.upper())

vowels = "'a','e','i','o','u'"
text = input("Enter the string ")
sum = 0
for char in sentence.lower():
    if char in vowels:
        sum += 1
print(f"There are {sum} vowels in this sentence")'''

str1 = input("Enter the string ")
if(str1 == str1[::-1]):
    print("The given number is a palindrome")
else:
    print("The given number is not a palindrome")