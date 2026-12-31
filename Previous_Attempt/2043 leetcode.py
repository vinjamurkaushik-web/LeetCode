class Bank:
    def __init__(self,balance):
        self.balance = balance



    def transfer(self,account1, account2, money):
        if(account1 <= len(self.balance) and account2 <= len(self.balance)):
            if(self.balance[account1-1] >= money):
                self.balance[account1-1] -= money
                self.balance[account2-1] += money
                return True
        return False


    def deposit(self,account, money):
        if(account <= len(self.balance)):
            if money>=0:
                self.balance[account-1] += money
                return True
        
        return False



    def withdraw(self,account, money):
        if(account <= len(self.balance)):
            if self.balance[account-1] > money:
                self.balance[account-1] -= money
                return True
        
        return False
    
bank = Bank([0])

# perform operations
print(bank.withdraw(3, 10))    # True
print(bank.transfer(5, 1, 20)) # True
print(bank.deposit(5, 20))     # True
print(bank.transfer(3, 4, 15)) # False
print(bank.withdraw(5, 50))   # False



