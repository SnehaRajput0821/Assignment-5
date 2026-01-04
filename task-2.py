# Task 2: Demonstrate List Slicing

# Step 1: Create a list of numbers from 1 to 10
numbers = list(range(1, 11))

# Step 2: Extract the first five elements using slicing
extracted = numbers[:5]

# Step 3: Reverse the extracted elements
reversed_list = extracted[::-1]

# Step 4: Print both lists
print("Original list:", numbers)
print("Extracted first five elements:", extracted)
print("Reversed extracted list:", reversed_list)