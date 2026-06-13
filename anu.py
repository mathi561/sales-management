def number_amount(balance,amount):
    balance=(balance-amount)

    if(balance>=amount):
      return("Withdrawal Successful")
    else:
       return("Insufficient Balance")

balance=int(input("Enter account balance:"))
amount=int(input("Enter the amount:"))  
bank=number_amount(balance,amount)
print(bank)
