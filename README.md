# Day 1: Introduction to Python

Welcome to **Day 1** of learning Python! This repository covers the fundamentals of what Python is, why it's popular, and how to write your very first Python program.

---

## What is Python?

**Python** is a high-level, interpreted, general-purpose programming language created by **Guido van Rossum** and first released in **1991**. It emphasizes code readability and lets you express ideas in fewer lines of code compared to many other languages.

## Key Features

- **Easy to read and learn** — syntax resembles plain English.
- **Interpreted** — code runs line by line without a separate compilation step.
- **Dynamically typed** — you don't have to declare variable types explicitly.
- **Cross-platform** — runs on Windows, macOS, and Linux.
- **Rich ecosystem** — massive standard library and third-party packages (e.g., NumPy, Pandas, Django, Flask, PyTorch).
- **Multi-paradigm** — supports procedural, object-oriented, and functional programming.

## What is Python Used For?

- Web development (Django, Flask, FastAPI)
- Data science, analytics, and machine learning
- Automation and scripting
- Software testing and DevOps
- Game development and desktop apps

---

## Running Python

1. Check that Python is installed:
   ```bash
   python --version
   ```
   *(On some systems, use `python3 --version`.)*

2. Run the example script in this repo:
   ```bash
   python intro.py
   ```

3. Or start the interactive shell (REPL) by typing `python` in your terminal.

---

## Day 1 Concepts

### 1. Your First Program
```python
print("Hello, World!")
```

### 2. Comments
Comments explain code and are ignored by Python:
```python
# This is a single-line comment
```

### 3. Variables & Basic Data Types
```python
name = "Ayesha"     # str (string)
age = 20            # int (integer)
height = 5.5        # float (decimal number)
is_student = True   # bool (boolean)
nothing = None      # NoneType
```

You can inspect any variable's type with `type()`:
```python
print(type(age))  # <class 'int'>
```

### 4. Type Conversion
```python
num_str = "42"
num = int(num_str)
print(num + 8)  # 50
```

### 5. Basic Operators
- **Arithmetic:** `+`, `-`, `*`, `/` (float division), `//` (floor division), `%` (modulo), `**` (exponent)
- **Comparison:** `==`, `!=`, `>`, `<`, `>=`, `<=`
- **Logical:** `and`, `or`, `not`

### 6. Strings & f-strings
```python
greeting = f"Hello, {name}! You are {age} years old."
print(greeting)
```

### 7. Taking User Input
```python
user_name = input("What is your name? ")
print(f"Welcome, {user_name}!")
```

---

## Repository Contents

| File | Description |
| --- | --- |
| `README.md` | Day 1 overview and notes on Python basics |
| `intro.py` | Runnable examples covering all Day 1 concepts |

## Practice Exercises

1. Print your name, favorite hobby, and why you're learning Python.
2. Create two integer variables and print their sum, difference, product, and quotient.
3. Ask the user for their birth year using `input()`, convert it to `int`, and print their approximate age.
