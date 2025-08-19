#syntax     [expression for item in iterable if condition]
#expression: The value or transformation applied to each element.
#item: A variable that represents each element in the iterable.
#iterable: A sequence (like a list, tuple, or range) to iterate over.
#condition: (Optional) A filter that determines whether to include the element.
# Traditional loop
squares = []
for x in range(5):
    squares.append(x**2)

# List comprehension
squares = [x**2 for x in range(5)]
print(squares)

# List comprehension with a condition
even_numbers = [x for x in range(10) if x % 2 == 0]
print(even_numbers)  

# Create a 3x3 matrix using nested list comprehensions
matrix = [[i * j for j in range (1, 4)]for i in range (1, 4)]
print(matrix)

# Convert a list of names to uppercase using list comprehension
# This creates a new list where each name is converted to uppercase
# The original list remains unchanged
names = ["Alice", "Bob", "Charlie"]
uppercased_names = [name.upper() for name in names]
print(uppercased_names)  