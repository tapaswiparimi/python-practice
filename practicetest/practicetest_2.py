'''i = int(input("Enter a number: "))
if i>0:
    print("Number is positive")
elif i<0:
    print("Number is negative")
else:
    print("Number is 0")


age = int(input("Enter the age "))
if age>=18:
    print("Person is eligible to vote")
else:
    print("Sorry.. not eligible")


i = int(input("Enter a number "))
if i%2 == 0:
    print("The given number is even")
else:
    print("The given number is odd")


day = int(input("Enter the number of a day in a week "))
match day:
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
        print("Saturday")
    case _:
        print("Sorry!")


a = int(input("Enter the first number "))
b = int(input("Enter the second number "))
operation = input("Enter the operator ")
match operation:
    case '+':
        print("sum is ", a+b)
    case '-':
        print("Difference is ", a-b)
    case '*':
        print("Product is ", a*b)
    case '/':
        print("Division is ", a/b)

for i in range(1, 11):
    print(i)

n = int(input("Enter a number "))
for i in range(1,6):
    print(n, "x", i, "=", n*i)

sum = 0
for i in range(1, 101):
    sum += i
print(sum)

for i in range(1, 5):
    print("*"*i)


i = 1
while (i<=10):
    print(i)
    i += 1

password = "Tapas"
entered_pass = input("Enter a password: ")
while(entered_pass != password):
    entered_pass = input("Wrong Password! Try again and enter Password: ")
print("Success! You are logged in")


num = int(input("Enter a number "))
reverse = 0
while(num > 0):
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10
print("Revered number: ", reverse)'''

#Explanation to above program
#num = 1234
#reverse = 0
#oop executes until num = 0
#digit = 1234 % 10 gives the last digit which is 4
#everse = 0*10 + 4 = 4
#1234 //= 10 removes last digit wich gives 123
#iteration  number  digit reverse calculation   reverse
#1	       1234	    4	  0*10 + 4	           4
#2	       123	    3	  4*10 + 3	           43
#3	       12	    2	  43*10 + 2	           432
#4	       1	    1	  432*10 + 1	       4321
      

'''for i in range(1, 11):
    if i == 7:
        break
    print(i)

for i in range(1, 11):
    if i == 5:
        continue
    print(i)

for i in range(1, 6):
    if i == 3:
        pass
    print(i)'''

