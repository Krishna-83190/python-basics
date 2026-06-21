
'''

Assignment 15: Average Speed for Multiple Trips

Write a Python program that:

Accepts distance1, time1, distance2, time2.
Calculates average speed.

Input:
Distance1 = 60
Time1 = 1
Distance2 = 40
Time2 = 1

Output:
Average Speed = 50 km/h
'''
a=int(input("Enter the distance 1:"))
b=int(input("Enter the time 1:"))
c=int(input("Enter the distance 2:"))
d=int(input("Enter the time 2:"))

formula= (a+c)/(b+d)
print(formula)
