import os
print("Current directory:", os.getcwd())

# Change it if needed
os.chdir("/content/drive/MyDrive/my_project")

# Then add it to sys.path
import sys
sys.path.insert(0, os.getcwd())

import BankAccount

class CheckingAccount(BankAccount.BankAccount):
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
