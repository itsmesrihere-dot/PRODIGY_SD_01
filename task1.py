temp=float(input("enter the tempreture"))
unit=input("enter the unit (C/F/K)")
if unit=="C":
    F=(temp*9/5)+32
    K=temp+273.15
    print("fahrentite:",F)
    print("kelvin:",K)
elif unit =="F":
    C=(temp-32)*5/9
    K=temp+273.15
    print("celsius:",C)
    print("kelvin:",K)
elif unit=="K":
    C=temp-273.15
    F=(C*9/5)+32
    print("celsius:",C)
    print("fahrentite",F)
else:
    print("invalid unit")