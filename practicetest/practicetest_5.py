'''
fruits = ["apple", "banana", "cherry"]
print(fruits[0])
fruits[1] = "orange"
print(fruits)
print(len(fruits))

l1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(l1[0:3])
print(l1[-3:])

numbers = [5, 2, 9, 1, 7]
numbers.sort()
numbers.append(10)
numbers.remove(2)
print(numbers)

names = ["Alice", "Bob", "Charlie"]
names.insert(1, "David")
print(names)

coordinates = (10, 20)
print(coordinates[0])
print(coordinates[1])
#coordinates[0] = 50
corlist = list(coordinates)
corlist[0] = 50
print(corlist)
coordinates = tuple(corlist)
print(coordinates)

my_set = {1, 2, 3, 3, 4}
print(my_set)
my_set.add(5)
my_set.remove(2)
print(my_set)

a = {1, 2, 3}
b = {3, 4, 5}
u = a.union(b)
i = a.intersection(b)
d = a.difference(b)
print(f"Union: {u} Intersection: {i} Difference: {d}")

student = {"name": "John", "age": 25, "grade": "A"}
print(student["name"])
student["grade"] = "A+"
student["city"] = "Delhi"
print(student)

dictionary = {
    "Tapas": 5542464534,
    "Hari": 3434338900,
    "Varun": 4353422424
}
print(dictionary.keys())
print(dictionary.values())
for key, value in dictionary.items():
    print(key, value)

def remove_duplicates(numbers):
    return list(set(numbers))
numbers = [1, 3, 4, 55, 5, 4, 7, 2, 64, 55]
print("without duplicates: ", remove_duplicates(numbers))

products = {
    "laptop": 88000,
    "monitor": 20000,
    "iphone": 120000,
    "ipad": 180000
}
def most_expensive_product(products):
    return max(products.items(), key=lambda x: x[1])
product, price = most_expensive_product(products)
print(f"Most expensive product is {product} with price {price}/-")

def merge_dicts(dict1, dict2):
    return{**dict1, **dict2}
d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4}
merged = merge_dicts(d1, d2)
print(merged)
d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4}
d1.update(d2)
print(d1)'''

