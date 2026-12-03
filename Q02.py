# Assignment 3, Question 2: Write a program to count the number of vowels in a given string.

s = input("Enter string: ")
print("Vowels:", sum(1 for c in s if c.lower() in "aeiou"))
