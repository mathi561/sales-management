fruits={}
def sales_amount(quantity, amount):
    total_amount=(quantity/1000)*amount
    return total_amount
def addstock():
    while True:
        a=str(input("Enter the name of the fruit:"))
        b=float(input("Enter the quantity of the fruit:"))
        c=int(input("Enter the rate of the fruit:"))
        gram=b*1000
        data={"quantity":gram,"amount":c}
        fruits[a]=data
        choice=input("Do you want continue or not (yes/no)")
        if choice=="no":
            break;
def selling():
    a=str(input("Enter the name of the fruit:"))
    if a in key:
      b=float(input("Enter the quantity of the fruit (kg):"))
      gram=b*1000
      fruit_price=fruits[a]["amount"]
      fruit_quantity=fruits[a]["quantity"]
      if(fruit_quantity>gram):
        fruits[a]["quantity"]=fruits[a]["quantity"]-gram
        totalamount=sales_amount(fruit_quantity, fruit_price)
        print("Total Amount : ",str(totalamount))
      else:
         print("Stock is not available")
    else:
        print("There is no stock")
while True:
     print("1. Add Stock Item")
     print("2. Selling")
     print ("3. View Stock Details")
     print("4. Exit")
     c= int(input("Enter any one action"))
     if(c==4):
         print("Thank You")
         break;
     elif(c==1):
        addstock()
     elif(c==3):
        print ("Name" + "    |     "+"Quantity" + "    |     "+"Amount")
        for key,value in fruits.items():
            print ("------------------------------------")
            print (key + "    |     "+str(value["quantity"]/1000 )+ "    |     "+str(value["amount"]))
     elif(c==2):
        selling()
