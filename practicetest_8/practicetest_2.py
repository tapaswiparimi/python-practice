
strings = '''
This is Tapaswi
I love cooking and eating
I hate Coding 
'''
with open("tasks.txt", "w") as f:
    f.write(strings)

with open("tasks.txt", "a") as f:
    f.write("Task Completed!")

with open("tasks.txt", "r") as f:
    for line in f.readlines():
        print(line)