# Step 1: Create an empty list called my_list
my_list = []
print(f"Initial empty list: {my_list}")
print("-" * 30)

# Step 2: Append the elements 10, 20, 30, 40 to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(f"List after appending elements: {my_list}")
print("-" * 30)

# Step 3: Insert the value 15 at the second position (index 1) in the list
my_list.insert(1, 15)
print(f"List after inserting 15 at the second position: {my_list}")
print("-" * 30)

# Step 4: Extend my_list with another list [50, 60, 70]
my_list.extend([50, 60, 70])
print(f"List after being extended: {my_list}")
print("-" * 30)

# Step 5: Remove the last element from my_list
my_list.pop()
print(f"List after removing the last element: {my_list}")
print("-" * 30)

# Step 6: Sort my_list in ascending order
my_list.sort()
print(f"Sorted list: {my_list}")
print("-" * 30)

# Step 7: Find and print the index of the value 30
index_of_30 = my_list.index(30)
print(f"The index of the value 30 is: {index_of_30}")
print("finished!")