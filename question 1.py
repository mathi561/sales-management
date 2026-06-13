def withdraw_amount(balance,amount):
    return balance,amount
    balance=int(input("Enter account balance:"))
    amount=int(input("Enter the amount:"))
withdraw=withdraw_amount(balance,amount)
def balance_amount(balance):
    if(amount<=balance):
       a=int(balance-amount)
       print(a)
       print("Withdrawal Successful")
    elif(amount>balance):
       print("Insufficient Balance")
    else:
        print("No bank balance")
withdraw=withdraw_amount(balance,amount)
balance=balance_amount(withdraw)
print(balance)
    
    
