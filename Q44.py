# Assignment 3, Question 44: Write a program to copy one list into another and demonstrate the difference between copy() and direct assignment.

a = [1, 2, 3]
b = a
c = a.copy()
a.append(4)
print("Direct:", b, "| copy():", c)
