#Lesson 3 – Loops: for and while
# For loop example
for i in range(5):
    print(i)  # Prints: 0, 1, 2, 3, 4

fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)

# While loop example
count = 0

while count < 5:
    print(count)
    count = count + 1  # Must update, or infinite loop!
    
#break and continue
for i in range(10):
    if i == 5:
        break  # Exit the loop immediately
    print(i)

for i in range(5):
    if i == 2:
        continue  # Skip this iteration, go to next
    print(i)