class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        self.__balance -= amount

myAccount = BankAccount('Me', 1000)
print(myAccount.owner, myAccount._BankAccount__balance)

def fibonacci(n):
    sequence = []
    a, b = 1, 1

    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b

    return sequence

print(fibonacci(5))