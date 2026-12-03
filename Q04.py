# Assignment 3, Question 4: Write a program to reverse a string without using built-in reverse functions.

s = input("Enter string: ")
rev = ""
for c in s:
    rev = c + rev
print("Reversed:", rev)
