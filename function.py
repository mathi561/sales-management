def avg_calculation(a,b,c,d,e,f):
    k=(a+b+c+d+e+f)/6
    return k
a=int(input("Enter the mark M1:"))
b=int(input("Enter the mark M2:"))
c=int(input("Enter the mark M3:"))
d=int(input("Enter the mark M4:"))
e=int(input("Enter the mark M5:"))
f=int(input("Enter the mark M6:"))
avg=avg_calculation(a,b,c,d,e,f)
def grade_calculate(avg):
    
    if(avg>=90):
        return("o:very good")
    elif(avg>=75):
        return("A:Good")
    elif(avg>=45):
        return("B:Pass")
    else:
        return("C:Fail")

overall_grade=grade_calculate(avg)   
    
print(overall_grade)

s1_grade=grade_calculate(a)   
    
print(s1_grade)

