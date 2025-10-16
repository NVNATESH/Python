class insufficient(Exception):
    pass
def withdraw(balance,amount):
    if amount > balance:
        raise insufficient("Withdrawal amount exceeds available balance.")
    return balance - amount
try :
    balance = int(input("Enter the balance your account: "))
    draw = int(input("Enter the amount to Withdraw: "))
    balance = withdraw(balance,draw)
    print(balance)
except insufficient as e:
    print(f" Error: {e}")
