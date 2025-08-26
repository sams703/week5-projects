# Simple ATM example
balance = 5000  

def withdraw(amount):
    global balance
    if amount <= balance:
        balance -= amount
        print(f"Withdrawal successful! New balance: {balance}")
    else:
        print("Insufficient funds.")

# Function calls
withdraw(1200)  
withdraw(4000)


