# Q7.Create a class BankAccount with:
# account number
# balance
# Add methods to deposit and withdraw money

class BankAccount:
    def __init__(self,account_number:int,balance:float):
        self.Account_no=account_number
        self.Balance=balance

    def deposit(self,amount):
        print(f"Account Number : {self.Account_no}")
        print(f"Your Balance: {self.Balance}")
        self.Balance=self.Balance+amount
        print(f"Deposit : {amount}")

    def withdraw(self,amount):
        if self.Balance>=amount:
            self.Balance=self.Balance-amount
        else:
            print("Insufficient Balance.")
        print(f"Withdraw : {amount}")

    def dispalay(self):
        print(f"Account Balance : {self.Balance}")
am=BankAccount(1001,12000)
am.deposit(1000)
am.withdraw(100)
am.dispalay()