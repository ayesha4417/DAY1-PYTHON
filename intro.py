"""Day 1: Introduction to Python - Runnable Examples."""

# 1. Printing output
print("=== 1. Hello, World! ===")
print("Hello, World!")
print("Welcome to Day 1 of Python.")

# 2. Variables and Basic Data Types
print("\n=== 2. Variables & Data Types ===")
name = "Ayesha"          # str
day = 1                  # int
pi = 3.14                # float
is_learning = True       # bool
extra = None             # NoneType

print(f"name = {name!r} ({type(name).__name__})")
print(f"day = {day!r} ({type(day).__name__})")
print(f"pi = {pi!r} ({type(pi).__name__})")
print(f"is_learning = {is_learning!r} ({type(is_learning).__name__})")
print(f"extra = {extra!r} ({type(extra).__name__})")

# 3. Type Conversion
print("\n=== 3. Type Conversion ===")
num_str = "42"
num_int = int(num_str)
print(f"'{num_str}' converted to int + 8 = {num_int + 8}")
print(f"float(day) = {float(day)}")

# 4. Arithmetic Operators
print("\n=== 4. Arithmetic Operators ===")
a, b = 10, 3
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b:.2f}")
print(f"{a} // {b} = {a // b}")
print(f"{a} % {b} = {a % b}")
print(f"{a} ** {b} = {a ** b}")

# 5. Comparison & Logical Operators
print("\n=== 5. Comparison & Logical Operators ===")
print(f"{a} > {b}: {a > b}")
print(f"{a} == {b}: {a == b}")
print(f"({a} > 5) and ({b} < 5): {(a > 5) and (b < 5)}")
print(f"not is_learning: {not is_learning}")

# 6. String Basics
print("\n=== 6. Strings ===")
message = "python is fun"
print(f"Original:   {message}")
print(f"Upper:      {message.upper()}")
print(f"Title Case: {message.title()}")
print(f"Length:     {len(message)} characters")

# 7. User Input (uncomment to try interactively)
# user_name = input("\nWhat is your name? ")
# print(f"Nice to meet you, {user_name}!")
