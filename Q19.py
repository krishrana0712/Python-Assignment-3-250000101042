# Assignment 3, Question 19: Write a program to count the frequency of each character in a string.

s = input("Enter string: ")
freq = {}
for c in s:
    freq[c] = freq.get(c, 0) + 1
print(freq)
