# Defining tuple
directions = ("up", "down", "left", "right")
# Display tuple
print("Print the tuple >> ", directions)
# Finding the number of elements in tuple
print("Print the length of tuple >> ", len(directions))

# single element tuple
single_element_tuple = ("blog",)
print("Single element tuple >> ", single_element_tuple)
# Empty tuple
empty_tuple = ()
print("empty tuple >> ",empty_tuple)

####################### Tuple Type ##################
# Define a tuple
directions = ("up", "down", "left", "right")

# Check the type of tuple
print("Tuple type >> ",type(directions))
# Output <class 'tuple'>

####################### Tuple with different data types ##################
# Tuple with String Values
tuple_alphabetics = ("east", "west", "north", "south")

# Tuple with Numbers / Integer values
tuple_integers = (10,11,100,111,1000, 1111)

# Tuple with Boolean values
tuple_booleans = (True, False, False, True)

# Tuple can have mixed data types too
mixed_tuple = (11, "Mix", False, "Match")

print("String tuple >> ", tuple_alphabetics)
# Output : ("east", "west", "north", "south")
print("Integer tuple >> ",tuple_integers)
# Output : (10,11,100,111,1000, 1111)
print("Boolean tuple >>", tuple_booleans)
# Output : (True, False, False, True)
print("Mix tuple >> ",mixed_tuple)
# Output : (11, "Mix", False, "Match")

# ------------------- Tuple Constructor
direction_tuple = tuple(("up", "down", "left", "right"))
print(direction_tuple)
# Output : ('up', 'down', 'left', 'right')

# ------------------- Tuple Functions
numbers_tuple = (1990, 1991, 1992, 2001, 2002, 2020, 1947)
print("Highest number >> ", max(numbers_tuple))
print("Lowest number >> ", min(numbers_tuple))
print("no of elements in tuple >>", len(numbers_tuple))

# ------------------ Accessing Tuple elements
alphabetic_tuple = ('a','b','c','d','e')
print(alphabetic_tuple[0])      # 'a' – first element
print(alphabetic_tuple[-1])     # 'e' – last element
print(alphabetic_tuple[1:4])    # ('b', 'c', 'd') – slicing
print(alphabetic_tuple[:4])
print(alphabetic_tuple[-4:-2])
# ------------------- Tuple Operations
tuple1 = (1, 2, 9)
tuple2 = (7, 8)

print(tuple1 + tuple2)     # Output: (1, 2, 9, 7, 8)
print(tuple1 * 2)     # (1, 2, 9, 1, 2, 9)

print("2 in tuple1 >> ",2 in tuple1)    # True
print("10 not in tuple2 >>",10 not in tuple2)  # True
# ------------------ Tuple immutable
tuple1 = (1,2,3)
#tuple1[2] = 10

tupleContainsMuttableElement = (1, [2, 3])
tupleContainsMuttableElement[1][0] = 99
print("Modified tuple when element is List", tupleContainsMuttableElement)
# ----------------- Tuple Methods : count, index
tMethods = (1, 2, 2, 3, 4)
print(tMethods.count(2))  # Output: 2 — counts occurrences
print(tMethods.index(3))  # Output: 3 — returns the first index of value 3
# ------------------ Tuple Unpacking
individual = ("Umang", 35, "Lead Software Engineer")

name, age, profession = individual

print("name>> ", name)             # name>> Umang
print("age>> ", age)               # age>> 35
print("profession>>", profession)  # profession>> Lead Software Engineer

numbers = (1, 2, 10, 9, 8)
a, *b, c = numbers
print(a, b, c)  # 1 [2, 10, 9] 8
# ----------------- Nested Tuple
nested = ((1, 2), (3, 4), (5, 6))
print("Nested Tuple>> ", nested[1][0])  # Nested Tuple>>  3
# ----------------- Returning multiple values
def min_max(nums):
    return (min(nums), max(nums))

result = min_max([3, 1, 9, 6])
print("Min & Max values>> ", result)      # Min & Max values>> (1, 9)