'''

Assignment 14: Simple Profit or Loss Calculator

Write a Python program that:

Accepts cost price and selling price.
Calculates profit/loss and percentage.

Input:
Cost Price = 1000
Selling Price = 1200

Output:
Profit = 200
Profit % = 20.0
'''
a=int(input("Enter the cost price:"))
b=int(input("Enter the selling price:"))
profit=b-a
per=profit/a*100
print(per)