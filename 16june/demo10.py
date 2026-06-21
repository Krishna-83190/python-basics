'''
Assignment 10: Percentage Calculator

Write a Python program that:

Accepts total marks and obtained marks.
Calculates percentage.

Input:
Total = 500
Obtained = 400

Output:
Percentage = 80%
'''

tmark=int(input("Enter the total marks"))
omark=int(input("Enter the marks obtained"))
per= tmark/omark*100
print(per)
