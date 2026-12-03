# Assignment 3, Question 18: Write a program to find the longest word in a given sentence using string operations.

words = input("Sentence: ").split()
print("Longest:", max(words, key=len) if words else "")
