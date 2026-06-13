def number_amount():
    balance=int(input("Enter account balance:"))
    amount=int(input("Enter the amount:"))
    balance=(balance-amount)

    if(balance>=amount):
      return("Withdrawal Successful")
    else:
       return("Insufficient Balance")
bank=number_amount()
print(bank)

    

    
    
