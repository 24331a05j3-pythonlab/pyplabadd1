import math
p=float(input("enter the loan amount/principal amount:"))
R=float(input("enter the monthly interest rate:"))
n=int(input("enter the number of years:"))
r=R/(12*100)
print("Interest rate :",r)
months=n*12
print("no.of months for given year is :",months)
M=print("monthly payment for a loan is:",((p*r)*(math.pow(1+r,months)))/((math.pow(1+r,months))-1))
