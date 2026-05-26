'''i = int(input("Enter the number: "))
print(i)
if(i > 0):
    print("Number is Positive")
elif(i < 0):
    print("Number is Negative")
else:
    print("Number is 0")'''

'''age = int(input("Enter your age: "))
if(age >= 18):
    print("You are eligible to vote")
else:
    print("You are not eligible to vote!")'''

'''i = int(input("Enter a number: "))
if(i % 2 == 0):
    print("Given number is Even")
else:
    print("Given number is Odd")'''

'''i = int(input("Enter a number: "))
match i:
    case 1:
        print("Sunday")
    case 2:
        print("Monday")
    case 3:
        print("Tuesday")
    case 4:
        print("Wednesday")
    case 5:
        print("Thursday")
    case 6:
        print("Friday")
    case 7:
        print("Saturday")'''
    
'''a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = input("Enter the operation: ")
match c:
    case '+':
        print(a+b)
    case '-':
        print(a-b)
    case '*':
        print(a*b)
    case '//':
        print(a//b)
    case '/':
        print(a/b)'''

# for i in range(1, 11):
#     print(i)
'''i = int(input("Enter a number: "))
for j in range(1,11):
    print(i,"*",j, "=" , i*j)'''

'''count = 0
for i in range(1, 101):
    count = count+i
print(count)'''

'''for i in range(1,5):
    print("*" * i)'''

'''i = 1
while(i<=10):
    print(i)
    i = i + 1'''

'''password = "Tapas@123"
entered_pass = input("Enter the password: ")
while(entered_pass != password):
    entered_pass = input("Wrong Password! Try again and enter the Password: ")
print("Success! you are logged in")'''

'''num = 123
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

print("Reversed number:", rev)'''

#num = 123
#print(int(str(num)[::-1]))


'''for i in range(1, 11):
    if(i == 7):
        break
    print(i)'''

'''for i in range(1, 11):
    if(i == 5):
        continue
    print(i)'''

'''for i in range(1, 6):
    match i:
        case 1:
            print(1)
        case 2:
            print(2)
        case 3:
            pass
        case 4:
            print(4)
        case 5:
            print(5)'''