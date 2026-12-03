# Assignment 3, Question 5: Write a program to check whether a given string is a palindrome.

s = input("Enter string: ").lower()
print("Palindrome" if s == s[::-1] else "Not palindrome")
