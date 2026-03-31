#Removing elements from a dictionary

#creat a dictionary
squares = {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

#remove a particular item, return its value
# Output: 16
print(squares.pop(4))

#Output: {1 1, 2: 4, 3: 9, 4: 16, 5 35}
print(squares)

#remove an arbitrary item, return (key, value)
#Output: (5,25)
print(squares.popitem())

#Output: {1: 1, 2: 4, 3: 9}
print(squares)