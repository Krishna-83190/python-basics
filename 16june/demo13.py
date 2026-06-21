'''
Assignment 13: Compound Interest Calculator

Write a Python program that:

Accepts principal, rate, and time.
Calculates compound interest.

Input:
Principal = 1000
Rate = 10
Time = 2

Output:
Amount = 1210.0
Compound Interest = 210.0

'''
p,r,t=map(int,input("Enter the principal, rate ,time:").split())
forme=p*(1+r/100)**t
for12=forme-p
form=int(forme)
for1=int(for12)
print(f"amount={form}\ncp={for1}")
