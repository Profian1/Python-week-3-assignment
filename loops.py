
#A for keyword indicates the start of a for loop.
#A <temporary variable> is used to represent the value of the element in the collection the loop is currently on.
#An in keyword separates the temporary variable from the collection used for iteration.
#A <collection> to loop over. In our examples, we will be using a list.
#An <action> to do anything on each iteration of the loop.
# Example of a for loop
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
   print(f"I love {fruit}!")

# Example of a for loop with range
for number in range(1, 6):  # Loops from 1 to 5
    print(f"Number: {number}")

# Example of a while loop
# This loop will run as long as the condition is true
count = 1

while count <= 5:
    print(f"Count: {count}")
    count += 1  # Increment the counter    

# Example of loop controls: break and continue
for number in range(1, 10):  # Loop through a range of numbers 1 to 9
    if number == 5:
        print("Breaking the loop at 5")
        break  # Exit the loop when number is 5
    elif number % 2 == 0:
        print(f"Skipping {number} because it's even")
        continue  # Skip the rest of the loop body for even numbers
    print(f"Processing number: {number}")

# Example of a nested loop 
# can be used to access items of list which are inside other lists
#We are using nested loop to print the outer and inner loop values
for i in range(1, 4):  # Outer loop
    for j in range(1, 4):  # Inner loop
        print(f"Outer loop: {i}, Inner loop: {j}")
