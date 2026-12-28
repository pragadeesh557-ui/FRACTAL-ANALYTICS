
# Fractal Analytics - Week 1 Baseline
# Python Basics and Problem Solving

print("FRACTAL ANALYTICS - WEEK 1")
print("Python Baseline Exercises")

# Exercise 1: Variables and Data Types
name = "Student"
age = 20
cgpa = 8.5
print("\n1. Student Details")
print("Name:", name)
print("Age:", age)
print("CGPA:", cgpa)

# Exercise 2: Input and Output
number = int(input("\n2. Enter a number: "))
print("Square:", number * number)

# Exercise 3: Conditional Statement
num = int(input("\n3. Enter a number: "))
if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

# Exercise 4: Loop
print("\n4. Multiplication Table")
n = int(input("Enter table number: "))
for i in range(1, 6):
    print(n, "x", i, "=", n * i)

# Exercise 5: Simple Data Analysis
marks = [75, 80, 90, 65, 85]
print("\n5. Basic Data Analysis")
print("Marks:", marks)
print("Average:", sum(marks) / len(marks))
print("Maximum:", max(marks))
print("Minimum:", min(marks))
