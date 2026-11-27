class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def display_info(self):
        print("Account owner:", self.owner)
        print("Balance:", self.balance)

regular = BankAccount("Ana Cruz", 5000)
regular.deposit(1000)
regular.display_info()

class SavingsAccount(BankAccount):
    pass

class SavingsAccount(BankAccount):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

savings = SavingsAccount("Ben Santos", 8000, 0.03)
savings.deposit(500)
savings.display_info()
