'''

Assignment 10: Time Conversion

Convert total seconds into hours, minutes, and seconds.

Input:
Total seconds = 7384

Expected Output:
Hours = 2
Minutes = 3
Seconds = 4
'''

ts = int(input("Enter total seconds: "))

hrs = ts // 3600

min = (ts % 3600) // 60

sec = ts % 60

print("Hours =", hrs)
print("Minutes =", min)
print("Seconds =", sec)