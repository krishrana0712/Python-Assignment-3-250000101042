# Assignment 3, Question 6: Write a program to count uppercase and lowercase characters in a string.

s = input("Enter string: ")
print("Upper:", sum(1 for c in s if c.isupper()), "Lower:", sum(1 for c in s if c.islower()))
