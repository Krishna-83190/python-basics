'''

Assignment 12: Change Return System

Write a Python program that:

Accepts amount.
Calculates ₹100, ₹50, ₹10 notes.

Input:
Amount = 380

Output:
₹100 x 3
₹50 x 1
₹10 x 3
'''

cal=int(input("Enter the amount:"))
hun=cal//100
hun1=cal%100
fifty=hun1//50
hun2=hun1%50
ten=hun2//10
print("{}\n{}\n{}".format(hun,fifty,ten))
