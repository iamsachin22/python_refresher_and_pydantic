"""
0_basics_refresher.py
Intialize the UV: uv init
Run with: uv run 0_basics_refresher.py

PYTHON BASIC TUTORIAL
"""

# ==========================================
# 1. VARIABLES & BASIC DATA TYPES
# ==========================================
# Python determines the data type automatically (dynamic typing).
name = "Sachin"         # String (text)
age = 28                # Integer (whole number)
height = 5.7            # Float (decimal number)
is_student = False      # Boolean (True or False)

# f-strings let you embed variables directly inside strings
print(f"--- 1. Variables ---")
print(f"Name: {name}, Age: {age}, Height: {height}ft, Student: {is_student}\n")


# ==========================================
# 2. DATA STRUCTURES (COLLECTIONS)
# ==========================================
print("--- 2. Data Structures ---")

# Lists: Ordered, changeable, allows duplicates
fruits = ["apple", "banana", "cherry", "mango"]
fruits.append("orange")           # Add an item to the end
print(f"List: {fruits}, First item: {fruits[0]}")

# Tuples: Ordered, unchangeable (immutable)
coordinates = (10.0,20.5)
print(f"Tuple: {coordinates}")

# Dictionaries: Key-value pairs, unordered, changeable
user = {
    "username": "sachin_dev",
    "level": 5,
    "active": True
}
user["email"] = "sachin@example.com"  # Add a new key-value pair
print(f"Dictionary: {user['username']} is level {user['level']} with email ID is {user['email']}\n")

# ==========================================
# 3. CONTROL FLOW (IF / ELIF / ELSE)
# ==========================================
print("--- 3. Control Flow ---")
score = 85

# Indentation (4 spaces) defines code blocks in Python
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"A score of {score} earns a grade of: {grade}\n")


# ==========================================
# 4. LOOPS (FOR & WHILE)
# ==========================================
print("--- 4. Loops ---")

# For loop: Iterating over a list
print("Fruit list:")
for fruit in fruits:
    print(f" - {fruit.capitalize()}")

# For loop with range(): Repeats a specific number of times
print("Counting 0 to 2:")
for i in range(3):
    print(f" Number: {i}")

# While loop: Runs as long as a condition is True
countdown = 3
while countdown > 0:
    print(f"T-minus {countdown}...")
    countdown -= 1  # Decrement by 1
print("Liftoff!\n")


# ==========================================
# 5. FUNCTIONS
# ==========================================
print("--- 5. Functions ---")

# Define reusable blocks of code with 'def'
def calculate_area(width, height=10):
    """Calculates rectangle area. Height defaults to 10 if not provided."""
    return width * height

area1 = calculate_area(5, 4)
area2 = calculate_area(5)  # Uses default height of 10
print(f"Area 1: {area1}, Area 2: {area2}\n")


# ==========================================
# 6. ERROR HANDLING (TRY / EXCEPT)
# ==========================================
print("--- 6. Error Handling ---")

def safe_divide(a, b):
    try:
        result = a / b
        return f"{a} / {b} = {result}"
    except ZeroDivisionError:
        return "Error: Cannot divide by zero!"
    except TypeError:
        return "Error: Please provide numbers only."

print(safe_divide(10, 2))
print(safe_divide(10, 0))