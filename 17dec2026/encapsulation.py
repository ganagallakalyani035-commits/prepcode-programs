class bank:
    def __init__(self):
        self.__balance = 5000
    def deposit(self,amount):
            if amount >=0:
                self.__balance += amount
                print("Balance:",self.__balance)
            else:
                print("Invalid deposit amount")
    def withdrawl(self,amount):
            if amount>0:
                if amount<=self.__balance:
                    self.__balance-=amount
                    print("Balance:",self.__balance)
                else:
                    print("Invalid amount")
b=bank()
b.deposit(2000)
b.withdrawl(300)
