def bmi_calculation(a,b):
   c=a*a
   d=b/c
   return d
def weight_calculation(l):
   if(l<=18.5):
     return("underweight")
   elif(l>=18.5 and l<=24.9):
     return("Healthy weight")
   elif(l>=25.0 and l<=29.0):
     return("Overweight")
   else:
     return("obesity")
initial_status=0
status=True
while status==True:
      print("1.Need to calculate BMI")
      print("2. No Need")
      k=int(input("Enter  the option:"))
      if(k==1):
        name=input("Enter your Name:")
        age=int(input("Enter your age:"))
        a=float(input("Enter your height:"))
        b=int(input("Enter your weight:"))
        l=bmi_calculation(a,b)
        print(l)
        n=weight_calculation(l)
        print(n)
      elif(k==2):
          print("THANKYOU")
          break;
      else :
          print("Enter any one option")


      
      
    
   

