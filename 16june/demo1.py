'''
Assignment 1: Speed Calculator

Write a Python program that:

Accepts distance (in km) and time (in hours).
Calculates speed.

Input:
Distance = 120
Time = 2

Output:
Speed = 60 km/h
'''
cal1=int(input("Enter the distance and (in km):"))
cal2=int(input("Enter the time and (in h):"))
speed= cal1 //cal2
print("speed={}km/h".format(speed))
