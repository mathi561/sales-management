x=int(input("Enter the total subject:"))
a=int(input("Enter the mark M1:"))
b=int(input("Enter the mark M2:"))
c=int(input("Enter the mark M3:"))
d=int(input("Enter the mark M4:"))
e=int(input("Enter the mark M5:"))
f=int(input("Enter the mark M6:"))
g=a+b+c+d+e+f
print(g)
avg=g/x
print(avg)
if(avg>=90):
    print("o:very good")
elif(avg>=75):
    print("A:Good")
elif(avg>=45):
    print("B:Pass")
else:
    print("C:Fail")
    
    

