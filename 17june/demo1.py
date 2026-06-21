'''
Assignment 1: Restaurant Bill Split

A group of friends went to a restaurant. The restaurant adds GST and service charge to the bill, and then the total is divided equally.

Input:
Total bill amount = 2500
GST = 5%
Service charge = 10%
Number of friends = 4

Expected Output:
Final Bill = 2875.0
Each Person Pays = 718.75
'''

bill = int(input("enter the bill amount: "))
gst = int(input("enter the gst%: "))
ser_charge = int(input("enter the service charge amount: "))
n = int(input("enter the no. of friends: "))

total = bill + (bill * gst / 100) + (bill * ser_charge / 100)
result = total / n
print("total",total)
print("result",result)