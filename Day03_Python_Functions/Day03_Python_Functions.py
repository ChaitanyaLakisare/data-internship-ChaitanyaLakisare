#!/usr/bin/env python
# coding: utf-8

# # Technosignia Internship – Day 3
# ## Functions + Advanced Python Basics

# In[2]:


# Functions, Parameters and Return Values

# Function without parameters
def greet():
    print("Welcome to Python Functions!")


# Functions with parameters
def greet_student(name):
    print("Hello", name)


# Function with return value
def add_numbers(a, b):
    return a + b


greet()

greet_student("Chatitanya")

result = add_numbers(10, 20)
print("Addition:", result)


# In[4]:


# Lambda

# Lambda function for addition
add = lambda a, b: a + b

# Lambda function for multiplication
multiply = lambda a, b: a * b


print("Addition:",add(10, 5))
print("Multiplication",multiply(10, 5))


# In[6]:


# map()

numbers = [1, 2, 3, 4, 5]

# Double each number
doubled_numbers = list(map(lambda x: x * 2, numbers))

print("Original Numbers:",numbers)
print("Doubled Numbers:", doubled_numbers)


# In[7]:


# Filter

numbers = [10, 15, 20, 25, 30, 35, 40]

# Select even numbers
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print("Original Numbers:", numbers)
print("Even Numbers:", even_numbers)


# In[8]:


# List Comprehension

numbers= [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Create a list of squares
squares = [x ** 2 for x in numbers]

# Create a list of Even Numbers
even_numbers = [x for x in numbers if x % 2 == 0]

print("Squares:", squares)
print("Even Numbers:", even_numbers)


# In[9]:


# Dictionary comprehension

numbers = [1, 2, 3, 4, 5]

# Dictionary of numbers and squares
square_dict = {x: x ** 2 for x in numbers}

print("Square Dictionary:", square_dict)


# In[13]:


# Exception Handling

try: 
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

    print("Division Result:", result)

except ValueError:
    print("Please enter valid numbers.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

finally:
    print("Program execution completed.")


# In[18]:


# Modules

import math
import random 

number = 25 

print("Square Root:", math.sqrt(number))
print("Factorial:", math.factorial(5))
print("Random Number:", random.randint(1, 100))


# In[19]:


# Average, max, min, grade and percentage

# Calculate average
def calculate_average(marks):
    if len(marks) == 0:
        raise ValueError("Marks list cannot be empty")
    return sum(marks) / len(marks)


# Calculate maximum marks
def calculate_max(marks):
    if len(marks) == 0:
        raise ValueError("Marks list cannot be empty")
    return max(marks)


# Calculate minimum marks
def calculate_min(marks):
    if len(marks) == 0:
        raise ValueError("Marks list cannot be empty")
    return min(marks)


# Calculate grade
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "Fail"


# Calculate percentage
def calculate_percentage(marks, total_marks=100):
    if len(marks) == 0:
        raise ValueError("Marks list cannot be empty")

    if total_marks <= 0:
        raise ValueError("Total marks must be greater than zero")

    obtained_marks = sum(marks)
    maximum_marks = len(marks) * total_marks

    percentage = (obtained_marks / maximum_marks) * 100

    return percentage


print("All five functions created successfully!")


# In[20]:


marks = [85, 78, 92, 66, 88]

average = calculate_average(marks)
maximum = calculate_max(marks)
minimum = calculate_min(marks)
percentage = calculate_percentage(marks)
grade = calculate_grade(percentage)

print("Student Marks:", marks)
print("Average Marks:", average)
print("Maximum Marks:", maximum)
print("Minimum Marks:", minimum)
print("Percentage:", percentage)
print("Grade:", grade)


# In[22]:


# Student Marks Management Program

def calculate_average(marks):
    if len(marks) == 0:
        raise ValueError("Marks list cannot be empty")
    return sum(marks) / len(marks)


def calculate_max(marks):
    if len(marks) == 0:
        raise ValueError("Marks list cannot be empty")
    return max(marks)


def calculate_min(marks):
    if len(marks) == 0:
        raise ValueError("Marks list cannot be empty")
    return min(marks)


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "Fail"


def calculate_percentage(marks, total_marks=100):
    if len(marks) == 0:
        raise ValueError("Marks list cannot be empty")

    if total_marks <= 0:
        raise ValueError("Total marks must be greater than zero")

    obtained_marks = sum(marks)
    maximum_marks = len(marks) * total_marks

    return (obtained_marks / maximum_marks) * 100



try:
    student_name = input("Enter Student Name: ")

    marks = []

    subjects = ["Python", "Database", "Statistics", "Computer Science", "Mathematics"]

    for subject in subjects:
        mark = float(input("Enter marks for " + subject + ": "))

        if mark < 0 or mark > 100:
            raise ValueError("Marks must be between 0 and 100")

        marks.append(mark)

    # Five functions
    average = calculate_average(marks)
    maximum = calculate_max(marks)
    minimum = calculate_min(marks)
    percentage = calculate_percentage(marks)
    grade = calculate_grade(percentage)

    # Display student result
    print("\n========== STUDENT RESULT ==========")
    print("Student Name:", student_name)
    print("Subject Marks:", marks)
    print("Average Marks:", round(average, 2))
    print("Maximum Marks:", maximum)
    print("Minimum Marks:", minimum)
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", grade)
    print("====================================")

except ValueError as error:
    print("Error:", error)


# In[ ]:




