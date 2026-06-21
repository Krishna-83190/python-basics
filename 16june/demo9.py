'''
Assignment 9: Fuel Cost Calculator

Write a Python program that:

Accepts distance (km), mileage (km/litre), and petrol price.
Calculates total fuel cost.

Input:
Distance = 100
Mileage = 20
Petrol Price = 100

Output:
Cost = 500
'''

dis=int(input("Enter the distance and (in km):"))
mil=int(input("Enter the Milage (in km/l):"))
petrol=int(input("Enter the Petrol price:"))
price=dis//mil*petrol
print(price)
