my_list = []  # Initialize the list
my_list.extend([10, 20, 30, 40, 50])  # Extend the list with initial values
# Output: [10, 20, 30, 40, 50]
my_list.insert(1, 15)  # Insert 15 at index 1
print("Updated List:", my_list)  # Output: [10, 15, 20, 30, 40, 50]
my_list.extend([60, 70, 80])  # Extend list with another list
print("Extended List:", my_list)  # Output: [10, 15, 20, 30, 40, 50, 60, 70, 80]
# Output: [10, 15, 20, 30, 40, 50, 60, 70, 80]
my_list.pop()  # Remove the last element
print("After Pop:", my_list)  # Output: [10, 15, 20, 30, 40, 50, 60, 70]
# Output: [10, 15, 20, 30, 40, 50, 60, 70]
my_list.sort()  # Sort the list
print("Sorted List:", my_list)  # Output: [10, 15, 20, 30, 40, 50, 60, 70]
index_of_30 = my_list.index(30)  # Find index of 30
print("Index of 30:", index_of_30)  # Output: 3
print("Final List:", my_list)  # Output: [10, 15, 20, 30, 40, 50, 60, 70]
# Output: [10, 15, 20, 30, 40, 50, 60, 70]