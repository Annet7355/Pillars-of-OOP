class BankAccount:
    def __init__(self,Owners_name,balance=0.0):
        self.Owners_name=Owners_name
        self._balance=balance       #private   underscore
        self.transaction_history=[]

    @property    #getter -read-only access
    def balance(self):
            return self._balance


    def deposit(self,amount):
        if amount >0:
            self._balance+=amount
            print(f"Deposited {amount}")


    def withdraw(self, amount):
        if amount > self._balance:
            print("Insufficient amount")
        else:
            self._balance -= amount
            print(f"Withdrawn {amount}")

    #def __str__(self):
       # return f"Owner: {self.Owners_name}, Balance: {self._balance}"


acc=BankAccount("John", 50000)
acc.deposit(10000)
acc.withdraw(10000)

print(acc.balance)#printing the account balance
