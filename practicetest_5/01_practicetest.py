'''fruits = ["apple", "banana", "cherry"]
print(fruits[0])
fruits[1] = "orange"
print(fruits)
print(len(fruits))'''
'''
list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(list[0:3])
print(list[-3:])'''

'''numbers = [5, 2, 9, 1, 7]
numbers.sort()
numbers.append(10)
numbers.remove(2)
print(numbers)'''

'''names = ["Alice", "Bob", "Charlie"]
names.insert(1, "David")
print(names)'''

'''coordinates = (10, 20)
print(coordinates[0])
print(coordinates[1])
#coordinates[0] = 50
#print(coordinates)
corlist = list(coordinates)
print(corlist)
corlist[0] = 50
print(corlist)
coordinates = tuple(corlist)
print(coordinates)'''

'''my_set = {1, 2, 3, 3, 4}
print(my_set)
my_set.add(5)
my_set.remove(2)
print(my_set)'''

'''a = {1, 2, 3, 6}
b = {3, 4, 5}
union = a.union(b)
intersection = a.intersection(b)
difference = a.difference(b) # gives the elements in a not b
print(union, intersection, difference)'''

'''student = {"name": "John", "age": 20, "grade": "A"}
print(student["name"])
student["grade"] = "A+"
student["city"] = "Delhi"
print(student)'''

'''friends = {
    "Tapaswi": 9893832283, 
    "Harish": 4358738253,
    "Kalyani": 4836838788
}
print(friends.keys())
print(friends.values())
for key, value in friends.items():
    print(key, value)'''

nums = [1, 2, 3, 2, 4, 1, 5, 3]
def remove_duplicates(nums):
    return list(set(nums))
print("Original list: ", nums)
print("without duplicates: ", remove_duplicates(nums))

'''products = {
     "laptop": 80000, 
     "Phone": 100000, 
     "Tablet": 89000, 
     "Monitor": 150000
}
def most_expensive_product(products):
    return max(products.items(), key=lambda x:x[1])# For each tuple x:x[0] = product name x[1] = price

product, price = most_expensive_product(products)
print(f"The most expensive product is '{product}' with price {price}.")

'''
'''d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4}
d1.update(d2)
print(d1)'''

'''d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4}
def merge_dicts(dict1, dict2):
    return {**dict1, **dict2}# ** is called dictionary unpacking.It means:“Take all key-value pairs from the dictionary and put them here” {"a": 1,"b": 2,"c": 3,"d": 4}
merged = merge_dicts(d1, d2)
print(merged)'''