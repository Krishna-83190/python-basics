'''
------------------------------------------------------------
Assignment 6: Discount Calculator

Write a Python program that:

Accepts total amount.
Calculates 10% discount and final price.

Input:
Amount = 1000

Output:
Discount = 100
Final = 900'''
'''
amo=int(input("Enter the total Amount:"))
percentage=amo*10/100
final=amo-percentage
print("Discount={}\nFinal={}".format(percentage,final))