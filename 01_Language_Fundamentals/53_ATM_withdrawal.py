balance=10000
withdraw_amount=int(input("Enter the amount to be withdrawed: "))

if (withdraw_amount > balance) :
    print("Insufficient Balance.")
elif (withdraw_amount < balance and withdraw_amount>0) :
    new_balance=(balance-withdraw_amount)
    print("The remaining balance is : ",new_balance)
elif (withdraw_amount==0 or withdraw_amount<0):
    print("Invalid Amount.")


