'''

Assignment 2: Mobile EMI Calculation

You purchased a mobile phone using EMI. After paying a down payment, the remaining amount includes interest and is divided into monthly installments.

Input:
Mobile price = 30000
Down payment = 5000
Interest rate = 10%
Months = 10

Expected Output:
Remaining Amount = 25000
Total with Interest = 27500
Monthly EMI = 2750.0

'''

mp = int(input("enter the price: "))
dp = int(input("enter the down payment: "))
ir = int(input("enter the Interest rate  : "))
mon = int(input("enter the no. of month: "))

rm = mp - dp
print("remaining amount:", rm)

total = rm*(ir/100)+rm
print("total amount:", total)

emi = total/mon
print("monthly EMI:", emi)







