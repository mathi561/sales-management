def bmi_calculation(a,b):
    c=a*a
    d=b/c
    if(d<18.5):
        return("underweight")
    elif(d>=18.5 and d<=24.9):
        return("Healthy weight")
    elif(d>=25.0 and d<=29.0):
        return("Overweight")
    else:
        return("obesity")
name=input("Enter your name:")
age=int(input("Enter your age:"))
a=float(input("Enter your height:"))
b=int(input("Enter your weight:"))
weight=bmi_calculation(a,b)
print(weight)



