# Assignment 3, Question 38: Write a program to remove duplicate elements from a list.

lst = [1, 2, 2, 3, 1]
res = []
for x in lst:
    if x not in res:
        res.append(x)
print(res)
