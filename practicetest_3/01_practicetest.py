'''name = "Tapaswi Parimi"
print(name[0])
print(name[13])
print(len(name))'''

'''s1 = "Hello"
s2 = "World"
#print(s1 + " " + s2)
print(s1,s2)'''

text = "Python Programming"
print(text[0:6])
print(text[-6:])
print(text[::2])
print(text[::-1])

'''t = " i love python programming "
print(t.strip())
print(t.title())
print(t.count('o'))
s = "123abc"
print(s.isalnum())'''

'''temp = "My name is {} and I am {} years old."
a = "John"
a1 = 25
print(temp.format(a,a1))
print(f"My name is {a} and I am {a1} years old.")'''

'''s = "Coding in Python is fun"
print(s.replace("fun", "awesome"))
print(s.find("Python"))
print(s.upper())'''

'''s = "Coding in Python is fun"
sum = 0
vowels = ['a', 'e', 'i', 'o', 'u']

for char in s.lower(): 
    if(char in vowels):
        sum = sum + 1

print(f"There are {sum} vowels in this sentence")'''

'''s = input("Enter the String ")
if(s == s[::-1]):
    print("The given string is a Palindrome")
else:
    print("The given string is not a palindrome")'''