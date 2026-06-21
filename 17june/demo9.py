'''
Assignment 9: Petrol Cost Calculation

You traveled a certain distance. Based on mileage and petrol price, calculate fuel used and total cost.

Input:
Distance = 450 km
Mileage = 15 km/litre
Petrol price = 110/litre

Expected Output:
Petrol Used = 30.0 litres
Total Cost = 3300.0
'''

dis = int(input("enter distance: "))
mil = int(input("enter distance: "))
pp = int(input("enter distance: "))

pu = dis / mil
print("Petrol Used =",pu, "km")

tc = pp * pu
print("Total Cost =",tc)