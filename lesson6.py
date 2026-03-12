#MODULES & PACKAGES
#Modules are how you split your Python code into reusable files — essential for real projects.
# Creating a module
#math_tools.py:
from pdb import main


def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

#using the module
#main.py:
import math_tools
print(math_tools.add(3, 5))       # 8
print(math_tools.multiply(4, 6))  # 24

# Import specific functions
from math_tools import add
print(add(10, 20))  # 30
 
#Built-in modules
#Python has a ton of built-in modules:
#math → math operations
#random → random numbers
#datetime → dates and times
#os → file system operations
#sys → system-level info

#Example:

import random
print(random.randint(1, 100))  # random number between 1 and 100

# Packages
#A package is just a folder with multiple modules + an __init__.py file.
#Lets you organize large projects neatly.