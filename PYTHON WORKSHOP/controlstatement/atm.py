balance = 10000
type=int(input("Enter the type credit/debit:"))
if (type == "credit"):
    credit_amount = int(input("Enter credit amount:"))
    balance += credit_amount;
    print(" the new balance is:{balance}")

elif (type == "debit"):
    debit_amount = int(input("Enter debit amount:"))
    if(balance <= debit_amount):
        balance -= debit_amount;
        print(" the current balance is:{balance}")
    else:
        print(" insufisent balance")
        balance += debit_amount
        print(f"your new balance is:{balance}")


elif (type == "balance"):
    print(balance)
else:
    print("invalid input")







