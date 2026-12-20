#!/usr/bin/env python
# coding: utf-8

# # Day 2: Python Fundamentals
# 
# ## Technosignia Internship – Data Analytics
# 
# ### 1. Introduction
# 
# Python is a popular programming language used in data analytics, data science, automation and software development.
# 
# Python is easy to learn because its syntax is simple and readable. It helps programmers write and execute programs with fewer lines of code.
# 
# 
# ### 2. Topics Covered
# 
# - Variables and Data Types
# - Strings, Integers, Float and Boolean
# - Lists, Tuples, Sets and Dictionaries
# - Operators
# - Conditional Statements
# - Loops
# 
# ### 3. Objective
# 
# The objective of this assignment is to understand Python fundamentals and develop basic programming logic by creating simple Python programs.

# In[3]:


# Variables and Data Types

name = "Chaitanya"
age = 27
height = 5.4
is_student = True

print("Name:",name)
print("Age:",age)
print("Height:",height)
print("Is Student:",is_student)

print("\nData Types:")
print(type(name))
print(type(age))
print(type(height))
print(type(is_student))


# In[5]:


# List, Tuples, Sets & Dictionaries

# List
fruits = ["Apple","Mango","Orange"]
print("List:",fruits)

# Tuples
colors = ("Red","Blue","Green")
print("Tuples:",colors)

# Sets
numbers = {10,20,30,10}
print("Sets:",numbers)

# Dictionary
student = {
    "name":"Chaitanya",
    "age": 27,
    "course": "MSc Computer Science"
}

print("Dictionary:",student)
print("Student Name:",student["name"])


# In[15]:


# Operators

a = 20
b = 10

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)

print("Greater than:", a > b)
print("Less than:", a < b)
print("Equal to:", a == b)

print("Logical AND:", a > 5 and b > 5)
print("Logical OR:", a < 5 or b > 5)


# In[20]:


# Conditional Statements

# Conditions using if-else
marks = 75

if marks >= 40:
    print("Student Passed")
else:
    print("Student Failed")


# Loop using for 
print("\nFor Loop:")

for i in range(1,6):
    print(i)


# Loop using while
print("\nWhile Loop:")

number = 1

while number <= 5:
    print(number)
    number += 1


# In[ ]:


# 1. Calculator 

num1 = float(input("Enter First Number: "))
num2 = float(input("Enter Second Number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Enter Your Choice: ")

if choice == "1":
    print("Result:", num1 + num2)

elif choice == "2":
    print("Result:", num1 - num2)

elif choice == "3":
    print("Result:",  num1 * num2)

elif choice == "4":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Cannot Divide By 0")

else:
    print("Invalid Choice")


# In[4]:


# 2. Even Odd Number

number = int(input("Enter a number: "))

if number % 2 == 0:
    print(number,"is an Even number")
else:
    print(number,"is an Odd number")


# In[7]:


# 3. Positive/Negative Number

number = int(input("Enter a number: "))

if number > 0:
    print("Positive Number")
elif number < 0:
    print("Negative Number")
else:
    print("Zero")


# In[8]:


# 4. Largest of 3 Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest number:",a)
elif b >= a and b >= c:
    print("Largest number:",b)
else:
    print("Largest number:",c)


# In[11]:


# 5. Student Grade Calculator 

marks = float(input("Enter student marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")

elif marks >= 90:
    print("Grade: A")

elif marks >= 80:
    print("Grade: B")

elif marks >= 70:
    print("Grade: C")

elif marks >= 60:
    print("Grade: D")

elif marks >= 40:
    print("Grade: E")

else:
    print("Grade: F - Fail")


# In[12]:


# 6. Multiplication Table

number = int(input("Enter a number: "))

for i in range(1,11):
    print(number, "x", i, "=", number*i)


# In[14]:


# 7. Factorial

number = int(input("Enter a number: "))

if number < 0:
    print("Factorial is not defined for negative numbers")

else:
    factorial = 1

    for i in range(1, number + 1):
        factorial = factorial * i 

        print("Factorial:", factorial)


# In[15]:


# 8. Fibonacci Series

terms = int(input("Enter number of terms: "))

first = 0 
second = 1

if terms <= 0:
    print("Please enter a postive number")

else:
    for i in range(terms):
        print(first, end = " ")

        next_number = first + second
        first = second
        second = next_number


# In[16]:


# 9. Count Vowels

text = input("Enter a string: ")

vowels = "aeiouAEIOU"
count = 0

for character in text:
    if character in vowels:
        count += 1

print("Total Vowels:", count)


# In[17]:


# 10. Reverse a string

text = input("Enter a string: ")

reverse_text = ""

for character in text:
    reverse_text = character + reverse_text

print("Reverse String:", reverse_text)


# In[ ]:




