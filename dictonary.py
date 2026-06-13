fruits={}
while True:
    a=input("Enter the fruit name:")
    b=float(input("Enter the quantity (kg):"))
    c=int(input("Enter  the price per kg:"))
    d=b*1000
    print(d)
    data={}
    data={"quantity":b,"amount":c}
    fruits[a]=data
    print(fruits)
    choice=input("Do you want to continue or not(yes/no)")
    if(choice=="no"):
        break;
print(fruits)
print("Name"+"   |    "+"Quantity"+"    |    "+"Amount")
for key,value in fruits.items():
    print ("------------------------------------")
    print (key + "    |     "+str(value["quantity"]/1000 )+ "    |     "+str(value["amount"]))
    
