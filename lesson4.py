#Functions
#use def to create a function: def greet(name):
#Return vs print: return sends a value back; print shows it. Prefer return for reusable logic.
#Parameters & defaults: def add(a, b=0): — b defaults to 0.
#Call: result = add(2,3)
def greet(name):
    return f"Hello, {name}"
print(greet("Alice"))  # Output: Hello, Alice

def factorial(n):
    result = 1
    for i in range(2, n+1):
        result *= i
    return result

print(factorial(5))  # 120
