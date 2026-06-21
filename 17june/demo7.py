'''
Assignment 7: Cricket Run Rate

In cricket, overs are given in decimal format (e.g., 48.3 means 48 overs and 3 balls). Convert overs into total balls and calculate run rate.

Input:
Total runs = 275
Overs = 48.3

Expected Output:
Total Balls = 291
Run Rate = 5.67
'''

runs = int(input("Enter total runs: "))
overs = float(input("Enter overs: "))

fullovers = int(overs)
balls = int((overs - full_overs) * 10)

tballs = (fullovers * 6) + balls

rr = runs / (total_balls / 6)

print("Total Balls =", tballs)
print("Run Rate =", round(rr, 2))