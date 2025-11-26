balance=10000
amount = int(input("Enter amount:"))
if(amount>=balance):
    print("your balance is insufficient:")
else:
    print("your amount has been debited:")
    balance-=amount
    print(f"your balance is:{balance}")



