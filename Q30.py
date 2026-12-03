# Assignment 3, Question 30: Write a program to count the number of even and odd elements in a list.

nums = [1, 2, 3, 4, 5, 6]
even = sum(1 for x in nums if x % 2 == 0)
print("Even:", even, "Odd:", len(nums) - even)
