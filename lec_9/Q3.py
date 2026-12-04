
class BankAccount:
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def display_account(self):
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)
        print("-------------------------")

    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited:", amount)
        print("Updated Balance:", self.balance)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn:", amount)
            print("Remaining Balance:", self.balance)
        else:
            print("Insufficient Balance!")
account1 = BankAccount("Rahul", 101, 5000)
account2 = BankAccount("Priya", 102, 3000)

print("Account 1 Details")
account1.display_account()

account1.deposit(2000)
account1.withdraw(1000)

print("\nFinal Account 1 Details")
account1.display_account()

print("Account 2 Details")
account2.display_account()

account2.deposit(1500)
account2.withdraw(6000)

print("\nFinal Account 2 Details")
account2.display_account()
