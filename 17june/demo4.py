
'''
Assignment 4: Travel Distance Calculation

A person is traveling at a constant speed. Time is given in hours and minutes. Convert total time into hours and calculate distance.

Input:
Speed = 60 km/hr
Time = 2 hours 30 minutes

Expected Output:
Total Time = 2.5 hours
Distance = 150.0 km
'''
spd = int(input("Enter speed: "))
hrs = int(input("Enter hours: "))
min = int(input("Enter minutes: "))

ttime = hrs + (min / 60)

distance = spd * ttime

print("Total Time =", ttime, "hrs")
print("Distance =", distance, "km")