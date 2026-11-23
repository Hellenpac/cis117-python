class BankAccount:
    'class that implements the functionality of a bank account'

    key = 1111 # class variable
    
    def __init__(self, initial_balance):
        self.acc_number = BankAccount.generate_account_number()
        self.balance = initial_balance

    def deposit(self, amt):
        self.balance += amt

    def withdraw(self, amt):
        if amt > self.balance:
            raise Exception("insufficient amount")
        self.balance -= amt

    def get_balance(self):
        return self.balance

    def set_balance(self, amt):
        self.balance = amt

    def get_acc_number(self):
        return self.acc_number

    def display(self): 
        print("\n Net Available Balance=", self.balance)
        
    @classmethod
    def generate_account_number(cls):
        BankAccount.key += 1
        return BankAccount.key

class SavingsAccount(BankAccount):
  def __init__(self, initial_balance=0, rate=0.1):
     BankAccount.__init__(self, initial_balance)
     self.my_rate = rate

  def apply_interest(self):
     self.balance = self.balance + self.balance * self.my_rate

  # This method is extending the basic class display
  def display(self): 
     print("\n *** Savings Account Statement ***\n")
     BankAccount.display(self)

class CheckingAccount(BankAccount):
  def __init__(self, initial_balance=0, fee=10):
     BankAccount.__init__(self, initial_balance)
     self.fee = fee

  def withdraw(self, amt):
      BankAccount.withdraw(self, amt)
      if self.balance < 10000:
          self.balance -= self.fee
      
  # This method is extending the basic class display
  def display(self): 
     print("\n *** Checking Account Statement ***\n")
     BankAccount.display(self)

        
if __name__ == "__main__":
    anna_account = SavingsAccount(1000)
    joe_account = SavingsAccount(2000, 0.2)
    anna_account.deposit(500)
    joe_account.deposit(100)
    try:
        anna_account.withdraw(10000)
    except Exception as e:
        print(e)
        
    
