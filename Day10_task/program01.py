bank_balance=1000
withdraw_amount=int(input("Enter amount to withdraw: "))
try:
    if withdraw_amount<=0:
        raise ValueError("Enter valid ammount...")
    if withdraw_amount>bank_balance:
        raise ValueError("Insufficient balance... Try again")
except ValueError as e:
    print("Error :",e)

else:
    bank_balance=bank_balance-withdraw_amount
    print("withdrawal successful...")
    print("Available Balance: ",bank_balance)
finally:
    print("Thanks for visiting our ATM.....")



    
