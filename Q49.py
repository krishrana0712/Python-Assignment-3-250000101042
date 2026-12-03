# Assignment 3, Question 49: Write a program to demonstrate tuple immutability and create a modified tuple using concatenation.

t = (10, 20, 30)
t_mod = t[:1] + (25,) + t[2:]
print("Modified tuple:", t_mod)
