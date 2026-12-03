# Assignment 3, Question 7: Write a program to count the number of digits, alphabets and special characters in a string.

s = input("Enter string: ")
d = sum(c.isdigit() for c in s)
a = sum(c.isalpha() for c in s)
sp = len(s) - d - a
print("Digits:", d, "Alphabets:", a, "Special:", sp)
