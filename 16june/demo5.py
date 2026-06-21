'''
------------------------------------------------
Assignment 5: Average Marks Calculator

Write a Python program that:

Accepts marks of 3 subjects.
Calculates average.

Input:
Marks = 80, 90, 70

Output:
Average = 80.0
'''
cal,cal1,cal2=map(int,input("write 3 subject marks folowed by space :").split())
avg=cal+cal1+cal2/3
avg1=float(avg)
print("Average=",avg1)
