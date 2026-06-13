def number_amount():
    balance=int(input("Enter account balance:"))
    amount=int(input("Enter the amount:"))
    balance=int(balance-amount)
    return(balance)
    return amount,balance
bank=number_amount()
def withdraw_amount(bank):
    if(amount<=balance):
      return("Withdrawal Successful")
    else:
       return("Insufficient Balance")
amount=withdraw_amount(bank)
print(amount)
    

    

    
    
