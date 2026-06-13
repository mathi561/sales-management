def mark(a,b):
    c=a+b
    return c
a=int(input("Enter mark :"))
b=int(input("Enter mark :"))
mark=mark(a,b)
def grade_calculation(mark):
    if(mark>=25):
        return("PASS")
    else:
        return("FAIL")
grade=grade_calculation(mark)
print(grade)
