balance=int(input("Enter account balance:"))
withdrawalamount=int(input("Enter the withdrawalamount:"))
if(withdrawalamount<=balance):
    a=int(balance-withdrawalamount)
    print(a)
    print("Withdrawal Successful")
else:
    print("Insufficient Balance")
    
    
