# Assignment 3, Question 3: Write a program to count vowels and consonants separately in a string.

s = input("Enter string: ")
v = sum(1 for c in s if c.isalpha() and c.lower() in "aeiou")
c = sum(1 for c in s if c.isalpha() and c.lower() not in "aeiou")
print("Vowels:", v, "Consonants:", c)
