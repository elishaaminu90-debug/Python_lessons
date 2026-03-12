#Data structures: lists, dictionaries, sets, tuples

# Lists: ordered, mutable, allows duplicates
#A list is an ordered, changeable collection.

fruits = ["apple", "banana", "orange"]

list.append(item)
list.remove(item)
list.pop(index)
list.insert(index, item)
list.sort()
list.reverse()
len(list)

#TUPLES
#A tuple is like a list but unchangeable.
point = (4, 7)

#SETS
#A set is an unordered collection that removes duplicates automatically.

numbers = {1, 2, 2, 3, 4}
print(numbers)   # {1, 2, 3, 4}
numbers.add(5)
numbers.remove(2)

#4. DICTIONARIES
#A dictionary stores data in key-value pairs.
#Example:

student = {
    "name": "John",
    "age": 20,
    "score": 85
}

#Access:
#print(student["name"])

#Add new data:
#student["level"] = "200L"

#Change value:
#student["age"] = 21

#Delete:
#del student["score"]