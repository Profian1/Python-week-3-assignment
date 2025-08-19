#A function is a block of code designed to perform a specific task.
#You define a function once and can use it multiple times throughout your code.
#syntax
'''def function_name(parameters):
    """Optional docstring explaining the function."""
    # Code block
    return value  # Optional return statement '''

def greet(name):
   """Function to greet a person."""
   return f"Hello, {name}!"

print(greet("Alice"))  # Output: Hello, Alice!

# Lambda function for adding two numbers
add = lambda x, y: x + y
print(add(3, 5))  # Output: 8

# Using lambda with map()
numbers = [1, 2, 3, 4]
squares = list(map(lambda x: x**2, numbers))
print(squares)  # Output: [1, 4, 9, 16]